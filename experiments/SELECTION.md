# Rehearse branch selection offline

Use this exercise to check the [selection rules](EVOLUTION.md#select-parents-and-a-finalist) before running a search. It uses six prewritten predicates and a fixed answer key. It tests process decisions without measuring prompt quality or producing a method comparison.

The [Parcel contract](../examples/parcel/parcel.py) makes handling manual only above 50,000 grams. Leading zeros have no effect. Protect the ordinary inputs 49999 and 50001. On the four selection inputs, record which cases each candidate passes. All predicates receive the entire set here so we can inspect even a disqualified candidate. Order equally successful candidates by simplicity, then creation order.

| Candidate | Change from parent | Selection wins among 50000, 050000, 050001, 100000 | Decision |
| --- | --- | --- | --- |
| base | Compare digit strings | First two | Keep available as the original |
| normalize | Strip leading zeros from base | First three | Keep the equality behavior |
| numeric | Parse numbers, using an inclusive threshold | Last two | Keep the only eligible solution to 100000 |
| verbose | Also strip whitespace before normalization | First three | No additional win over normalize |
| unsafe | Replace the numeric comparison with inequality | All four | Reject because 49999 now requires manual handling |
| strict | Correct the comparison in numeric | All four | Passes both protections and replaces the specialists |

With Regression Lab 1.0.0 installed, run the following in Python 3.10 or later with assertions enabled. It pauses after five of the first six calls, refuses to rank partial results, then resumes with one remaining call. All files are temporary.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from regression_lab import engine, replay

def cases(rows):
    return {
        "parcel": [[{"request": value, "exact_answer": label}] for value, label in rows]
    }

suite = cases([("49999", "standard"), ("50001", "manual"),
               ("50000", "standard"), ("050000", "standard"),
               ("050001", "manual"), ("100000", "manual")])
rules = {
    "base": lambda s: s > "50000",
    "normalize": lambda s: s.lstrip("0") > "50000",
    "numeric": lambda s: int(s) >= 50000,
    "verbose": lambda s: s.strip().lstrip("0") > "50000",
    "unsafe": lambda s: int(s) != 50000,
    "strict": lambda s: int(s) > 50000,
}
arms = {"local": ""}
spent = 0

def check(path, name, tasks, limit):
    if not 0 < limit <= 38 - spent:
        raise ValueError("Outside remaining allowance")

    def reply(value):
        global spent
        assert spent < 38
        spent += 1
        return {"response": "manual" if rules[name](../examples/parcel/value) else "standard"}

    return engine.run(path, arms, tasks, reply, limit, inputs=[name],
                      raw=True, repeat=False)

def wins(result):
    if result["state"] != "complete":
        return None
    scores = [row["local"] for row in result["first"].values()]
    if len(scores) != 6 or "unresolved" in scores or scores[:2] != ["pass", "pass"]:
        return None
    return {i for i, score in enumerate(scores[2:]) if score == "pass"}

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    paused = check(root / "base", "base", suite, 5)
    assert paused["state"] == "paused" and wins(paused) is None and spent == 5
    uncertain = [{"local": grade} for grade in ["pass"] * 5 + ["unresolved"]]
    assert wins({"state": "complete", "first": dict(enumerate(uncertain))}) is None
    parents = {}
    for name in rules:
        path = root / name
        result = check(path, name, suite, 1 if name == "base" else 6)
        assert replay.verify(path, arms, suite, repeat=False, raw=True) == 6
        score = wins(result)
        if name == "base":
            assert score == {0, 1}
            # Complete first scores cannot substitute for pending required repeats.
            assert wins(dict(result, state="paused")) is None
        if name == "verbose":
            assert score == parents["normalize"] == {0, 1, 2}
        if name == "unsafe":
            assert result["failures"] == 1 and score is None
            assert result["totals"]["local"]["pass"] == 5
            assert parents == {"normalize": {0, 1, 2}, "numeric": {2, 3}}
            print("Parents:", ", ".join(parents))
        if score is None or any(score <= prior for prior in parents.values()):
            continue
        parents = {k: v for k, v in parents.items() if not v < score}
        parents[name] = score

    assert parents == {"strict": {0, 1, 2, 3}} and spent == 36
    finalist, = parents
    print("Finalist:", finalist)
    confirmation = cases([("9", "standard"), ("000050001", "manual")])
    result = check(root / "confirm", finalist, confirmation, 38 - spent)
    assert result["state"] == "complete" and result["totals"]["local"]["pass"] == 2
    assert replay.verify(root / "confirm", arms, confirmation, repeat=False, raw=True) == 2
    try:
        check(root / "extra", finalist, confirmation, 1)
    except ValueError as exc:
        assert str(exc) == "Outside remaining allowance"
    else:
        raise AssertionError("Budget overrun accepted")
    assert spent == 38 and not (root / "extra").exists()
    print("Verified", spent, "local replies")
```

Expect parents `normalize` and `numeric`, finalist `strict` and 38 verified replies. A decision based on the number of wins alone would lose the numeric specialist or admit the faulty comparison. The example assumes simpler variants appear first when scores tie. Its two confirmation inputs are public teaching examples and cannot serve as unseen evidence.
