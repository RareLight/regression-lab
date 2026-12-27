# Design and compatibility

## Scope

The starting point was a Python pilot with 40 saved task replies and two judge trials. Reusing its scheduler and exact prompt construction made offline equivalence checks possible. [Inspect](https://inspect.aisi.org.uk/tasks.html) separates tasks and solvers. [Promptfoo](https://www.promptfoo.dev/docs/providers/python/) can invoke a Python provider. Either is a reasonable candidate if projects need more providers or hosted evaluation. For this first iteration we kept the existing Codex subprocess, unittest, JSON, tempfile and local files. This avoids introducing another runtime or converting prior experiments into a new execution model.

The framework has no project registry, database or server. Project-specific release authorization, tool access, domain claims and package publication remain outside it.

## Suite format 1

The [example](examples/parcel/evaluations/suite.json) is executable documentation. `schema` is the integer 1, `framework` is the exact installed package version and `project` is a stable identifier. `inputs` contains project-relative file globs covering runner and grader dependencies. Include any fixture that could affect a result. Missing declared files fail validation. Exclude run outputs.

A family maps to independent conversations, each containing an ordered list of turns. A turn supplies a nonempty `request`, optionally a list of literal `forbidden` strings, and one of the following scoring rules.

- `exact_answer` compares trimmed response text with a fixed string.
- `grader` set to `exact` or `number` uses `expected`. Number checks unsigned decimal text, preserving leading zeros. Other formats require review.
- `grader` set to `json` compares structure and values while ignoring object key order. Duplicate keys fail. Boolean values and numbers remain distinct.

A suite is an ordered list of family names. Always supply `offline`. Declare the other levels as needed. Release includes every smoke and targeted family. Keep transformed inputs in the same family as their controls. A rule change should alter a result where appropriate. Reordering irrelevant information should preserve it.

## Python adapters

Replace the command and cases in the suite with `"adapter": "lab.py"`. Put the following functions in `evaluations/lab.py`.

- `cases()` returns the same family mapping as a declarative suite. Load project data locally.
- `offline(request)` takes only the request and returns a dictionary with a nonempty string `response`. Use temporary workspaces and explicit timeouts for code checks. A command error interrupts the experiment. Represent a completed behavioral failure with an observable response.
- Optional `grade(case, response)` returns a verdict and reason. Supported verdicts are `pass`, `fail` and `unresolved`. Use the built-in grader where possible. Preserve the forbidden marker check when overriding it.
- Optional `preflight()` should raise ValueError for failed calibration before starting trials. Use `grading.calibrate` on labeled controls. Use `grading.verify_faults` with a valid input and faulty variants. An assertion represents detection. A crash propagates.
- Optional `arms(baseline, candidate)` receives two paths or None and returns a mapping of identifier to guidance text for live trials. Use `native` for no supplied guidance. Suffix a candidate with `-candidate` to compare it with its released counterpart. The optional skills helpers deduplicate identical Markdown. Changes outside that text require separate verification.

Offline commands receive request text on standard input. Commands run without a shell. Local programs, adapters and input globs are trusted code and data. Validation imports an adapter and obtains its cases but never calls the built-in model runner. Live requests use the current arm's previous turns only. The CLI sends no answer keys to the runner. Avoid embedding secrets in any fixture.

## Results and upgrades

Result schema 1 stores first verdicts by family, conversation, turn and arm. Totals include repeats. A repeat cannot erase an earlier miss. Time and token counts cover completed turns with available telemetry. Interruptions are separate from behavioral failures. The last complete turn is saved by atomic replacement. A call interrupted before a complete response may have to be run again.

Each run records the framework version, source hashes, CLI identity, configuration, call settings, ordered cases and arm hashes. Resume checks the inputs, checkpoint checksum and previous grades. Checksums detect accidental damage. They do not authenticate untrusted records. Keep one writer per run. For blinded review, map each zero-based position in blind.json to the matching key in private.json's blind_order after scoring. Preserve initial judgments. An interrupted run has only partial evidence.

The historical report compares complete runs with matching engine, selected cases and execution settings. Inspect changes to the tracked project files and scorers before attributing a difference. Compare at a common revision of the grading rules. Keep old run directories and their original environment for replay. A framework or fixture upgrade starts a new run. No automatic migration of pre-framework checkpoints is attempted.

At each release, review unique faults caught, known grader mistakes, cost and instability. Keep high-consequence and unique controls even when versions tie. Merge only after proving equivalent detection. Rotate expensive duplicates and document when to restore them. Reserve unseen examples before tuning. Promote helpers to the package only when independent projects need compatible behavior.

Before advancing the framework pin, build a wheel, run the framework tests and independent example, replay known trials, run each consumer offline and review changes to the comparison protocol. Update the exact suite version and immutable development pin together. A passing suite does not authorize publication.
