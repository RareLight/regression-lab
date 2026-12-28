# Design and compatibility

## Scope

The starting point was a Python pilot with 40 saved task replies and two judge trials. Reusing its scheduler and exact prompt construction made offline equivalence checks possible. [Inspect](https://inspect.aisi.org.uk/tasks.html) separates tasks and solvers. [Promptfoo](https://www.promptfoo.dev/docs/providers/python/) can invoke a Python provider. Either is a reasonable candidate if projects need more providers or hosted evaluation. For this first iteration we kept the existing Codex subprocess, unittest, JSON, tempfile and local files. This avoids introducing another runtime or converting prior experiments into a new execution model.

The framework has no project registry, database or server. Project-specific release authorization, tool access, domain claims and package publication remain outside it.

## Compatibility policy for the 0.3 candidate

Python 3.10 is the minimum. The package version, suite schema and result schema are independent. Pin one exact framework revision and the corresponding package version in each consumer. During 0.x, support the current suite format on that exact package. Preserve read access to schema 1 summaries from 0.1 through 0.3. Reject unknown schema numbers. Resume only in the original environment with unchanged inputs and runner source, even within a package version. A grading change starts a new experiment.

Before a breaking change, document the affected callers, replacement, migration example and rollback path. Rehearse the change on the independent example and all consumers. The proposed 1.x policy is to retain documented commands and hooks throughout the major version, announce deprecations at least one minor version before removal, and reserve breaking changes for a new major version. The 1.x commitment begins only after the interface is approved.

| Surface | Support decision | Known callers and migration work |
| --- | --- | --- |
| CLI, declarative suite, adapter hooks and schema 1 summary | Documented interfaces for project adoption | Parcel and all three consumers. Keep the example runnable outside the checkout. |
| `grading.grade`, `calibrate`, `verify_faults` and `skills.source`, `comparison`, `snapshots` | Supported utilities within the pinned release | Prompt Workshop uses calibration and snapshots. Project Realignment uses fault detection. The marketplace compares plugin combinations. |
| `engine.run`, `codex.CodexRunner` and `replay.verify` | Supported Python interfaces within the pinned release | Prompt Workshop runs the pilot and custom paired trials. Marketplace tests inject an offline runner. |
| Hashing, summary construction, raw Codex functions and flags | Internal, revision-specific | Use the runner's execution metadata and the offline verifier. |
| Checkpoint, saved plan, reviewer implementation and temporary files | Private implementation details | Use the CLI to resume and validate. Edit only the verdict and reason in review sheets. Keep the original environment to read old private evidence. |

## Suite format 1

The [example](examples/parcel/evaluations/suite.json) is executable documentation. `schema` is the integer 1, `framework` is the exact installed package version and `project` is a stable identifier. `inputs` contains project-relative file globs covering runner and grader dependencies. Include any fixture that could affect a result. Missing declared files fail validation. Exclude run outputs.

A family maps to independent conversations, each containing an ordered list of turns. A turn supplies a nonempty `request`, optionally a list of literal `forbidden` strings, and one of the following scoring rules.

- `exact_answer` compares trimmed response text with a fixed string.
- `grader` set to `exact` or `number` uses `expected`. Number checks unsigned decimal text, preserving leading zeros. Other formats require review.
- `grader` set to `json` compares structure and values while ignoring object key order. Duplicate keys fail. Boolean values and numbers remain distinct.
- `grader` set to `review` requests a blind judgment under the project's rubric. Omit the answer key. The built-in grader keeps its forbidden marker check and otherwise records `unresolved`. A custom adapter grader owns its own handling of these turns.

A suite is an ordered list of family names. Always supply `offline`. Declare the other levels as needed. Release includes every smoke and targeted family. Keep transformed inputs in the same family as their controls. A rule change should alter a result where appropriate. Reordering irrelevant information should preserve it.

## Python adapters

Replace the command and cases in the suite with `"adapter": "lab.py"`. Put the following functions in `evaluations/lab.py`.

- `cases()` returns the same family mapping as a declarative suite. Load project data locally.
- `offline(request)` takes only the request and returns a dictionary with a nonempty string `response`. Use temporary workspaces and explicit timeouts for code checks. A command error interrupts the experiment. Represent a completed behavioral failure with an observable response.
- Optional `grade(case, response)` returns a verdict and reason. Supported verdicts are `pass`, `fail` and `unresolved`. Use the built-in grader where possible. Preserve the forbidden marker check when overriding it.
- Optional `preflight()` should raise ValueError for failed calibration before starting trials. Use `grading.calibrate` on labeled controls. Use `grading.verify_faults` with a valid input and faulty variants. An assertion represents detection. A crash propagates.
- Optional `arms(baseline, candidate)` receives two paths or None and returns a mapping of identifier to guidance text for live trials. Use `native` for no supplied guidance. Suffix a candidate with `-candidate` to compare it with its released counterpart. The optional skills helpers deduplicate identical Markdown. Changes outside that text require separate verification.

Offline commands receive request text on standard input. Commands run without a shell. Local programs, adapters and input globs are trusted code and data. Validation imports an adapter and obtains its cases but never calls the built-in model runner. Live requests use the current arm's previous turns only. The CLI sends no answer keys to the runner. Avoid embedding secrets in any fixture.

## Python execution and offline replay

Prefer the CLI for ordinary suites. Use Python when a project has a custom schedule, generates distinct follow-up requests for each arm or needs to verify saved trials. Direct Python callers use `engine.run(out, arms, families, runner, limit, cli, ...)`. Supply a directory path, named instruction strings, ordered conversations, a callable returning a JSON-serializable reply with a nonempty text `response`, a positive new-call budget and an execution identity. Include runner and grader dependencies in `inputs`. The result is the summary. A custom judge returns a supported verdict and a text reason. The engine stops on literal forbidden markers before calling a custom judge. The judge remains responsible for any additional checks on decoded or transformed data.

Replace separate imports of the login check, command and model function with one `CodexRunner()` inside the explicit live path. Construction checks the ChatGPT login and records the CLI version. Every call rechecks both, uses a fresh directory and returns a dictionary containing `response` and optional `usage`. API-key overrides are removed from subprocess environments. The caller's environment stays unchanged. A custom scheduler can call `runner(prompt)` directly and record the same metadata.

```python
from regression_lab import engine, replay
from regression_lab.codex import CodexRunner

def live(out, arms, families, inputs, judge, limit):
    runner = CodexRunner()
    return engine.run(out, arms, families, runner, limit, runner.cli,
                      command=runner.command, project="example", inputs=inputs, judge=judge)

def check(out, arms, families, judge):
    return replay.verify(out, arms, families, judge=judge)
```

`replay.verify` takes a completed run directory and the same arm texts, cases and scoring options. Pass `repeat=False` or `raw=True` if used originally. Supply a trusted offline judge. The verifier uses stored replies in a temporary directory, checks prompt hashes, turn order, verdicts, reasons and summary measurements, and returns the matched reply count. It raises `ValueError` on divergence. It never launches Codex, updates the original run or interprets a reproduced failure as a passing answer. It checks automatic grading only. Keep blind judgments separate.

Replay supports completed checkpoints with recorded state from 0.2 onward and a migration reader for the original unversioned pilot. Those pilot files lack checksums. Use only trusted local evidence. For older experiments without recorded completion state, use the original installation. Replay checks observable results across versions. Resume additionally requires an unchanged protocol and inputs.

For rollback restore the entire consumer revision, including its adapter, requirements and suite version. Keep a separate 0.2.0 environment at `e0bd9adce765da77cca2566a9392065cf2aabd46` for its unfinished trials.

## Results and upgrades

Result schema 1 records `project`, `version`, `schema`, `protocol`, `signature` and `state`. The state is `complete`, `paused`, `interrupted` or `blocked`. The `first` mapping keys each family, conversation and turn to verdicts by configuration. The `totals`, `calls`, `failures`, `seconds`, `tokens` and `by_family` fields include repeats. `repeat_families` and `unstable` track repetition. The `vs_native_first` and `vs_released_first` comparisons use only first attempts. Missing telemetry does not establish zero cost. Interruptions are separate from behavioral failures.

The runner saves each received reply by atomic replacement before grading. A grader error leaves that reply pending. Retrying the unchanged run grades the saved reply before spending another call. A call interrupted before receipt can still need a retry. A pending reply has no verdict yet. An older summary may reflect only the previous pause. Do not treat a failed invocation as a completed assessment.

Each run records the framework version, source hashes, CLI identity, configuration, call settings, ordered cases and arm hashes. Resume checks the inputs, checkpoint checksum and previous grades. Checksums detect accidental damage. They do not authenticate untrusted records. Keep one writer per run.

### Blind review in 0.2.0

The 0.1.0 runner shuffled an incomplete set after each pause. Its positions could change on resume. Version 0.2.0 retains partial results in the checkpoint and reports, and writes the blind file and private ordering key only at completion. Completed `blind.json` rows retain their original format. Keep 0.1.0 environments for unfinished experiments. The new review commands require a checkpoint with recorded completion state. Earlier summaries remain readable with `report`.

The [review workflow](README.md#review-prose-without-seeing-the-configurations) binds each row to the completed checkpoint checksum and private answer key. Two identical replies have distinct opaque IDs. Reveal checks the checkpoint, ordering, responses, IDs and complete judgments before writing a separate result. A changed sheet cannot overwrite a revealed decision. Preserve the original directory for any subsequent adjudication. Blinding hides configuration labels, but a response may give clues about the instructions it received. Reviewers should judge what the reply recommends, including any qualifications, independently of the heading.

`agreement` validates both sheets against the same checkpoint and compares verdicts only. It reads without writing, omits reasons and configuration names from its output, and uses one-based row numbers. Matching labels can conceal different reasoning or a shared error. Check labeled controls and inspect any disputed rows against the project rubric before revealing configurations. The project retains both sheets and decides how to resolve disagreements. The tool cannot establish reviewer independence.

The historical report compares complete runs with matching engine, selected cases and execution settings. Inspect changes to the tracked project files and scorers before attributing a difference. Compare at a common revision of the grading rules. Keep old run directories and their original environment for replay. A framework or fixture upgrade starts a new run. No automatic migration of pre-framework checkpoints is attempted.

At each release, review unique faults caught, known grader mistakes, cost and instability. Keep high-consequence and unique controls even when versions tie. Merge only after proving equivalent detection. Rotate expensive duplicates and document when to restore them. Reserve unseen examples before tuning. Promote helpers to the package only when independent projects need compatible behavior.

Before advancing the framework pin, build a wheel, run the framework tests and independent example, replay known trials, run each consumer offline and review changes to the comparison protocol. Update the exact suite version and immutable development pin together. A passing suite does not authorize publication.
