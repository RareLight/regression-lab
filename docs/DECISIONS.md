# Regression Lab decisions

Optional reference for [historical review](../EXPERIMENTS.md#review-prior-evidence). Keep shared methodology here. Link to the owning project's evidence for individual tests. Use the [entry template](EXPERIMENT_RECORD.md#decision-register-entry) for new topics.

## Comparing model behavior and reviewer judgments

**2026-12-28 · Retained** — Keep the current runner and use the [overlap check](../EXPERIMENTS.md#4-score-and-diagnose) when a model or grader change could alter a decision. Regrade a few existing replies alongside fresh replies and supply any evidence needed to judge their factual claims.

- **Current.** The [blind audit](archive/MODEL_COMPARISON.md#reviewer-agreement-and-audit) separated three disagreements over omitted source evidence from two over coverage advice and one over scoring a lost threshold. Preserve original scores when rechecking.
- **Conditional.** The [task results](archive/MODEL_COMPARISON.md#results-by-task) cover one low-effort configuration per family with supplied instructions. The same short edits passed in all four. Longer handoffs exposed different errors.
- **Reconsider when** models, reviewer criteria, source evidence or host behavior change materially. Recheck affected claims on matched inputs. Require fresh controls before crediting a proposed correction.

## Routine use of decision registers

**2026-12-28 · Deferred** — Keep the registers available for individual questions. Skip integrating the full procedure into consumer workflows. The [matched pilot](archive/HISTORY_PILOT.md#results) found fewer report requests, higher total input and no improvement in the scored decisions.

- **Conditional.** Both workflows passed eight initial and four reserved decisions after adjudication. Short document menus made the baseline effective. The [earlier heading lookup](../IMPLEMENTATION_CHECKLIST.md#21-finding-prior-decisions) measured topic matching alone.
- **Reconsider when** actual reviews repeatedly overlook relevant prior work. Compare a single relevant entry with ordinary search on fresh cases, including changed requirements. Measure maintenance effort and check for assumptions imported from old examples.

## Evidence behind a passing offline check

**2026-12-28 · Adopted** — Identify the assertion protecting each consequential claim in the experiment record. Keep domain checks with consumers. Relying on the offline smoke command alone missed three deliberately introduced faults.

- **Current.** The [comparison procedure](../EXPERIMENTS.md#2-design-a-comparison-that-can-catch-an-error) asks which assertion can distinguish the intended fault from a valid control.
- **Conditional.** The [three consumer pilots](archive/PILOTS.md#new-offline-comparisons) identify the tested revisions, faults and focused tests. All three focused checks passed before the edit, failed on the intended assertion and passed after restoration. This establishes discrimination for those faults only.
- **Reconsider when** a suite or assertion changes. Repeat the affected fault and its valid control before relying on the replacement. Revisit [shared automation](archive/PILOTS.md#automation-decisions) if several projects still miss the same kind of error.

### Which assertion catches the fault?

**2026-12-28 · Retained** — We repeated the [original procedure](archive/PILOTS.md#new-offline-comparisons) in disposable Git archives of the revisions linked below with Regression Lab 1.0.0. Each offline suite still passed with the fault present. Each named test passed before the fault, failed on the intended assertion and passed after restoration.

| Consumer and fault | Focused test in the verified revision |
| --- | --- |
| Treat an incomplete inventory as proof of a missing test | [Project Realignment](https://github.com/RareLight/project-realignment/blob/0dd03e795051a8ba9f0513262893693003017f3f/evaluations/test_lab.py) · `CoverageTests.test_unseen_tests_are_distinct_from_a_proven_gap` |
| Accept a boundary edit that drops “unless sealed” | [Prompt Workshop](https://github.com/RareLight/prompt-workshop/blob/ae0e485d60e722f50ba31fc198b831c0b3a65902/evaluations/test_pilot.py) · `PilotTests.test_boundary_arms_reject_reversed_edits_and_lost_exceptions` |
| Credit a different file with the same name and contents | [Marketplace](https://github.com/RareLight/plugin-marketplace/blob/15eb6a3064b1d043412e0dd07bd5f8396233d6b1/evaluations/test_lab.py) · `Integration.test_reads_require_the_installed_path_success_and_matching_contents` |

## Shared automation for experiment history

**2026-12-28 · Deferred** — Keep the [existing runner](../src/regression_lab/engine.py) and [experiment record](EXPERIMENT_RECORD.md). The [automation review](archive/PILOTS.md#automation-decisions) measured fault detection. It did not measure time saved by new infrastructure. The [register pilot](#routine-use-of-decision-registers) measured model calls separately.

| Proposal | Why defer it | Reopen when |
| --- | --- | --- |
| Registry for related runs and resume | The [coverage pilot](https://github.com/RareLight/project-realignment/blob/3651c9749c1c1e3944caf4ed9c6f6744bee677fd/evaluations/reports/coverage-pilot.md#reproduction-and-limits) kept the completed replies and resumed with just the 13 missing ones. Another store adds privacy and migration work. | A maintainer cannot recover an unchanged trial from the record and checkpoint. First reproduce with [resume and replay](../tests/test_replay.py). |
| Stricter comparison checks | The [CLI](../src/regression_lab/cli.py) checks completed runs and matching protocols. [Parcel](../examples/parcel/EXPERIMENT.md#restore-the-key-and-reassess-all-variants) exposed a changed answer key. Source differences can be deliberate. | A harmful mismatch repeatedly escapes review across projects and a check can still permit a deliberate edit. |
| Combined iteration scores | Selected repeats would give some tasks extra weight. The [clarification pilot](https://github.com/RareLight/prompt-workshop/blob/d1e091717dcce0c4996dec5c6b2117571e13e11f/evaluations/reports/clarification-pilot.md#decision-and-comparison) had a first-round tie and a repeat miss. Keep each phase visible. | Independent reviewers repeatedly miscount a phase despite separate rows. Test a helper against [first outcomes and repeats](../tests/test_engine.py). |
| Central case and routing tracker | Copying cases could expose reserved examples. The [routing pilot](https://github.com/RareLight/plugin-marketplace/blob/d15f02c28c8f1718ac761608baf6d5e91f1a9e1d/evaluations/routing.md#what-the-traces-establish) needed host-specific evidence. | Several projects lose the same type of regression despite recording the owning test. First check whether a link to the local assertion suffices. |

**Conditional.** These decisions apply to the current consumers. The [coordinator comparison](https://github.com/RareLight/project-realignment/blob/2132d0f65155d58ebd93097e1b6c655423fbe496/evaluations/reports/coordinator-depth.md#does-the-paragraph-change-the-answer) illustrates a separate limit. Supplying the guide to both configurations answered a question about advice but left file discovery unresolved. Check that the comparison can expose the claimed difference before automating it.

## Duplicated comparisons across repositories

**2026-12-28 · Retained** — Keep each consumer independently testable. Check planned overlap before a multi-project live comparison. The [maintenance review](archive/PILOTS.md#which-comparisons-overlap) found that the Workshop pilot could cover 18 first calls also planned by the two narrower comparisons under matched conditions.

- **Conditional.** The comparison used fixed synthetic replies. A changed instruction, earlier reply, environment or grading rule can invalidate reuse. Keep independent confirmations separate.
- **Reconsider when** the same unnecessary work recurs across projects. Record actual duplicate calls, time and cause before proposing shared automation. Keep answer checks local so they still run when a consumer is tested alone.

## Choosing a refinement method

**2026-12-29 · Retained** — Start with a conventional repair and an independent check. The [shared instruction edit](archive/REFINEMENT.md#a-shared-first-edit) left no opportunity to compare parent choices. The [catalog experiment](../experiments/catalog/README.md#first-result) found no advantage over the greedy index. Neither supports deploying an optimizer by default.

- **Adopted** — Match the reviewer calibration to facts needed for judgment. Both reviewers shared the same evidence omission in the [transfer comparison](archive/REFINEMENT.md#consumer-transfer).
- **Deferred** — The [post-pilot decisions](archive/REFINEMENT.md#decisions-after-the-pilots) retain 1.0.0, the current name and consumer pins. Reopen with complementary viable candidates, a costly recurring integration problem or an independently testable real workload.

**2026-12-29 · Adopted** — Use [one record](EXPERIMENT_RECORD.md#ordinary-development) per decision. The [prospective trial](archive/DECISION.md) found limited gains and the [history pilot](archive/HISTORY_PILOT.md) found no advantage to supplying the full register. Agents may [recommend an experiment](../EXPERIMENTS.md#propose-an-experiment) when focused checks stall. Only the user can authorize evolutionary search or extensive history review. A targeted lookup or an extra control can still settle a routine question.

- **Retained** — Keep the [offline CI matrix](../.github/workflows/test.yml). The 23 example tests cover faults such as a wrong key, a delayed failure and spending the confirmation budget early. Local median times over three runs of each suite on Python 3.12.16, including startup, were 0.055 s for catalog, 0.109 s for benchmarks and 3.498 s for the 37 package tests. Hosted overhead was unmeasured. Revisit if checks become costly or equivalent coverage is demonstrated.
