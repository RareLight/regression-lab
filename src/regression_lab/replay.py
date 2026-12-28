"""Check a completed experiment offline without resuming or editing its evidence."""
from pathlib import Path
from tempfile import TemporaryDirectory

from .engine import SCHEMA, digest, run, summarize
from .grading import grade
from .review import read


def verify(out, arms, families, *, judge=grade, repeat=True, raw=False):
    """Return the number of matched replies. A mismatch raises ValueError."""
    if out.is_symlink():
        raise ValueError("Refusing linked run")
    saved = read(out / "private.json")
    original = read(out / "summary.json")
    if not isinstance(saved, dict) or not isinstance(original, dict):
        raise ValueError("Expected a checkpoint and summary")
    # The original pilot predates schema numbers and checkpoint checksums.
    legacy = set(saved) == {"signature", "cli", "command", "arms", "answers", "interruptions"}
    if not legacy:
        checksum = saved.pop("checksum", None)
        if (type(saved.get("schema")) is not int or saved["schema"] != SCHEMA
                or saved.get("state") != "complete" or digest(saved) != checksum):
            raise ValueError("Replay requires an intact, completed checkpoint")
    if (original.get("state") != "complete" or not isinstance(saved.get("answers"), dict)
            or not saved["answers"]):
        raise ValueError("Replay requires a completed run")

    answers = saved["answers"]
    required = {"prompt", "response", "verdict", "reason", "seconds"}
    if any(not isinstance(row, dict) or not required <= row.keys() for row in answers.values()):
        raise ValueError("Incomplete saved reply")
    remaining = iter(answers.values())

    def reply(prompt):
        row = next(remaining, None)
        if row is None or row["prompt"] != digest(prompt):
            raise ValueError("Prompt or schedule changed")
        return {"response": row["response"], "usage": row.get("usage")}

    with TemporaryDirectory() as tmp:
        target = Path(tmp)
        result = run(target, arms, families, reply, len(answers) + 1,
                     judge=judge, repeat=repeat, raw=raw)
        fresh = read(target / "private.json")
    if (result["state"] != "complete" or fresh["arms"] != saved["arms"]
            or list(fresh["answers"]) != list(answers)):
        raise ValueError("Replay diverged from the saved schedule or prompts")
    for key, row in fresh["answers"].items():
        old = answers[key]
        if (row["verdict"], row["reason"]) != (old["verdict"], old["reason"]):
            raise ValueError(f"Grading changed for {key}")
        row["seconds"] = old["seconds"]

    # Recompute aggregates with original timings and interruptions, never replay latency.
    fresh["interruptions"] = saved["interruptions"]
    if not legacy:
        for key in ("protocol", "project", "signature"):
            fresh[key] = saved[key]
    expected = summarize(fresh, result["state"], result["repeat_families"])
    if legacy:
        for key in ("schema", "version", "signature", "project", "protocol", "vs_released_first"):
            del expected[key]
        if "by_family" not in original:
            del expected["by_family"]
    else:
        expected["version"] = saved["version"]
    if digest(expected) != digest(original):
        raise ValueError("Saved summary differs from the replay")
    return result["calls"]
