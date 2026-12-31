# Parcel experiment

What if the code and the test are both wrong?

[Parcel](parcel.py) accepts whole grams. A parcel weighing **exactly 50 kg** gets standard handling. Anything heavier needs manual handling. Leading zeros make no difference.

We’ll change the program and the answer key to reject 50,000 grams, then compare two fixes. Only one should handle both the boundary and leading zeros. We’ll save a new input for a final check.

## Make a disposable copy

[Install Regression Lab](../../README.md#try-it-offline) and start at the repository root. Run the blocks in order in the same fresh POSIX shell with the environment activated. The experiment uses 20 local calls and one final check. Stop if you get an unexpected result.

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

The first run pauses after one call (exit 2). Resume without editing anything. The faulty program should pass all four checks. The correct one should fail a check (exit 1). `expect_status` checks the exit codes.

```sh
expect_status 2 regression run --offline --name badkey_fault --limit 1
regression resume --name badkey_fault
cp repair.py parcel.py
expect_status 1 regression run --offline --name badkey_repair
regression report --name badkey_repair --against badkey_fault
```

Look at `boundary.2.1`. Why did a fix turn a pass into a failure? The answer key says `manual` at exactly 50,000 grams. `regression validate` checked the structure of the suite. It couldn’t tell us whether that answer made sense.

## Restore the key and reassess all variants

Keep the first results. Give each new run its own name and use the same corrected key for all three.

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

| Version | Passed | What happened? |
| --- | --- | --- |
| `fault` | 3/4 | Rejected exactly 50,000 grams |
| `repair` | 4/4 | Converted to a number and checked for more than 50,000 grams |
| `strings` | 3/4 | Fixed the boundary but lost `padding.1.1` because `050001` sorts before `50000` as text |

The last command should refuse to compare results from different answer keys (exit 2).

## Confirm and retain

Keep the numeric fix. Before changing anything else, try a padded weight right at the limit. This check runs outside the recorded suite.

```sh
cp repair.py parcel.py
result=$(printf '00050000\n' | python3 parcel.py)
test "$result" = standard
printf '%s\n' "$result"
```

Expect `standard`. Exit the disposable shell when you’re done.

## Decision record

For this example, keep the numeric comparison and [both tests](evaluations/suite.json). The two 3/4 scores hide different bugs. We used exact answers and counted the first result of each case, including the resumed run. No trials were missing or repeated.

The padded boundary is now a known test. Use a fresh case for an independent check after further changes. We haven’t tested malformed input or assessed any real shipping policy.
