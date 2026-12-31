# Regression Lab

Did the change actually fix the problem? What else changed in the process?

Regression Lab is a Python command-line tool for running the same cases before and after a change. It saves the results, shows which cases improved or got worse, and lets you resume an interrupted run. Use it to compare code, prompts or model responses.

For example, two versions of a shipping calculator can both pass three of four tests. One gets the weight limit wrong. The other mishandles leading zeros. The [Parcel walkthrough](examples/parcel/EXPERIMENT.md) shows how to tell the difference, even when the original test agrees with the bug.

If you just want to use [Prompt Workshop or Project Realignment](https://github.com/RareLight/plugin-marketplace#readme), install the plugin. Regression Lab is for testing changes.

## Try it offline

From a fresh checkout, use Python 3.10 or later. Installation requires the [build backend](pyproject.toml). The installed package uses the standard library. The example runs locally without a model or an account.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
cd examples/parcel
regression validate
regression run --offline --name first
regression report --name first
```

Expect **four passes**. Exactly 50,000 grams qualifies for standard handling. One gram more requires manual handling, whether it’s written as `50001` or `050001`.

### Resume a paused run

Still in `examples/parcel`, try stopping after one case. The first command deliberately exits with status 2.

```sh
regression run --offline --name short --limit 1
regression resume --name short
regression report --name short --against first
```

Resume with the same environment and inputs. If you change the experiment, give it a new name. Avoid running two processes that write to the same run. [Python execution and replay](docs/DESIGN.md#python-execution-and-offline-replay)

## Adopt in a project

**Use a trusted checkout.** Commands and Python adapters run with your permissions. Validation can load adapter code. Keep `evaluations/runs/` private and add it to `.gitignore`. Saved evidence can include raw replies, local paths, settings and answer keys.

1. Pin a reviewed commit in your test dependencies with `regression-lab @ git+https://github.com/RareLight/regression-lab.git@<full-commit>`.
2. Copy [the example suite](examples/parcel/evaluations/suite.json) to `evaluations/suite.json`. Set the project, command, input files and expected results. Match `framework` to `regression --version`.
3. Start with a real failure and a similar input that should still work. Run `regression validate` and `regression run --offline` from your project root.
4. Keep your existing tests. Add a [Python adapter](docs/DESIGN.md) if the setup or scoring needs one. Your project defines correct behavior and decides what to release.

## Plan an experiment

Write down what would change your mind. If the smallest fix passes the original failure and preserves the nearby valid case, you may be done. If two changes interact, try them separately and together. See the [experiment guide](EXPERIMENTS.md) and [short decision record](docs/EXPERIMENT_RECORD.md#ordinary-development).

### Run levels

| Command | What runs |
| --- | --- |
| `regression run --offline` | Local checks, the default |
| `regression run --suite smoke --name quick` | A small sample |
| `regression run --suite targeted --focus boundary --name fix` | One family of cases, here Parcel’s weight limit |
| `regression run --suite release --name final` | All declared release cases |

### Opt-in model comparisons

For a project with a live adapter, sign in to Codex with ChatGPT. Check the [runner](src/regression_lab/codex.py) and what you’re sending. Use public guidance and synthetic requests. Substitute your paths below. Run `resume` only if the comparison pauses.

```sh
regression compare --live --baseline /path/to/released/plugin --candidate plugin --name pair --limit 12
regression resume --live --name pair --limit 12
regression report --name pair
```

Each invocation allows up to 12 new calls in this example. A split in automatic scores triggers at most one matched repeat of the family. A forbidden marker stops further calls. If grading fails after a reply arrives, resume with unchanged inputs to retry scoring.

Each live call gets a temporary home, profile and read-only workspace. The runner links your file-backed login for the call and disables inherited project instructions, memories, plugins, shell access, apps, web, hooks and subagents. Supply any intended context explicitly. Test actual plugin installation, selection and persistent chats separately. See [isolation details](docs/DESIGN.md#live-context-isolation).

### Review prose without seeing the configurations

1. Once the run completes, use `regression review --name pair`. For an offline example, substitute `first` for `pair`.
2. In `evaluations/runs/pair/review.json`, give each reply a reason and a verdict of `pass`, `partial`, `fail` or `unresolved`. Preserve the IDs, order and evidence.
3. For a second opinion, start both reviewers with separate blank copies. Save the second review as `peer.json` and run `regression agreement --name pair` before revealing versions.
4. Run `regression reveal --name pair` to see the judgments alongside the automatic scores.

The sheets contain verbatim replies. Keep them private. Human review leaves the original grades and CI status intact. A `review` grader stays unresolved automatically. [Worked example](docs/archive/MODEL_COMPARISON.md)

## Command results

| Command | Exit 0 | Exit 1 | Exit 2 |
| --- | --- | --- | --- |
| `validate`, `review`, `report` | Checked, prepared or printed | — | Invalid inputs or missing evidence |
| `run`, `compare`, `resume` | All automatic checks passed | Failed or unresolved cases | Paused, blocked or invalid |
| `agreement` | Verdicts match | Reviewers differ | Invalid evidence |
| `reveal` | Reviews passed, no automatic failure | Other completed judgments | Invalid evidence |

A successful `report` means the report was readable. Check the actual scores. If a command stops unexpectedly, check the error and saved state before retrying.

## Upgrading during 1.x

Update the pinned revision and suite version together. Keep the original environment and runs for resume or rollback. Version 1.0.1 reads previous reports and isolates live profiles. Rerun comparisons that may have inherited instructions. [Compatibility policy](docs/DESIGN.md#compatibility-policy) · [Frozen examples](tests/compat/README.md)

### Upgrade and rollback

Try the new wheel in a disposable checkout. Run project tests, offline checks and an old report. Confirm the changed runner refuses an old checkpoint. To roll back, restore the previous dependency, suite and environment together.

## Routine monitoring

Run `python -m unittest discover -s tests -v` at the repository root. [CI](.github/workflows/test.yml) also runs Parcel and the [catalog](experiments/catalog/README.md) and [benchmark](experiments/benchmarks/README.md) checks offline.

## Experimental methods and archive

[Extended history reviews](EXPERIMENTS.md#review-prior-evidence) and [evolutionary refinement](experiments/EVOLUTION.md) need explicit approval. See the [research archive](docs/archive/REFINEMENT.md#research-archive) and [implementation checklist](IMPLEMENTATION_CHECKLIST.md).

[GNU AGPL v3 only](LICENSE)
