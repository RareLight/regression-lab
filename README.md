# Regression Lab

Check a change against the behavior a project promises. The project owns the requirements, fixtures and release decision. Regression Lab runs matched cases, saves checkpoints and compares results. The installed 1.0.1 wheel uses only the Python standard library.

## Try it offline

Use a fresh checkout with Python 3.10 or later. Installation needs the [build backend](pyproject.toml). The [Parcel example](examples/parcel/evaluations/suite.json) needs no model, account or network.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
cd examples/parcel
regression validate
regression run --offline --name first
regression report --name first
```

Expect four passes. Exactly 50,000 grams is standard, one gram above requires manual handling and leading zeros preserve the answer. Use a fresh run name for each new comparison. The [walkthrough](examples/parcel/EXPERIMENT.md) demonstrates a faulty answer key and a repair in a disposable copy.

## Plan an experiment

1. **Core** — Derive the expected result from the requirement. Compare the original and the smallest repair on the failing example and a nearby valid case. Keep the regression and [record the decision once](docs/EXPERIMENT_RECORD.md#ordinary-development). Stop when those checks settle the question and the project's required checks pass.
2. **Advanced** — When results conflict, changes interact or a safeguard might be lost, use the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle) to choose the extra checks that could change the decision.

## Adopt in a project

1. Install a reviewed revision in a development environment. Pin the full commit in the project's test requirements, for example `regression-lab @ git+https://github.com/RareLight/regression-lab.git@<full-commit>`. Never ship the dependency inside an evaluated plugin.
2. Add `evaluations/runs/` to the project's Git ignore file. Copy the example's **suite file only** and adjust the project name, command, tracked inputs and tests. The CLI runs at project root.
3. Start with a real defect and the nearest valid control. State what must change and what must stay the same. Keep private inputs and scoring keys away from the system under test.
4. Run `regression validate` and `regression run --offline` on a clean checkout. Pin your other development dependencies separately. Keep release credentials out of the test job.
5. Use a [project adapter](docs/DESIGN.md) only when cases, setup or scoring need Python. Keep existing unit tests, domain checks and review gates.

### Run levels

| Command | Purpose |
| --- | --- |
| `regression run --offline` | Deterministic local controls. This is the default. |
| `regression run --suite smoke --name quick` | A small representative sample. |
| `regression run --suite targeted --focus boundary --name fix` | One named family with its controls. |
| `regression run --suite release --name final` | All declared behavioral controls. Separately run offline, installation and release checks. |

The example uses local commands for every level. For a model-backed adapter, add `--live` to behavioral runs. A bare live run selects smoke. Each name gets one directory. Run one writer per name. Exit 0 means all scored calls passed, 1 means a completed run has a miss or an unresolved verdict, and 2 indicates a pause, interruption, critical stop or CLI error. Read the state before resuming. A historical report prints evidence independently of the run's exit code.

### Opt-in model comparisons

A live adapter supplies configurations and the user requests. The Codex runner requires a ChatGPT login. It removes API-key overrides from child processes, uses an ephemeral read-only working directory and disables shell, plugins, apps, web, hooks, memories and subagents. Inspect [the pinned command](src/regression_lab/codex.py) and all supplied files first. Only send public guidance and synthetic requests. This measures behavior with supplied text. Check real installation, selection, file access and persistent threads separately.

```sh
regression compare --live --baseline /path/to/released/plugin --candidate plugin --name pair --limit 12
regression resume --live --name pair --limit 12
regression report --name pair
```

