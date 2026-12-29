# Regression Lab

A lightweight framework for evidence-driven software evaluation, regression testing, comparative experimentation and iterative improvement. Projects own their fixtures, expected behavior and release decisions. Regression Lab manages scheduling, isolated histories, checkpoints, mechanical grading and comparison reports.

Regression Lab 1.0.0 supports Python 3.10 and later. Use a maintained Python release for new environments. The installed wheel uses only the standard library. Model trials are optional.

For a project with its own trial scheduler, see the [Python execution and offline replay interfaces](DESIGN.md#python-execution-and-offline-replay). Most projects can use the CLI and an adapter.

## Upgrading during 1.x

The [compatibility policy](DESIGN.md#compatibility-policy) covers commands, suite and report formats, adapters and supported Python calls. Update the pinned revision and suite version together. Keep the original environment for interrupted work. See the [frozen examples](tests/compat/README.md) for upgrade checks.

In 1.0.0, only a failing grade can trigger a forbidden-marker stop. A passing or unresolved explanation starting with `Forbidden marker` could previously stop the experiment. Custom graders that detect a transformed marker must return `fail` with that prefix. Literal markers still stop before custom grading.

## Plan an experiment

Start with an independent requirement and the smallest check that can settle the decision. See [how to challenge a check](EXPERIMENTS.md#challenge-an-evaluation) and [when to use search](EVOLUTION.md#when-search-helps).

Record ordinary work in [three lines](EXPERIMENT_RECORD.md#ordinary-development), including when the first fix succeeds. The [first review](EVIDENCE.md) shows how to count follow-ups. Use the [offline refinement benchmarks](examples/benchmarks/README.md) to check whether a comparison can distinguish strategies before running it.

When an earlier decision could change the work, the [decision register](DECISIONS.md) and [prior evidence questions](EXPERIMENTS.md#review-prior-evidence) are available for a targeted lookup. The [historical review pilot](HISTORY_PILOT.md) found no gain from routinely supplying both.

Use the [experiment protocol](EXPERIMENTS.md) and [copyable record](EXPERIMENT_RECORD.md) to decide what to compare, when to stop and which findings to keep as tests. Follow the [worked Parcel experiment](examples/parcel/EXPERIMENT.md) to try a faulty answer key, a repair and a competing implementation offline.

For recurring failures, the optional [evolutionary refinement protocol](EVOLUTION.md) describes a comparison with conventional edits. [Rehearse candidate selection](examples/parcel/SELECTION.md) offline before deciding whether to run that experiment.

For a software-only comparison, the [synthetic catalog](examples/catalog/README.md) compares an engineered index with bounded searches and verifies the finalists against a separate reference.

The [test ordering study](examples/benchmarks/ORDERING.md) compares equal search budgets, verifies where parent choices diverged and shows why the selection winner still needed fresh workloads.

The [prospective decision study](examples/benchmarks/DECISION.md) tests when to stop and when to spend more on search. Automatic selection remains disabled.

## Try it offline

From a checkout of this repository, create a virtual environment and install the package. Building from source needs the build backend specified in [pyproject.toml](pyproject.toml).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m unittest discover -s tests -v
cd examples/parcel
regression validate
regression run --offline --name first --limit 1
# Exit 2 with a paused checkpoint is expected here.
regression resume --name first
regression report --name first
```

The [parcel example](examples/parcel/evaluations/suite.json) tests an inclusive weight threshold and a zero-padded input. It runs a local program with no plugin, model account or project adapter. Change the comparison in [parcel.py](examples/parcel/parcel.py) to `>=` and run again with a new name. The boundary case should fail.

```sh
regression run --name changed
regression report --name changed --against first
```

## Adopt in a project

1. Install a reviewed revision in a development environment. Pin the full commit in the project's test requirements, for example `regression-lab @ git+https://github.com/RareLight/regression-lab.git@<full-commit>`. Never ship the dependency inside an evaluated plugin.
2. Add `evaluations/runs/` to the project's Git ignore file. Copy the example's **suite file only** and adjust the project name, command, tracked inputs and tests. The CLI runs at project root.
3. Start with a real defect and the nearest valid control. State what must change and what must stay the same. Keep private inputs and scoring keys away from the system under test.
4. Run `regression validate` and `regression run --offline` on a clean checkout. Pin your other development dependencies separately. Keep release credentials out of the test job.
5. Use a [project adapter](DESIGN.md) only when cases, setup or scoring need Python. Keep existing unit tests, domain checks and review gates.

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

The limit applies to new calls per invocation. Resume after an interruption or allowance reset. A configuration split triggers at most one matched repeat of the entire family. Ties stop after the first pass. A detected forbidden marker blocks further calls. Never infer safety from the absence of a marker alone.

If a grader errors after a reply arrives, resume with the same environment and inputs to retry scoring without reissuing that request. Keep the old directory if the fix changes the adapter or framework. Use a new run name for a changed experiment.

### Review prose without seeing the configurations

Use this when a structured answer can be correct while the recommended action is wrong. Define the decision and examples of acceptable advice in the project rubric before reading replies. A turn with `"grader": "review"` remains automatically unresolved. A completed run with unresolved answers exits 1. You can also review mechanically scored replies to audit a grader.

1. Check that the run is complete. From the project root, run `regression review --name pair`. This creates `evaluations/runs/pair/review.json` once. For a local demonstration use the completed `first` run above in place of `pair`.
2. Read only the sheet and the project rubric. Keep the sheet private. Fill in every `verdict` with `pass`, `partial`, `fail` or `unresolved` and give a specific `reason`. Leave the rows in order and preserve the IDs and evidence. Save progress in the sheet.
3. For a second opinion, start both reviewers with separate copies of the **blank** sheet and the same rubric. Save the second completed copy as `peer.json` beside `review.json`. Run `regression agreement --name pair` before revealing the configurations. It reports matching verdicts and lists disputed rows by number and case. Exit 0 means the labels match, 1 means some differ, and 2 means the evidence is invalid. Two matching failures count as agreement. Preserve both sheets and record any adjudication separately.
4. Run `regression reveal --name pair` after scoring. It saves the first reviewer's judgments in `reviewed.json` and displays them alongside the automatic verdicts. A partial, failed or unresolved review or a failed automatic check returns 1. Invalid evidence returns 2. Repeating reveal with unchanged judgments is safe.

The review commands work offline and leave the original grades, run status, repeat schedule and release policy unchanged. A review pass alone cannot resolve a run for CI. When reviewers find a difference that deserves a repeat, start a fresh matched run under a new name.

For a worked example of grading the same replies across model versions, see the [model and reviewer comparison](MODEL_COMPARISON.md). It separates whether the answer made the right decision from whether it introduced a new requirement.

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

Read [design and compatibility](DESIGN.md) for scoring, historical comparisons, safe upgrades and limitations. See the [implementation checklist](IMPLEMENTATION_CHECKLIST.md) for adoption and release criteria.

Licensed under the [GNU Affero General Public License version 3 only](LICENSE).

## Routine monitoring

Use the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle) to turn a reported failure into a regression, decide when to rerun affected checks and review possible duplicates. The [short record](EXPERIMENT_RECORD.md#from-a-reported-failure) fits a routine fix.

GitHub Actions runs the installed-wheel tests and Parcel offline every Wednesday at 06:07 UTC as well as on pushes and pull requests. The three consumers run their own offline checks at staggered times. Dependabot proposes weekly GitHub Actions updates separately. Scheduled runs make no model calls and publish no releases.

For a failure, retain the first failing run and compare its Python version, exact dependency revision and fixture with the last passing run. Reproduce the smallest failure locally. Check the nearest valid control before adjusting expectations. Keep project-specific cases and installed-host trials with their owners. Change the shared runner when the defect affects its contract or more than one consumer needs the same behavior.
