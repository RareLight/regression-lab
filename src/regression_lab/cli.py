"""Run from a trusted project root. Only an explicit --live opens Codex."""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

from . import __version__
from .codex import CodexRunner
from .engine import SCHEMA, digest, markdown, run, save, validate
from .grading import decode, grade
from .review import agreement, prepare, reveal


def read_versioned(path, schema):
    data = decode(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != schema:
        raise ValueError(f"{path.name} requires integer schema {schema}")
    return data


def load(root):
    spec = read_versioned(root / "suite.json", 1)
    if spec["framework"] != __version__:
        raise ValueError(f"Suite requires schema 1 and installed framework {__version__}")
    if set(spec) - {"schema", "framework", "project", "inputs", "suites", "cases", "command", "adapter"}:
        raise ValueError("Unknown suite field")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", spec["project"]):
        raise ValueError("Invalid project name")
    adapter = None
    inputs = {}
    if spec.get("adapter") == "lab.py":
        if "command" in spec or "cases" in spec:
            raise ValueError("Choose an adapter or declarative cases")
        path = root / "lab.py"
        if path.is_symlink():
            raise ValueError("Refusing linked adapter")
        module = importlib.util.spec_from_file_location("lab", path)
        adapter = importlib.util.module_from_spec(module)
        sys.path.insert(0, str(root))
        try:
            module.loader.exec_module(adapter)
        finally:
            sys.path.pop(0)
        inputs["lab.py"] = digest(path.read_text())
        cases = adapter.cases()
    else:
        cmd = spec.get("command")
        if ("adapter" in spec or not isinstance(cmd, list) or not cmd
                or not all(isinstance(x, str) and x for x in cmd)):
            raise ValueError("Supply lab.py or a command argument list")
        cases = spec["cases"]
    if not isinstance(spec["inputs"], list) or not spec["inputs"]:
        raise ValueError("Declare the files used by the runner")
    for pattern in spec["inputs"]:
        if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
            raise ValueError("Use project relative inputs")
        matches = sorted(p for p in root.parent.glob(pattern) if p.is_file())
        if not matches or any(not p.resolve().is_relative_to(root.parent) for p in matches):
            raise ValueError(f"Missing or external input {pattern}")
        for path in matches:
            inputs[str(path.relative_to(root.parent))] = digest(path.read_bytes().hex())
    validate({"local": ""}, cases)
    if not hasattr(adapter, "grade"):
        for family in cases.values():
            for turns in family:
                for turn in turns:
                    if "exact_answer" in turn:
                        if "expected" in turn or "grader" in turn:
                            raise ValueError("Use exact_answer alone")
                    elif turn.get("grader") == "review":
                        if "expected" in turn:
                            raise ValueError("A review turn cannot also supply an answer key")
                    elif turn.get("grader") not in {"exact", "number", "json"} or "expected" not in turn:
                        raise ValueError("Specify a grading rule for each turn")
    suites = spec["suites"]
    if "offline" not in suites or set(suites) - {"offline", "smoke", "targeted", "release"}:
        raise ValueError("Unknown suite or missing offline suite")
    for names in suites.values():
        if not isinstance(names, list) or not names or len(names) != len(set(names)) or set(names) - cases.keys():
            raise ValueError("Missing or repeated family")
    if set().union(*suites.values()) != cases.keys():
        raise ValueError("Unscheduled family")
    if "release" in suites and (set(suites.get("smoke", [])) | set(suites.get("targeted", []))) - set(suites["release"]):
        raise ValueError("Release suite dropped a behavioral control")
    return spec, adapter, cases, inputs


def execute(args):
    root = Path.cwd() / "evaluations"
    out = root / "runs" / args.name
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.name) or out.resolve() != out or args.limit < 1:
        raise ValueError("Use a simple run name, real directory and positive call limit")
    if args.against and args.action != "report":
        raise ValueError("Use --against with report")
    if args.action in ("review", "agreement", "reveal"):
        if args.live or args.suite or args.focus or args.baseline or args.candidate:
            raise ValueError("Review uses only saved answers")
        if args.action == "review":
            prepare(out)
            print("Fill in verdict and reason for every row in review.json before reveal.")
            return 0
        if args.action == "agreement":
            total, differences = agreement(out)
            print(f"{total - len(differences)}/{total} matching verdicts")
            for row, case, first, peer in differences:
                print(f"Row {row} · {case} · {first} / {peer}")
            return int(bool(differences))
        judgments = reveal(out)
        for key, row in judgments.items():
            print(f"{key} — automatic {row['automatic']} · review {row['verdict']}")
        return int(any(row["verdict"] != "pass" or row["automatic"] == "fail"
                       for row in judgments.values()))
    if args.action == "report":
        current = read_versioned(out / "summary.json", SCHEMA)
        print(markdown(current))
        if args.against:
            other = root / "runs" / args.against
            if not re.fullmatch(r"[A-Za-z0-9_-]+", args.against) or other.resolve() != other:
                raise ValueError("Invalid comparison name")
            previous = read_versioned(other / "summary.json", SCHEMA)
            if (current["protocol"] != previous["protocol"] or
                    current["state"] != "complete" or previous["state"] != "complete"):
                raise ValueError("Compare complete runs using the same protocol")
            print(f"## First results against {args.against}")
            for label, results in current["first"].items():
                prior = previous["first"][label]
                for arm in sorted(set(prior) | set(results)):
                    print(f"- {label} {arm} — {prior.get(arm, 'missing')} -> {results.get(arm, 'missing')}")
        return 0
    spec, adapter, cases, inputs = load(root)
    if args.action == "validate":
        print(f"{spec['project']} · {len(cases)} families · regression-lab {__version__}")
        return 0
    plan = out / "plan.json"
    if args.action == "resume":
        if args.suite or args.focus or args.baseline or args.candidate:
            raise ValueError("Resume uses the saved plan. Change only the limit.")
        if plan.is_symlink() or not (out / "private.json").is_file():
            raise ValueError("No resumable checkpoint")
        options = decode(plan.read_text())
    else:
        if out.exists():
            raise ValueError("Run exists. Use resume or a new --name.")
        if args.action == "compare" and not (args.baseline and args.candidate and args.live):
            raise ValueError("Compare requires --live, --baseline and --candidate")
        options = dict(suite=args.suite or ("smoke" if args.live else "offline"),
                       focus=args.focus, live=args.live,
                       baseline=str(args.baseline.resolve()) if args.baseline else None,
                       candidate=str(args.candidate.resolve()) if args.candidate else None)
    if options["live"] != args.live:
        raise ValueError("Resuming a live run requires --live again")
    suite = options["suite"]
    names = spec["suites"][suite]
    if options["focus"]:
        if options["focus"] not in names or suite != "targeted":
            raise ValueError("Use --suite targeted with an eligible --focus family")
        names = [options["focus"]]
    selected = {name: cases[name] for name in names}
    if hasattr(adapter, "preflight"):
        adapter.preflight()
    if args.live:
        if suite == "offline" or not hasattr(adapter, "arms"):
            raise ValueError("This suite has no live runner")
        paths = [Path(options[k]) if options[k] else None for k in ("baseline", "candidate")]
        arms = adapter.arms(*paths)
        runner = CodexRunner()
        cli, command = runner.cli, runner.command
    else:
        if options["baseline"] or options["candidate"] or (adapter and suite != "offline"):
            raise ValueError("Use --live for model comparisons")
        arms, cli = {"local": ""}, sys.version
        command = spec.get("command")
        if adapter:
            runner = adapter.offline
        else:
            def runner(request):
                result = subprocess.run(command, input=request, text=True, capture_output=True,
                                        timeout=30, check=True)
                return {"response": result.stdout}
    validate(arms, selected)
    if args.action != "resume":
        out.mkdir(parents=True, mode=0o700)
        save(plan, options)
    summary = run(out, arms, selected, runner, args.limit, cli, project=spec["project"],
                  inputs=[spec, inputs, options], judge=getattr(adapter, "grade", grade),
                  command=command, raw=not args.live)
    print(markdown(summary))
    if summary["state"] != "complete":
        return 2
    return int(any(v["fail"] or v["unresolved"] for v in summary["totals"].values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("action", choices=["validate", "run", "compare", "resume", "report",
                                           "review", "agreement", "reveal"])
    parser.add_argument("--against")
    parser.add_argument("--name", default="latest")
    parser.add_argument("--suite", choices=["offline", "smoke", "targeted", "release"])
    parser.add_argument("--focus")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--candidate", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true")
    mode.add_argument("--offline", action="store_true")
    try:
        return execute(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
