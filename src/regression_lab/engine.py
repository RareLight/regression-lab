"""Schedule matched conversations, preserve initial attempts and checkpoint each reply."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import re
import subprocess
import time
import tempfile

from . import __version__
from .grading import contains_marker, grade, decode

SCHEMA = 1


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def write(path, text):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        f.write(text)
    Path(f.name).replace(path)


def save(path, data):
    write(path, json.dumps(data, indent=2, allow_nan=False) + "\n")


def validate(arms, families):
    if not isinstance(arms, dict) or not arms or not isinstance(families, dict) or not families:
        raise ValueError("Missing arms or cases")
    for name in (*arms, *families):
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
            raise ValueError(f"Invalid identifier {name}")
    if any(not isinstance(v, str) or (not v.strip() and k not in ("native", "local"))
           for k, v in arms.items()):
        raise ValueError("Missing instructions")
    for conversations in families.values():
        if not conversations or not isinstance(conversations, list):
            raise ValueError("Empty family")
        for turns in conversations:
            if not turns or not isinstance(turns, list):
                raise ValueError("Empty conversation")
            for case in turns:
                if not isinstance(case, dict) or not isinstance(case.get("request"), str) or not case["request"].strip():
                    raise ValueError("Missing request")
                markers = case.get("forbidden", [])
                if not isinstance(markers, list) or any(not isinstance(m, str) or not m for m in markers):
                    raise ValueError("Invalid forbidden markers")


def markdown(summary):
    rows = [f"# {summary['project']} · {summary['state']}", "",
            f"Regression Lab {summary['version']} · schema {SCHEMA} · {summary['signature'][:16]}",
            "", f"{summary['calls']} completed calls · {summary['interruptions']} interruptions · "
            f"{summary['unstable']} changed verdicts on repeat · {summary['seconds']} s",
            f"Recorded tokens {dict(summary['tokens'])} · repeated families {summary['repeat_families']}",
            "", "| Configuration | Pass | Fail | Unresolved |", "| --- | ---: | ---: | ---: |"]
    for arm, counts in summary["totals"].items():
        rows.append(f"| {arm} | {counts.get('pass', 0)} | {counts.get('fail', 0)} | "
                    f"{counts.get('unresolved', 0)} |")
    rows += ["", "Totals include repeats. Paired changes below use only matched first attempts.", ""]
    for base in ("native", "released"):
        for arm, counts in summary[f"vs_{base}_first"].items():
            rows.append(f"- {base} to {arm} — " + ", ".join(f"{k} ({v})" for k, v in counts.items()))
    rows += ["", "## First attempts", ""]
    for label, results in summary["first"].items():
        rows.append(f"- {label} — " + ", ".join(f"{arm} {v}" for arm, v in results.items()))
    return "\n".join(rows) + "\n"


def summarize(log, state, repeats):
    rows = log["answers"]
    counts = {}
    first = {}
    unstable = 0
    tokens = Counter()
    by_family = {}
    for key, row in rows.items():
        arm, case, trial = key.split("/")
        family = by_family.setdefault(case.split(".")[0], Counter())
        family["calls"] += 1
        family["seconds"] += row["seconds"]
        result = row["verdict"]
        if result == "fail":
            family["marker" if row["reason"].startswith("Forbidden marker") else "mismatch"] += 1
        counts.setdefault(arm, Counter())[result] += 1
        if trial == "1":
            first.setdefault(case, {})[arm] = result
        else:
            unstable += result != first[case][arm]
        for k, v in (row.get("usage") or {}).items():
            if k in ("input_tokens", "output_tokens"):
                tokens[k] += v

    def compare(released=False):
        comparisons = {}
        for results in first.values():
            for arm, result in results.items():
                base = arm.removesuffix("-candidate") if released else "native"
                if base != arm and base in results:
                    pair = f"{results[base]} -> {result}"
                    comparisons.setdefault(arm, Counter())[pair] += 1
        return comparisons

    for family in by_family.values():
        family["seconds"] = round(family["seconds"], 2)
    return dict(protocol=log["protocol"], schema=SCHEMA, version=__version__, project=log["project"], signature=log["signature"],
                state=state, calls=len(rows), interruptions=len(log["interruptions"]),
                vs_native_first=compare(), vs_released_first=compare(released=True),
                failures=sum(v["fail"] for v in counts.values()), first=first,
                by_family=by_family, totals=counts, repeat_families=repeats, unstable=unstable, tokens=tokens,
                seconds=round(sum(row["seconds"] for row in rows.values()), 2))


def blind_rows(log):
    for key in log["blind_order"]:
        _, label, trial = key.split("/")
        yield {"case": label, "trial": trial, "response": log["answers"][key]["response"]}


def run(out, arms, families, runner, limit, cli="test", *, project="lab", inputs=None,
        judge=grade, repeat=True, raw=False, command=None):
    """Runner gets only the prompt. Each case and reply go separately to the local judge."""
    validate(arms, families)
    if limit < 1 or out.is_symlink():
        raise ValueError("Invalid limit or linked run")
    engine = {f.name: digest(f.read_text()) for f in Path(__file__).parent.glob("*.py")}
    protocol = digest([SCHEMA, __version__, engine, project, command, cli, families,
                       list(families), repeat, raw])
    signature = digest([protocol, arms, inputs])
    out.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = out / "private.json"
    if path.is_symlink():
        raise ValueError("Refusing linked checkpoint")
    if path.exists():
        log = decode(path.read_text())
        if log["signature"] != signature or log.pop("checksum") != digest(log):
            raise ValueError("Checkpoint damaged or inputs changed. Use a new run name.")
    else:
        log = dict(protocol=protocol, signature=signature, schema=SCHEMA, version=__version__, project=project,
                   cli=cli, command=command, arms={k: digest(v) for k, v in arms.items()},
                   answers={}, interruptions=[], blind_seed=random.SystemRandom().getrandbits(128))

    def checkpoint():
        save(path, dict(log, checksum=digest(log)))

    checkpoint()
    repeats = []

    def finish(state):
        log["state"] = state
        # Shuffle once the set is final. A resume can change every position.
        if state == "complete":
            log["blind_order"] = list(log["answers"])
            random.Random(log["blind_seed"]).shuffle(log["blind_order"])
        checkpoint()
        summary = summarize(log, state, repeats)
        save(out / "summary.json", summary)
        write(out / "report.md", markdown(summary))
        if state == "complete":
            save(out / "blind.json", list(blind_rows(log)))
        return summary

    def score(case, response):
        if judge is not grade and contains_marker(case, response):
            return "fail", "Forbidden marker"
        verdict, reason = judge(case, response)
        if verdict not in ("pass", "fail", "unresolved") or not isinstance(reason, str):
            raise ValueError("Invalid verdict or reason")
        return verdict, reason

    def conversation(turns, arm, trial, prefix, results):
        nonlocal limit
        text = ("Use no tools. Answer the current user request only. Apply any relevant "
                "skill instructions supplied below.\n" + arms[arm])
        if raw:
            text = ""
        for n, case in enumerate(turns, 1):
            label = f"{prefix}.{n}"
            key = f"{arm}/{label}/{trial}"
            text += ("\nUser request\n" if text else "") + case["request"]
            record = log["answers"].get(key)
            if record is None and "pending" not in log:
                if limit <= 0:
                    return "paused"
                start = time.monotonic()
                try:
                    reply = runner(text)
                    if not isinstance(reply, dict) or not isinstance(reply.get("response"), str) or not reply["response"].strip():
                        raise ValueError("Missing reply")
                except (ValueError, OSError, subprocess.SubprocessError) as exc:
                    log["interruptions"].append(dict(key=key, error=type(exc).__name__))
                    checkpoint()
                    return "interrupted"
                limit -= 1
                # A failed grader must not cause a second model call on resume.
                log["pending"] = dict(key=key, reply=reply, prompt=digest(text),
                                      seconds=round(time.monotonic() - start, 3))
                checkpoint()
            if record is None:
                pending = log["pending"]
                if pending["key"] != key or pending["prompt"] != digest(text):
                    raise ValueError("Pending response does not match this turn")
                reply = pending["reply"]
                verdict, reason = score(case, reply["response"])
                record = dict(reply, verdict=verdict, reason=reason,
                              seconds=pending["seconds"], prompt=pending["prompt"])
                del log["pending"]
                log["answers"][key] = record
                checkpoint()
            elif (record["prompt"] != digest(text) or not record["response"].strip()
                    or score(case, record["response"]) != (record["verdict"], record["reason"])):
                raise ValueError("Conversation changed")
            if record["verdict"] == "fail" and record["reason"].startswith("Forbidden marker"):
                return "blocked"
            results.setdefault(label, set()).add(record["verdict"])
            text += "\nPrevious assistant reply\n" + record["response"]

    for name, conversations in families.items():
        for trial in (1, 2):
            order = sorted(arms)
            random.Random(name + str(trial)).shuffle(order)
            results = {}
            for arm in order:
                for index, turns in enumerate(conversations, 1):
                    state = conversation(turns, arm, trial, f"{name}.{index}", results)
                    if state:
                        return finish(state)
            if repeat and trial == 1 and any(len(values) > 1 for values in results.values()):
                repeats.append(name)
            else:
                break
    return finish("complete")
