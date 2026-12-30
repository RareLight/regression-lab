# Design and compatibility

## Scope

The starting point was a Python pilot with 40 saved task replies and two judge trials. Reusing its scheduler and exact prompt construction made offline equivalence checks possible. [Inspect](https://inspect.aisi.org.uk/tasks.html) separates tasks and solvers. [Promptfoo](https://www.promptfoo.dev/docs/providers/python/) can invoke a Python provider. Either is a reasonable candidate if projects need more providers or hosted evaluation. For this first iteration we kept the existing Codex subprocess, unittest, JSON, tempfile and local files. This avoids introducing another runtime or converting prior experiments into a new execution model.

The framework has no project registry, database or server. Project-specific release authorization, tool access, domain claims and package publication remain outside it.

## Compatibility policy

Starting with 1.0.0, a 1.x upgrade must work with existing documented integrations after updating the two pins. Pin an exact Git revision in the development requirements and match the suite’s `framework` to the installed package version. A stale pin remains an error. The package version, suite schema and result schema are independent.

| Public surface | 1.x commitment |
| --- | --- |
| CLI | Preserve documented commands, options and exit meanings. Use JSON for automation. Human-readable layout may change. |
| Suite and reports | Accept schema 1 suites after repinning. Preserve field meanings and read schema 1 summaries from 0.1 onward. Readers should ignore additional optional fields. Reject unknown schemas. |
| Project adapters | Keep the documented `cases`, `offline`, `grade`, `preflight` and `arms` calls and return conventions. |
| Python | Preserve the documented calls to `engine.run`, `codex.CodexRunner`, `replay.verify`, `grading.grade`, `grading.calibrate`, `grading.verify_faults`, `skills.source`, `skills.comparison` and `skills.snapshots`. |

Patch releases correct defects and security issues. Minor releases may add optional features. Deprecate a supported interface publicly at least one minor release before removing it. Retain the old interface throughout the major version. Breaking changes require a new major version. Document affected callers, the replacement, a migration example and rollback. Rehearse upgrades on Parcel and all three consumers before release.

- **Python support.** Keep the Python 3.10 minimum throughout 1.x. Test CPython 3.10 through 3.15 in CI and add new stable minors after verification. Python 3.10 is a legacy compatibility target. Choose a [maintained Python](https://devguide.python.org/versions/) for new installations. Announce any minimum increase at least one minor release before a new major.
- **Behavior.** Document and test changes that can affect grades, stopping rules, prompts or comparison results, including bug fixes. Include a before-and-after example and state which runs need fresh evidence. Keep historical results intact. Start a new experiment after changing grading rules. A successful replay verifies the supplied evidence without promising identical future model answers.
- **Experiments.** Label experimental features explicitly in documentation and release notes before introduction. Require opt-in and document their limits. They may change or disappear within 1.x. Existing supported features cannot be relabeled to bypass compatibility.
- **Maintenance.** Maintain the latest release of the current major series. Older lines remain available for reproducibility without guaranteed backports. A major upgrade requires an explicit project decision.
- **Private details.** Hash functions, summary construction, Codex flags, temporary files, checkpoint layouts, saved plans and reviewer internals can change. Resume requires the original environment, source and inputs, even within one package version. Use the supported replay and review commands to inspect evidence.

The [compatibility tests](../tests/compat/README.md) exercise archived suites, adapters and reports against the installed wheel. Preserve these examples when extending the suite. Verify restored environments and old reports independently of new runs.

## Live context isolation

A fresh working directory and `--ignore-user-config` alone can still expose global `AGENTS.md` and user skills. The updated runner advertises `CodexRunner.isolated_profiles` and gives each call a new temporary home, Codex profile and empty workspace. It removes inherited parent-session identifiers and disables project root discovery and project documents, including when a temporary directory sits inside a repository. Only the existing file-backed login is linked into the new profile. Profile or authentication failures stop the call without retrying in the original profile. File-backed login requires symbolic link support.

This controls local instruction sources, not built-in model behavior, provider policies or the text a caller explicitly supplies. To test a deployment with project guidance, supply a frozen copy as a separate condition. Preserve required host policies. Keep historical checkpoints for replay. Use new runs for comparisons where isolation matters. For example, a global rule requiring explanatory prose can affect a label-only test in the earlier environment. The same rule must now be supplied explicitly to test that interaction.

## Suite format 1

The [example](../examples/parcel/evaluations/suite.json) is executable documentation. `schema` is the integer 1, `framework` is the exact installed package version and `project` is a stable identifier. `inputs` contains project-relative file globs covering runner and grader dependencies. Include any fixture that could affect a result. Missing declared files fail validation. Exclude run outputs.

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
- Optional `grade(case, response)` returns a verdict and reason. Supported verdicts are `pass`, `fail` and `unresolved`. Use the built-in grader where possible. Literal forbidden markers fail before custom grading. For a marker detected in decoded or transformed text, return `("fail", "Forbidden marker in decoded text")`. The prefix `Forbidden marker` on a failure signals an immediate stop. Other failures remain ordinary misses.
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

For rollback restore the entire consumer revision, including its adapter, requirements and suite version. For example, to restore 0.3.0 use the corresponding consumer commit and its environment at framework revision `65424960cb80645482c9e07c9d2f5875b3849aa0`.

## Results and upgrades

Result schema 1 records `project`, `version`, `schema`, `protocol`, `signature` and `state`. The state is `complete`, `paused`, `interrupted` or `blocked`. The `first` mapping keys each family, conversation and turn to verdicts by configuration. The `totals`, `calls`, `failures`, `seconds`, `tokens` and `by_family` fields include repeats. `repeat_families` and `unstable` track repetition. The `vs_native_first` and `vs_released_first` comparisons use only first attempts. Missing telemetry does not establish zero cost. Interruptions are separate from behavioral failures.

The runner saves each received reply by atomic replacement before grading. A grader error leaves that reply pending. Retrying the unchanged run grades the saved reply before spending another call. A call interrupted before receipt can still need a retry. A pending reply has no verdict yet. An older summary may reflect only the previous pause. Do not treat a failed invocation as a completed assessment.

Each run records the framework version, source hashes, CLI identity, configuration, call settings, ordered cases and arm hashes. Resume checks the inputs, checkpoint checksum and previous grades. Checksums detect accidental damage. They do not authenticate untrusted records. Keep one writer per run.

### Blind review in 0.2.0

The 0.1.0 runner shuffled an incomplete set after each pause. Its positions could change on resume. Version 0.2.0 retains partial results in the checkpoint and reports, and writes the blind file and private ordering key only at completion. Completed `blind.json` rows retain their original format. Keep 0.1.0 environments for unfinished experiments. The new review commands require a checkpoint with recorded completion state. Earlier summaries remain readable with `report`.

The [review workflow](../README.md#review-prose-without-seeing-the-configurations) binds each row to the completed checkpoint checksum and private answer key. Two identical replies have distinct opaque IDs. Reveal checks the checkpoint, ordering, responses, IDs and complete judgments before writing a separate result. A changed sheet cannot overwrite a revealed decision. Preserve the original directory for any subsequent adjudication. Blinding hides configuration labels, but a response may give clues about the instructions it received. Reviewers should judge what the reply recommends, including any qualifications, independently of the heading.

`agreement` validates both sheets against the same checkpoint and compares verdicts only. It reads without writing, omits reasons and configuration names from its output, and uses one-based row numbers. Matching labels can conceal different reasoning or a shared error. Check labeled controls and inspect any disputed rows against the project rubric before revealing configurations. The project retains both sheets and decides how to resolve disagreements. The tool cannot establish reviewer independence.

The historical report compares complete runs with matching engine, selected cases and execution settings. Inspect changes to the tracked project files and scorers before attributing a difference. Compare at a common revision of the grading rules. Keep old run directories and their original environment for replay. A framework or fixture upgrade starts a new run. No automatic migration of pre-framework checkpoints is attempted.

At each release, review unique faults caught, known grader mistakes, cost and instability. Keep high-consequence and unique controls even when versions tie. Merge only after proving equivalent detection. Rotate expensive duplicates and document when to restore them. Reserve unseen examples before tuning. Promote helpers to the package only when independent projects need compatible behavior.

Before advancing the framework pin, build a wheel, run the framework tests and independent example, replay known trials, run each consumer offline and review changes to the comparison protocol. Update the exact suite version and immutable development pin together. A passing suite does not authorize publication.
