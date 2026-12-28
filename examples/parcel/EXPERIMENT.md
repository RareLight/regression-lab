# Parcel experiment

Can we catch a boundary error even when the test agrees with it? The contract in [parcel.py](parcel.py) includes exactly 50 kilograms. Inputs are whole grams and leading zeros do not change the weight. A parcel needs manual handling only **above** 50,000 grams.

Run the shell blocks in order in a new POSIX shell, starting at the Regression Lab repository root with version 1.0.0 installed as described in the [quick start](../../README.md#try-it-offline). This exercise uses only a disposable copy. No model, adapter or network is needed.

## Plan

Treat the shipped program as the repair. Seed a faulty baseline that rejects exactly 50,000 grams and a second candidate that compares digit strings. Predict that the numeric repair alone will satisfy all four cases. A failure on valid padding rules out a candidate even if it handles the threshold correctly. Reserve a new padded boundary input until the choice is frozen. After publication this example is a known control.

Budget 20 local calls for five four-case runs plus one confirmation input. No repeats or subjective scoring are needed. Stop if an assertion fails to distinguish the intended fault or a control unexpectedly fails.

## Make a disposable copy

```sh
set -e
expect_status() {
    expected=$1
    shift
    actual=0
    "$@" || actual=$?
    test "$actual" -eq "$expected"
}
lab_tmp=$(mktemp -d)
mkdir -p "$lab_tmp/evaluations"
cp examples/parcel/parcel.py "$lab_tmp/repair.py"
cp examples/parcel/evaluations/suite.json "$lab_tmp/key.json"
cd "$lab_tmp"
sed 's/grams > 50000/grams >= 50000/' repair.py > fault.py
sed 's/grams > 50000/raw > "50000"/; s/grams = int(sys.stdin.read())/raw = sys.stdin.read().strip()/' repair.py > strings.py
cp fault.py parcel.py
python3 - <<'PY'
import json
from pathlib import Path
suite = json.loads(Path("key.json").read_text())
turn = suite["cases"]["boundary"][1][0]
assert turn == {"request": "50000", "exact_answer": "standard"}
turn["exact_answer"] = "manual"
Path("evaluations/suite.json").write_text(json.dumps(suite))
PY
regression validate
```

## Challenge the answer key

The first run should pause after one call (exit 2). Resume without changing any files. The faulty baseline should pass all four checks against the bad key. The correct program should then fail exactly one check (exit 1). The helper checks the expected nonzero statuses. Inspect the state and case names too.

```sh
expect_status 2 regression run --offline --name badkey_fault --limit 1
regression resume --name badkey_fault
cp repair.py parcel.py
expect_status 1 regression run --offline --name badkey_repair
regression report --name badkey_repair --against badkey_fault
```

The transition at `boundary.2.1` is `pass -> fail`. Inspect that one input. Exactly 50 kg is 50,000 g, which the contract includes. The bad key was rewarding the defect. A successful validation checked the suite structure only.

## Restore the key and reassess all variants

Preserve the first runs. Use new names and the same corrected key throughout. The repaired version should pass all four checks. Each competitor should fail one.

```sh
cp key.json evaluations/suite.json
cp fault.py parcel.py
expect_status 1 regression run --offline --name fault
cp repair.py parcel.py
regression run --offline --name repair
cp strings.py parcel.py
expect_status 1 regression run --offline --name strings
regression report --name repair --against fault
regression report --name strings --against fault
expect_status 2 regression report --name repair --against badkey_repair
```

The repair gains the boundary without a loss. The string comparison also gains the boundary but loses `padding.1.1`. The leading zero makes `050001` sort before `50000` despite the larger weight. The fault and the string comparison both score 3/4 for different reasons. Compare individual transitions. Comparing across the different answer keys with `--against` should be refused.

## Confirm and retain

Freeze the numeric repair. Use a padded input exactly at the threshold to combine both conditions. Stop and investigate if it fails. This last assertion runs directly outside the recorded suite.

```sh
cp repair.py parcel.py
result=$(printf '00050000\n' | python3 parcel.py)
test "$result" = standard
printf '%s\n' "$result"
```

Exit the disposable shell when finished. Keep the existing [boundary and padding tests](evaluations/suite.json). They separately detect both seeded faults. The confirmation input is now available for regression testing if their interaction becomes a concern. Keep further tuning separate from independent confirmation.

## Decision record

- **Owner and scope.** Parcel maintainer, local example only. The alternatives above are reproducible edits to the 1.0.0 example. Restore `repair.py` and `key.json` in the disposable copy to return to the shipped behavior.
- **Method.** Exact answers, independent local commands, fixed project and interpreter. No reviewer, model or order-dependent conversation. The original run resumes with `regression resume --name badkey_fault` only while the faulty program and altered key are still in place.

| Comparison | Matched first outcomes | Decision |
| --- | --- | --- |
| badkey_fault → badkey_repair | Three shared passes, one apparent regression | Fix the answer key and preserve both records |
| fault → repair | Three shared passes, one gain | Keep numeric conversion and the strict greater-than comparison |
| fault → strings | Two shared passes, one gain, one regression | Reject lexical ordering |
| Frozen repair | One padded boundary confirmation passed | Retain both independent checks |

The five runs used 20 calls including the resumed run. No replies were missing and no trials were repeated. The separate confirmation used one more process. This exercise demonstrates the method on whole grams. It says nothing about malformed inputs or production shipping policy.
