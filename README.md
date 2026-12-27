# Regression Lab

Run repeatable local regression experiments with a shared Python CLI. Projects own their fixtures, expected behavior and release decisions. Regression Lab manages scheduling, isolated histories, checkpoints, mechanical grading and comparison reports.

Version 0.1.0 is a development release. Python 3.10 or later is required. The installed wheel uses only the standard library. Model trials are optional.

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

A live adapter supplies configurations and the user requests. The Codex runner requires a ChatGPT login. It clears API-key overrides, uses an ephemeral read-only working directory and disables shell, plugins, apps, web, hooks, memories and subagents. Inspect [the pinned command](src/regression_lab/codex.py) and all supplied files first. Only send public guidance and synthetic requests. This measures behavior with supplied text. Check real installation, selection, file access and persistent threads separately.

```sh
regression compare --live --baseline /path/to/released/plugin --candidate plugin --name pair --limit 12
regression resume --live --name pair --limit 12
regression report --name pair
```

The limit applies to new calls per invocation. Resume after an interruption or allowance reset. A configuration split triggers at most one matched repeat of the entire family. Ties stop after the first pass. A detected forbidden marker blocks further calls. Never infer safety from the absence of a marker alone.

## Evidence and maintenance

Treat the entire run directory as private. The JSON summary and Markdown report show first results and totals. The private checkpoint contains actual replies, the blind review key, settings and fingerprints. The plan may contain absolute paths. The blind file removes arm labels and grading keys but contains verbatim replies. Review and sanitize any exported material. Use local, trusted suites only. Python adapters and commands execute with your permissions, including during validation of adapters.

Read [design and compatibility](DESIGN.md) for scoring, historical comparisons, safe upgrades and limitations. See the [implementation checklist](IMPLEMENTATION_CHECKLIST.md) for adoption and release criteria.

Licensed under the [GNU Affero General Public License version 3 only](LICENSE).