Each model call starts with a temporary user home, Codex profile and workspace. An existing file-backed ChatGPT login is linked for the duration of the call. The runner disables project document loading and parent project discovery. Pass any intentional guidance explicitly. A fresh run is required when the earlier result may depend on global or project instructions. See [isolation and compatibility](docs/DESIGN.md#live-context-isolation).

The limit applies to new calls per invocation. Resume after an interruption or allowance reset. A configuration split triggers at most one matched repeat of the entire family. Ties stop after the first pass. A detected forbidden marker blocks further calls. Never infer safety from the absence of a marker alone.

If a grader errors after a reply arrives, resume with the same environment and inputs to retry scoring without reissuing that request. Keep the old directory if the fix changes the adapter or framework. Use a new run name for a changed experiment.

### Review prose without seeing the configurations

Use this when a structured answer can be correct while the recommended action is wrong. Define the decision and examples of acceptable advice in the project rubric before reading replies. A turn with `"grader": "review"` remains automatically unresolved. A completed run with unresolved answers exits 1. You can also review mechanically scored replies to audit a grader.

1. Check that the run is complete. From the project root, run `regression review --name pair`. This creates `evaluations/runs/pair/review.json` once. For a local demonstration use the completed `first` run above in place of `pair`.
2. Read only the sheet and the project rubric. Keep the sheet private. Fill in every `verdict` with `pass`, `partial`, `fail` or `unresolved` and give a specific `reason`. Leave the rows in order and preserve the IDs and evidence. Save progress in the sheet.
3. For a second opinion, start both reviewers with separate copies of the **blank** sheet and the same rubric. Save the second completed copy as `peer.json` beside `review.json`. Run `regression agreement --name pair` before revealing the configurations. It reports matching verdicts and lists disputed rows by number and case. Exit 0 means the labels match, 1 means some differ, and 2 means the evidence is invalid. Two matching failures count as agreement. Preserve both sheets and record any adjudication separately.
4. Run `regression reveal --name pair` after scoring. It saves the first reviewer's judgments in `reviewed.json` and displays them alongside the automatic verdicts. A partial, failed or unresolved review or a failed automatic check returns 1. Invalid evidence returns 2. Repeating reveal with unchanged judgments is safe.

The review commands work offline and leave the original grades, run status, repeat schedule and release policy unchanged. A review pass alone cannot resolve a run for CI. When reviewers find a difference that deserves a repeat, start a fresh matched run under a new name.

For a worked example of grading the same replies across model versions, see the [model and reviewer comparison](docs/archive/MODEL_COMPARISON.md). It separates whether the answer made the right decision from whether it introduced a new requirement.

### Resume a paused run

For a local rehearsal in `examples/parcel`, the first command deliberately pauses with exit 2 after one call. Check the saved state before resuming.

```sh
regression run --offline --name short --limit 1
regression resume --name short
regression report --name short --against first
```

Use the original environment and input snapshots. A changed experiment needs a new run. [Python callers](docs/DESIGN.md#python-execution-and-offline-replay) can use the existing scheduler and replay interface directly.

## Upgrading during 1.x

The [compatibility policy](docs/DESIGN.md#compatibility-policy) covers commands, suite and report formats, adapters and supported Python calls. Update the pinned revision and suite version together. Keep the original environment for interrupted work. See the [frozen examples](tests/compat/README.md) for upgrade checks.

Version 1.0.1 isolates the user profile for each live call. Pin the new revision and update the suite framework together before starting a new run. Previous reports remain readable.

In 1.0.0, only a failing grade can trigger a forbidden-marker stop. A passing or unresolved explanation starting with `Forbidden marker` could previously stop the experiment. Custom graders that detect a transformed marker must return `fail` with that prefix. Literal markers still stop before custom grading.

## Evidence and maintenance

### Upgrade and rollback

Keep the old environment and run directories intact. In a disposable checkout install the candidate wheel in a fresh environment, match the suite's `framework` field to `regression --version`, and run the project checks plus `regression validate` and `regression run --offline`. Use `regression report` to check older schema 1 summaries. A changed runner must refuse to resume the old checkpoint. To roll back, restore the earlier test requirement, suite and environment together and resume the original run there. Publish an immutable revision before updating consumer pins.

### Command results

| Command | Exit 0 | Exit 1 | Exit 2 |
| --- | --- | --- | --- |
| `validate`, `review`, `report` | Validated, prepared or printed | — | Invalid inputs or unavailable evidence |
| `run`, `compare`, `resume` | Complete with all automatic checks passing | Complete with failures or unresolved replies | Incomplete, blocked or invalid invocation |
| `agreement` | All labels match | At least one difference | Invalid evidence |
| `reveal` | Every review passed and no automatic failure | Other completed judgments | Invalid evidence |

These codes describe ordinary command outcomes. An account check, build problem or unexpected adapter exception can terminate the process separately. Inspect the diagnostic and run state before retrying. A successful report command only confirms the report was read.

Treat the entire run directory as private. The JSON summary and Markdown report show first results and totals. The private checkpoint contains actual replies, the blind review key, settings and fingerprints. The plan may contain absolute paths. The blind file removes arm labels and grading keys but contains verbatim replies. Review and sanitize any exported material. Use local, trusted suites only. Python adapters and commands execute with your permissions, including during validation of adapters.

Read [design and compatibility](docs/DESIGN.md) for scoring, historical comparisons, safe upgrades and limitations. See the [implementation checklist](IMPLEMENTATION_CHECKLIST.md) for adoption and release criteria.

## Routine monitoring

From the repository root, run `python -m unittest discover -s tests -v` to check the installed package. The [CI workflow](.github/workflows/test.yml) also checks Parcel and the offline [catalog](experiments/catalog/README.md) and [benchmark](experiments/benchmarks/README.md) tests across supported Python versions on pushes, pull requests and Wednesdays at 06:07 UTC. These checks use no models and publish no releases. Each consumer runs its own offline suite.

On failure, compare the affected Python version, dependency revision and fixture with the last passing run. Follow the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle). Change the runner only for a shared need or a failure of its contract.

## Experimental methods and archive

- **Experimental** — If focused checks stall, an agent may [propose a bounded experiment](EXPERIMENTS.md#propose-an-experiment). [Evolutionary refinement](experiments/EVOLUTION.md) and [extensive history review](EXPERIMENTS.md#review-prior-evidence) stay off until the user explicitly requests or approves them.
- **Archive** — Consult [completed pilots, benchmarks and rejected alternatives](docs/archive/REFINEMENT.md#research-archive) for reference. See the [implementation checklist](IMPLEMENTATION_CHECKLIST.md) for decisions and reopening conditions.

Licensed under the [GNU Affero General Public License version 3 only](LICENSE).
