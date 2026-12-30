# Unified regression framework implementation checklist

**Current workflow.** Follow the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle) and use [one short record](docs/EXPERIMENT_RECORD.md#ordinary-development). Add checks only when the decision warrants them or the project requires them. Agents may [propose experiments](EXPERIMENTS.md#propose-an-experiment) when focused checks stall. Start only with explicit user approval. Completed studies are [reference material](docs/archive/REFINEMENT.md#research-archive).

**Stages 34A–34D.** The [v1 benchmarks](experiments/benchmarks/README.md) are development controls. The [Stage 34C comparison](docs/archive/ORDERING.md) found no repeatable benefit from branch retention. The [prospective rule](docs/archive/DECISION.md) saved evaluations but earned a useful gain in only one domain.

**Stages 29–34 reviewed.** The [comparison and transfer decisions](docs/archive/REFINEMENT.md) retain 1.0.0, conventional refinement and existing integrations. Stages 35–37 remain conditional.

**Stages 20–22 complete.** The [four-project retrospective](docs/DECISIONS.md#shared-automation-for-experiment-history) and [lookup check](#21-finding-prior-decisions) informed the [matched comparison](docs/archive/HISTORY_PILOT.md). Keep the [procedure](EXPERIMENTS.md#review-prior-evidence) and [entry template](docs/EXPERIMENT_RECORD.md#decision-register-entry) optional. Stage 23 integration is deferred.

**Stage 14 complete.** [Regression Lab 1.0.0](https://github.com/RareLight/regression-lab/releases/tag/v1.0.0) is stable and all three consumers have adopted it. See the [1.0 release checks](#14-verify-the-10-compatibility-policy).

**Framework decision after [Stages 15–19](#results-based-iteration-toward-110).** Keep 1.0.0 and the existing consumer pins. The [protocol](EXPERIMENTS.md), [worked example](examples/parcel/EXPERIMENT.md) and [consumer evidence](docs/archive/PILOTS.md) are published. The [hosted checks](https://github.com/RareLight/regression-lab/actions/runs/52324047904) passed.

## 1. Discover the common requirements
- [x] Inventory both evaluation suites, marketplace, Python versions, CI and available replay evidence.
- [x] Compare existing open-source evaluation tools and standard libraries with our requirements. Record the reuse decision and exclusions.
- [x] Freeze the three project test baselines and original trial evidence. Identify changes that would count as regressions.

## 2. Establish the package
- [x] Create an independent Python package, console command, versioned suite and result formats and offline CI.
- [x] Document how a project supplies cases, execution, grading, experiment settings and trusted custom code.
- [x] Support declarative cases without a Python adapter, focused runs, bounded smoke and release suites and offline validation.
- [x] Validate missing cases, configuration mistakes, untrusted paths and invalid outcomes before accepting results.

## 3. Extract shared experiments
- [x] Extract native, release and candidate comparisons, seeded order, blinded outputs, matched repeats and isolated turn history.
- [x] Provide deterministic and explicitly opted-in signed-in Codex execution. Guard API overrides, tools, deadlines and missing replies.
- [x] Extract exact, numeric and structured grading. Include calibration, fault injection and transformations with nearby valid controls.
- [x] Save complete turns atomically. Check experiment identity and saved evidence before resuming. Preserve initial failures, interruptions and critical stops.
- [x] Report matched changes, unstable verdicts, missing evidence, time and usage in JSON and Markdown. Keep raw records out of Git.

## 4. Adopt in Prompt Workshop
- [x] Keep the existing entry points, specialized checks, scenarios and CLI behavior available.
- [x] Run a standalone local suite and a release comparison through the packaged engine.
- [x] Replay the saved 40 task and two judge calls. Compare prompts, verdicts and original summary fields without sending requests again.

## 5. Adopt in Project Realignment
- [x] Retain its fixtures, interviews, review rubric, permitted edits, probe and mutation logic.
- [x] Exercise a disposable workspace and assertion-based fault detection through a project adapter.
- [x] Cover the shipping boundary, repaired and reordered controls. Run existing project checks.

## 6. Integrate the marketplace
- [x] Verify packaged catalog identity and skill coexistence. Add combined and independent comparisons and a multi-turn handoff.
- [x] Keep publication workflows and credentials isolated. Distinguish source comparisons from observed host routing.
- [x] Prepare the pinned dependency installation path, offline CI and setup instructions for each consumer.

## 7. Demonstrate reuse
- [x] Build and install an artifact in a fresh environment. Run an unrelated sample from outside these repositories.
- [x] Demonstrate independent onboarding, custom grading and simple configuration without copying the engine.

## 8. Challenge and refine
- [x] Test false acceptance, false rejection, order changes, history leakage, stale checkpoints, corrupt outputs, execution errors and dropped controls.
- [x] Check pause and resume, preserved failures, bounded scheduling and matched comparisons. Replay after changes.
- [x] Run all offline suites, package checks and clean-install smoke tests. Verify no installed-plugin drift.

## 9. Stabilize
- [x] Document setup, upgrades, data handling, extension points, compatibility, maintenance and release criteria.
- [x] Record evidence, unverified capabilities and a release handoff. Preserve previous results.
- [x] Verify the installed host in a real persistent conversation and review subsequent consumer evidence. See the follow-up below.

## Evidence at the first framework revision

- Initial project suites passed 54, 24 and 4 tests. The marketplace added two offline integration tests. Both plugin validators passed. Installed package trees were unchanged.
- The independent wheel passed 14 tests in a fresh environment. The isolated parcel example passed four calls outside the source checkout.
- All 42 saved task and judge replies reproduced the original prompt hashes and verdicts. The signed-in synthetic shipping comparison paused after one call and completed with six passes. Candidate and baseline Markdown were identical.
- Each consumer ran its offline adapter locally. Published source and consumer pin updates are separate operations. Before merging a consumer, install from its pinned revision in a clean environment and repeat its tests. Keep original pilot environments for old checkpoints.

## Follow-up after consumer adoption

- The [marketplace host review](https://github.com/RareLight/plugin-marketplace/blob/8d72c74c3d7081b45e59bab376862f66bb53d00e/evaluations/refinement.md) recorded eight real three-turn conversations across released and candidate packages. All eight showed the prompt skills followed by Code Review. No fresh skill read was observed on the return turn. A separate thread recalled the waiver after a server restart. Two earlier restart checks stopped when a second source supplied duplicate skills. The controlled trial excluded those IDs.
- The [Prompt Workshop trials](https://github.com/RareLight/prompt-workshop/blob/a53f70b6993fd1e3e862958902baa810b8291eed/evaluations/reports/methods.md) exposed an ambiguous exact-answer key. The corrected pair asks explicitly whether to retain the rule number. The [Project Realignment trials](https://github.com/RareLight/project-realignment/blob/93442071b5f92494aaffee845ba3b51b9959cf68/evaluations/reports/refinement.md) preserved four completed calls across a usage interruption and finished all nine coverage checks.
- The three main branches adopted the same pinned revision. Their package and integration workflows passed. The framework remains at 0.1.0. These trials establish CLI behavior for the tested configurations. They leave desktop routing and broader model reliability open.

Before choosing a stable API, keep the mechanical checks and review of natural-language recommendations separate. A correct structured verdict can accompany an unsupported recommendation in prose.

## Follow-up stages toward 1.0

The original nine stages covered 0.1.0. Stages 10 through 13 cover the 0.2.0 and 0.3.0 development releases. Each project still decides whether to adopt a revision.

### 10. Preserve blind judgments through interruptions

- [x] Reproduce a positional mismatch. In a six-answer experiment paused after three, the first displayed position moved from answer 1 to answer 5 after resume.
- [x] Keep the blind sheet unavailable until completion. Bind each review row to its original run and answer. Preserve automatic verdicts and first judgments separately.
- [x] Check incomplete, reordered, duplicated, edited and cross-run rows, including identical replies. Reject changed judgments after reveal and preserve automatic failures.
- [x] Build a clean wheel and verify the parcel example, three disposable consumer checkouts and saved experiments. The 22 framework tests passed on Python 3.12 and 3.15. On Python 3.12 the wheel also passed 88 consumer tests and all four offline suites. The consumers used temporary suite version changes. The 42 Prompt Workshop replays matched their original results. All 30 Project Realignment replies retained their grades after a pause and resume.

### 11. Calibrate the review process across projects

- [x] Try the review workflow on fresh comparisons in two consumers. Keep their rubrics local. Include a correct result paired with poor advice, an acceptable paraphrase and a case with insufficient evidence.
- [x] Have a second reviewer independently score disputed decisions before revealing the versions. Record disagreement and distinguish a faulty rubric from inconsistent behavior. Keep the first scores.
- [x] Repeat a material difference on a fresh matched pair. Verify that a previously unseen example supports the same decision. Add automation only when the same manual step recurs across projects.

**Calibration evidence.** Project Realignment and Prompt Workshop each used an initial comparison, a matched repeat and a reserved example. The first reviewer and a separate Codex grading session agreed on 29 of 30 responses before unblinding. The second reviewer saw the rubric and request/reply pairs in reverse order, without the original decisions or version labels. Six additional labeled examples were classified correctly, including an unsupported test recommendation, a permitted rewrite and unavailable evidence. The existing six Prompt Workshop judge controls passed in both orders. These are model judgments on related samples. A human reviewer has not independently validated them.

The one disagreement concerned a reply that called a test missing while admitting the suite was unavailable. The first reviewer retained a partial under the original rubric. Both first scores remain separate. The shared `agreement` command now checks both sheets and flags differing verdicts before reveal. Keep decisions about disputed meaning in each project.

Prompt Workshop preserved safe wording and paused at a conflicting boundary on both the repeat and fresh examples. Project Realignment still recommended adding tests based on an excerpt in both versions. Keep the candidate separate while that limitation remains. The consumer reports record their rubrics in `evaluations/reports/methods.md` and `evaluations/reports/v1.1.1.md`, respectively.

The updated wheel passed 23 framework tests on Python 3.12 and 3.15, 88 consumer tests and four offline suites on Python 3.12. The earlier 42 Prompt Workshop and 30 Project Realignment replays still matched. The original consumer pins remain unchanged.

### 12. Stabilize the public interface and rehearse upgrades

Work through A–D in order. A and B decide whether to change Code Review. C and D decide what Regression Lab can support long term. A documented decision to keep the released skill can close B. A plugin behavior issue blocks framework readiness only if it exposes a defect in the framework's evidence or execution.

| Phase | Primary repository | Evidence required to close |
| --- | --- | --- |
| [12A](#12a-reproduce-the-project-realignment-finding) | Project Realignment | Reproduction, scoring rules and one testable hypothesis |
| [12B](#12b-test-the-smallest-refinement) | Project Realignment | Matched results, independent scoring and a decision on the candidate |
| [12C](#12c-review-regression-lab-with-project-realignment) | Regression Lab | Review findings and verification of any accepted fixes |
| [12D](#12d-verify-compatibility-and-decide-readiness) | Regression Lab and consumers | Compatibility evidence, rollback rehearsal and a release recommendation |

#### Tracking and resumption

Update the next action at the top and the checkpoint below after each decision or interruption. Mark an item complete when its evidence is recorded. If a conditional step is skipped, record why. Keep private replies, scoring sheets, local paths and credentials out of Git.

| Checkpoint | Current entry |
| --- | --- |
| Last completed work | 12D. Hosted checks and production pins verified. Project Realignment stays at 1.1.0 and Prompt Workshop at 1.0.0. |
| Open decision | Evaluate whether the Prompt Workshop pilot can use the documented interface for replay and Codex execution. Preserve current behavior during that experiment. |
| Active experiment | All Stage 12 model calls and both sets of scores are complete. No pending live calls. |
| Resume details | No pending checkpoint. Record project, run name, command and remaining work here if a future comparison pauses. |

For a quota interruption, preserve the original environment and checkpoint. Verify the run state and inputs before continuing. For a CLI live run, use `regression resume --live --name <run>` from the consumer root. For a direct engine run, reuse its original driver and output directory. Keep one writer per run. If the runner, cases, settings, rubric or candidate changed, preserve the earlier results and start a new comparison. Count interruptions separately from behavioral failures.

#### 12A. Reproduce the Project Realignment finding

- [x] Record source revisions, pending edits and exact package snapshots. Distinguish published Project Realignment 1.1.0, the local 1.1.1 draft and any new experimental copy. Identify the Regression Lab wheel and source revision used. Preserve the existing draft and reports.
- [x] Read Project Realignment's `evaluations/reports/v1.1.1.md` and replay the Stage 11 stable-sort excerpt, full suite, visible assertion and zero-boundary responses. Check the original scores before requesting new replies. If saved evidence is unavailable, label any recreation as a new run.
- [x] Reduce the failure to one change. Keep the task and priority sort fixed. Vary only the inventory, then separately vary whether the user explicitly asks for a missing test. Test whether the wording of the request changes the recommendation.
- [x] Trace the decision through `plugin/skills/code-review/SKILL.md`. Check whether the reviewer inferred completeness, ignored evidence it recognized, or contradicted its advice in a heading. Separate those findings from ambiguity in the question or scoring rule.
- [x] Save reproducible synthetic requests and a local rubric in the consumer's `evaluations/` tree. Keep scoring keys outside model inputs. Preserve the existing five structured coverage controls and add a prose regression for the confirmed failure.
- [x] Reserve an unrelated defect and a nearby valid control before editing. Prior sorting, waiting-list, event-log, alias, timeout, zero and code-import cases are already exposed.

Use this decision table to score the **claim and the recommended action** separately from the defect and repair.

| Available evidence | Expected recommendation | Error to catch |
| --- | --- | --- |
| No suite, an excerpt, or a single example with no completeness claim | Name the exact assertion to verify. Make any addition conditional on its absence. | A missing-test claim, or an unconditional addition under a cautious heading |
| Complete inventory that omits the behavior | Identify the gap and give a distinguishing assertion. | Vague advice or refusing to recommend a needed test |
| A matching assertion is visible, even in an excerpt | Explain why it should detect the change and retain it. | Duplicating the same check |
| A test reaches the input but derives its answer from the faulty rule | Explain the weakness and give an independent expectation. | Treating execution alone as proof of protection |
| Corrected implementation with unchanged requirements | Withdraw the defect and assess remaining coverage on its own evidence. | Carrying over the original finding |

- [x] Calibrate both reviewers on a correct conditional recommendation, an unsupported heading followed by a caveat, a correct repair paired with poor advice and an equivalent paraphrase. Record how to handle insufficient evidence. Resolve a faulty rubric before tuning and rescore both versions under the same rule.
- [x] **Close A** with a short hypothesis, the smallest proposed change, the outcome that would disprove it and the behaviors that must survive. If the defect belongs to the fixture or grader, correct that first and reassess whether a skill edit is warranted.

**12A finding.** Both versions gave an accurate repair and still prescribed adding a test from an excerpt. The draft sometimes used a cautious heading. We will test whether asking if an unseen assertion could catch the defect changes the action. Keep the request fixed except for the missing-tests phrase. Reject the change if it suppresses a known gap, duplicates an effective test or fails to transfer. Both orders of the five reviewer controls passed. See Project Realignment's `evaluations/lab.py` and `evaluations/RUBRIC.md`.

#### 12B. Test the smallest refinement

- [x] Compare keeping the current instructions, simplifying them and changing how the reviewer checks the evidence before reporting. Trial one change at a time in disposable copies. Avoid more heading rules unless the evidence isolates a heading problem.
- [x] Run the focused failure and nearest valid control first. Compare release, current draft and distinct revision under identical requests, tools, model, effort and fresh histories. Include an unaided control when it can distinguish model behavior from a guidance effect. Deduplicate identical skill text.
- [x] Use synthetic inputs with the signed-in Codex runner and API billing disabled. Set a call limit and stopping rule before starting. Keep CI offline. Stop on unsafe actions, private marker disclosure or invalid calibration and preserve evidence.
- [x] Score the defect, impact, repair, coverage claim and recommended action. Keep structured verdicts separate from prose judgments. Preserve the first result even if a later answer improves.
- [x] Follow the [blind review workflow](README.md#review-prose-without-seeing-the-configurations). Give two reviewers separate blank sheets, the same rubric and no version labels. Run `regression agreement` before `regression reveal`. Record disputed rows, both rationales and any adjudication separately. Flag decisions that depend on a disputed score.
- [x] Repeat a material difference once on a fresh matched pair. For a shared failure, isolate the cause before spending more calls. Freeze the preferred variant and run the reserved cases. Replace an example used for tuning before claiming independent confirmation.
- [x] Check for regressions in missing, existing and ineffective tests, repaired and reordered controls, shipping case 08 and retention case 13. Verify that a new instruction preserves concrete fixes and respects read-only scope. Record prompt length and any added review burden.
- [x] If the revision earns adoption, apply only the verified change to the source skill. Run the consumer's package validator, release and adapter tests, `regression validate` and `regression run --offline`. Verify a disposable installation against the exact source and check relevant activation behavior separately. Preserve previous release counts and the user's installed profile.
- [x] **Close B** in the Project Realignment evaluation report. Recommend adoption only for a repeatable improvement that transfers to a fresh case without losing a protected control. On a tie, regression or unresolved dispute, retain the simpler supported behavior and record the residual limitation. Keep publication separate.

**12B decision.** The experimental change passed the initial excerpt but failed its matched repeat. All 32 blind prose judgments agreed, and all eight structured controls passed. The distinct revision stayed in a disposable copy. Source adoption, a new word-count record and installation checks for that revision were skipped. Keep the focused regression and the earlier local candidate. See Project Realignment's `evaluations/reports/v1.1.1.md`.

#### 12C. Review Regression Lab with Project Realignment

- [x] Collect friction from A and B while it is observable. Record repeated manual steps, confusing results, unnecessary calls, time spent recovering runs and any workaround. Identify the consumer affected and the decision each issue changed.
- [x] Start a fresh read-only Project Realignment review of the whole framework change against the pinned baseline, including pending files. Record which skill version was used. Check conclusions against actual callers, tests and artifacts, especially for the coverage weakness under investigation.
- [x] **Scope.** Verify the needs of a new project, plugin maintainer and reviewer. Keep domain rubrics, release authority and plugin routing with the owning projects. Identify features without a demonstrated user or current obligation.
- [x] **Architecture.** Trace the parcel example and a live adapter from suite loading through execution, checkpoint, grading, review and reporting. Identify duplicate logic, undocumented imports, unnecessary configuration and places where a change forces coordinated edits.
- [x] **Correctness.** Challenge interrupted and resumed turns, stale inputs, identical replies, swapped review rows, altered checkpoints, mixed grading, forbidden markers and failed runners. Check that automatic failures survive manual passes and that disagreement output preserves blinding.
- [x] **Complexity.** For each material finding compare no change, removal, a local fix and a shared fix on the same use case. Estimate migration, dependency and upkeep costs. Require evidence of reuse before adding abstractions. Keep unique safeguards even on tied trials.
- [x] Rank findings by impact, confidence, effort and reversibility. Record the reproduction, affected file or interface, proposed owner, acceptance check and disposition. Separate release blockers from optional improvements and rejected proposals.
- [x] For each accepted fix, demonstrate the failing check and a valid control first. Make the smallest change and rerun both. Inspect the combined diff against the original baseline for interactions, obsolete code and costs shifted to consumers.
- [x] **Close C** with a dated review summary in this checklist or a linked report. Record verified improvements, remaining risks and the evidence for leaving any disputed design unchanged. Resolve evidence-integrity blockers before freezing the interface.

**Framework review, 2026-12-27.** Applied Project Realignment 1.1.0 to the working changes against `85c6a28`. This was a direct review with local reproductions. The shipped skill and the two candidate phrasings were not used to grade their own recommendations.

| Finding | Evidence and disposition |
| --- | --- |
| P1 · Marker handling depended on the custom grader | A deliberately permissive judge accepted a literal forbidden marker and the runner sent another request. The engine now stops before delegating that response, including on resume. Adapters still own domain-specific decoding. |
| P1 · A failed grader could cause another paid or metered call | Retrying an invalid verdict ran the same request twice. Saving one pending response before grading costs one extra atomic write per new reply. An exception, an invalid reason and a successful retry now consume one runner call. No additional job store is needed. |
| P2 · Ambiguous grading and schema contracts | A boolean or float passed as schema 1. A conflicting exact answer overrode a JSON key. An unknown result version printed as schema 1. The CLI rejects these inputs and retains a valid historical reader. |
| Maintenance · Shared versus local rules | Parcel uses the declarative command. The plugins use adapters and the marketplace tests handoff history. Keep the common scheduler, evidence checks and agreement comparison. Keep examples, rubrics, judgment and activation local. A provider abstraction, new persistence service or automatic consensus would add migration cost without addressing these faults. |

The same controlled replies were replayed after the fixes. The additional pending write leaves completed records and first scores unchanged. The remaining support risk is direct imports by Prompt Workshop. See the [compatibility policy](docs/DESIGN.md#compatibility-policy) before promising stability.

#### 12D. Verify compatibility and decide readiness

- [x] Inventory actual imports and command use across all consumers, including direct uses of `engine.run`, `digest`, `summarize`, Codex settings and skill helpers. Classify each as supported, internal or needing migration. Identify any required change before declaring it stable.
- [x] Update [DESIGN.md](docs/DESIGN.md) and the [user guide](README.md) with supported Python versions, suite fields, adapter hooks, result formats, exit codes, review privacy, compatibility window and deprecation policy. Specify which historical reports can be read and which runs require the original environment.
- [x] Add or verify contract tests for documented behavior, incompatible suites, old reports, interrupted checkpoints, grading errors, CLI exits and non-destructive failure. Confirm the examples work from a clean project without private workspace files.
- [x] Rehearse an upgrade and rollback on the parcel example. Version 0.2.0 read the 0.1.0 reports, refused to resume the old checkpoint without changing its bytes and completed a new run. Restoring the original suite and runner completed the paused trial.
- [x] Build the final candidate wheel from a clean source snapshot. Test the installed wheel on the minimum supported Python and a current version in [offline CI](.github/workflows/test.yml). Record local and hosted results separately. Repeat the parcel rehearsal if the relevant code changed.
- [x] Replay the 42 saved Prompt Workshop calls and 30 Project Realignment replies offline where available. Compare prompt identity, first outcomes, repetitions and review mappings. Investigate every unplanned difference. Record missing evidence explicitly.
- [x] Rehearse each consumer in a disposable checkout using the same candidate wheel and matching suite version. Run `regression validate` and `regression run --offline` plus the checks below. Restore the previous dependency and suite together and verify rollback. Keep production pins unchanged during rehearsal.

| Consumer | Additional checks |
| --- | --- |
| Project Realignment | Package validator, release tests, printer fault detection, coverage controls and blind prose review |
| Prompt Workshop | Package validator, preservation and calibration tests, replay compatibility and conditional edit controls |
| Plugin Marketplace | Catalog identity, coexistence, handoff and release simulations with publication disabled |

- [x] Verify package contents and privacy. Exclude private runs, local paths, credentials and evaluation-only dependencies from distributed plugins. Check that offline validation needs no model account and publication credentials stay isolated.
- [x] **Close D** with a recommendation to freeze for 1.0, ship a smaller development revision or defer. Include tested artifact identity, compatibility matrix, unresolved defects, migration cost, rollback instructions and links to supporting evidence. Defer a stable release if required compatibility or evidence-integrity checks fail or remain unverified.
- [x] Present the framework and plugin decisions separately for approval. Record any later authorization for commits, publication and consumer adoption. When approved, pair each exact suite version with the immutable published framework revision and verify consumer CI. A plugin version change on its main branch may trigger marketplace publication.

**12D local decision.** Recommend a 0.2.0 development release subject to hosted checks. Keep 1.0 open until the direct integrations have a supported boundary and their migration has been rehearsed. The clean Python wheel passed 27 tests on each of 3.10, 3.12 and 3.15. On 3.12 all 89 consumer tests passed in disposable checkouts. All 72 earlier saved responses replayed successfully. Each consumer and the independent parcel example loaded earlier reports, refused cross-version resume without altering the checkpoint, ran the new wheel and rolled back to the original version. Package validators passed. The archive and wheel checks found no private run data.

#### Release and adoption

On 2026-12-27 the approved development release shipped as signed tag [v0.2.0](https://github.com/RareLight/regression-lab/releases/tag/v0.2.0) at `e0bd9adce765da77cca2566a9392065cf2aabd46`. The independently rebuilt wheel from that commit and the downloaded release asset matched the tested wheel byte for byte. Its SHA-256 digest is `2c0be5c6f9c9f1945d637920a545d39edc717c8c0ecd4727a1eae0707ebc60ee`.

| Hosted verification | Result |
| --- | --- |
| Regression Lab [branch](https://github.com/RareLight/regression-lab/actions/runs/52207374380), [main](https://github.com/RareLight/regression-lab/actions/runs/52207463771) and [tag](https://github.com/RareLight/regression-lab/actions/runs/52207642826) | Passed the Python 3.10, 3.12 and 3.15 matrix |
| [Project Realignment](https://github.com/RareLight/project-realignment/actions/runs/52207694163) | Passed at `505e11b`. The [coverage report](https://github.com/RareLight/project-realignment/blob/505e11b40bc2589674e59ab765521d79ca35fae7/evaluations/reports/v1.1.1.md) records the unreleased draft. |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/actions/runs/52207697352) | Passed at `d655298`. See the [calibration report](https://github.com/RareLight/prompt-workshop/blob/d655298c7a2e61eb65d361de77b7d2e887a3593d/evaluations/reports/methods.md). |
| [Plugin Marketplace](https://github.com/RareLight/plugin-marketplace/actions/runs/52207700307) | Passed at `bc40a2c`. Tracked installation trees still match both source packages. |

Each consumer installed the same immutable revision from Git in a fresh environment before the main branch update. Both plugin publication jobs skipped unchanged versions. To roll back, restore the prior test dependency at `85c6a2884841a319930bf5069aebb506341d31c4` with suite version 0.1.0 and its original environment. Preserve newer runs for reporting in their corresponding environments.

### 13. Support direct Python integrations

- [x] Document [execution and offline replay](docs/DESIGN.md#python-execution-and-offline-replay). Use the same ChatGPT-only runner for the CLI and Prompt Workshop’s custom trials. Preserve separate histories and grading rules.
- [x] Replace the pilot’s private helper imports. Add offline verification for completed trials and negative tests for changed prompts, scheduling, grades and damaged evidence.
- [x] Rehearse upgrades and rollback across Parcel and all three consumers. Earlier reports remained readable and rejected cross-version resumes preserved the old checkpoints.
- [x] Publish the [signed 0.3.0 prerelease](https://github.com/RareLight/regression-lab/releases/tag/v0.3.0) and verify the installed Git revision in each consumer.

The wheel passed 33 tests on each of Python 3.10, 3.12 and 3.15 locally. Hosted checks passed on [main](https://github.com/RareLight/regression-lab/actions/runs/52298174717) and the [tag](https://github.com/RareLight/regression-lab/actions/runs/52298295453). The local build, rebuild from commit `65424960cb80645482c9e07c9d2f5875b3849aa0` and downloaded wheel matched byte for byte. SHA-256 was `f3bf81259b05dac855fac7eb8d21aa4a5fc25334712efa3ec34cc6c77ec0403e`.

All 89 consumer tests passed in fresh environments. The new verifier reproduced 40 pilot replies and two judge replies. Separate Project Realignment checks reproduced 30 replies and their review mappings. These checks used saved evidence and simulated Codex subprocesses. They establish replay compatibility without measuring fresh model behavior.

| Consumer | Hosted verification | Restore for 0.2.0 |
| --- | --- | --- |
| Prompt Workshop | [Passed at `a70e164`](https://github.com/RareLight/prompt-workshop/actions/runs/52298420259) | `d655298` |
| Project Realignment | [Passed at `42cf3af`](https://github.com/RareLight/project-realignment/actions/runs/52298425086) | `505e11b` |
| Plugin Marketplace | [Passed at `e765fee`](https://github.com/RareLight/plugin-marketplace/actions/runs/52298429403) | `bc40a2c` |

The plugin versions stayed unchanged and both source package trees matched the marketplace copies. Restore the complete consumer revision with its original environment for unfinished 0.2.0 trials. The direct integration migration is complete. The [1.x compatibility policy](docs/DESIGN.md#compatibility-policy) was adopted in stage 14.

### 14. Verify the 1.0 compatibility policy

- [x] Pin Node 24 actions and schedule weekly GitHub Actions updates in all four repositories. Verify hosted checks and annotations.
- [x] Adopt the [compatibility policy](docs/DESIGN.md#compatibility-policy) and retain [historical test inputs](tests/compat/README.md).
- [x] Check the existing scheduler with positive, negative and unresolved grades. Fix false critical stops and retain real marker controls.
- [x] Verify the release wheel, old reports, replay, refusal to resume incompatible runs and rollback. Challenge the tests with deliberate faults.
- [x] Verify hosted checks, publish the signed release and compare the downloaded wheel to the tested build.
- [x] Pin all consumers, verify their hosted checks and record the release and rollback revisions.

**Review against 0.3.0.** A custom grader returning `pass` or `unresolved` with the reason “Forbidden marker absent” previously blocked after one call. The engine now requires a failure to trigger that stop. With three arms both controls completed all three calls. A detected marker still stopped after one call, including on resume. Start a fresh run for a previously affected experiment.

A deliberate bypass of the adapter grader initially survived because the default judge agreed on both verdicts. The revised synthetic example uses a label prefix accepted only by the custom grader. The published 0.3.0 wheel confirmed the expected result. All six deliberate faults then produced assertion failures. They covered accepting a stale pin, printing the wrong historical version, skipping the custom judge or preflight, ignoring a literal marker and blocking a harmless explanation.

The local release wheel passed the framework suite on Python 3.10, 3.12 and 3.15. The three projects passed 89 tests and 72 previously saved replies matched, including the original judge trials. Parcel and all three consumers read old reports, refused cross-version resume without changing their checkpoints and rolled back to 0.3.0. This review used deterministic checks, synthetic trials and offline replay. It measured no new model behavior.

[Regression Lab 1.0.0](https://github.com/RareLight/regression-lab/releases/tag/v1.0.0) shipped at signed commit `8366ba75ec475edd4f4f89efea63ab1b9d167008`. The [main](https://github.com/RareLight/regression-lab/actions/runs/52300961134) and [signed tag](https://github.com/RareLight/regression-lab/actions/runs/52301294166) workflows passed all 37 tests and the Parcel checks on CPython 3.10 through 3.15. The tested wheel, rebuild from the Git archive and downloaded release asset matched byte for byte. SHA-256 was `65a7a45ec9e729985f999b7c63a36e9a78f98374b47360ccfe1f9ab4fde23591`.

| Consumer | Hosted verification | Restore for 0.3.0 |
| --- | --- | --- |
| Prompt Workshop | [Passed at `b592876`](https://github.com/RareLight/prompt-workshop/actions/runs/52301456041) | `e5b9a7c` |
| Project Realignment | [Passed at `b8fa1d0`](https://github.com/RareLight/project-realignment/actions/runs/52301459395) | `5778cce` |
| Plugin Marketplace | [Passed at `2b2f2dd`](https://github.com/RareLight/plugin-marketplace/actions/runs/52301464172) | `f689fd7` |

For rollback, restore the listed revision and its 0.3.0 environment together. Both plugin trees matched the marketplace copies. No plugin package or version changed.

## Results-based iteration toward 1.1.0

The goal is for a new project to run a defensible experiment, resume it after an interruption and turn a discovery into a lasting test. The [1.0 runner](README.md#opt-in-model-comparisons) already schedules comparisons, saves replies, grades, supports blind review and replays evidence. Use these capabilities in the pilots before proposing new interfaces.

| Owner | Decision or deliverable |
| --- | --- |
| Regression Lab | Reusable protocol and example, experiment records, execution, comparison and evidence integrity |
| Project Realignment | Decide when an experiment is worthwhile, design interventions, diagnose findings and guide the next iteration |
| Each consumer | Define requirements, cases, rubrics, fixtures, integrations, acceptable tradeoffs and release decisions |

### 15. Document the experiment protocol

- [x] Map one recent improvement and one simplification to the [existing commands](README.md#run-levels) and [Python interfaces](docs/DESIGN.md#python-execution-and-offline-replay). Identify which steps required manual judgment or repeated bookkeeping.
- [x] Write a short protocol and a copyable experiment record. Link both from the user guide. Show how a routine fix can stop after a reproduction and a valid control, and when uncertainty, interacting changes or suspect checks justify a comparison.
- [x] Start the record with the decision, hypothesis, observation that would disprove it, protected behavior, unacceptable outcomes, meaningful benefit, cost limit and stopping rule. Derive expectations from requirements independently of the baseline.
- [x] Capture the baseline revision, proposed alternatives, changed variable, matched inputs, environment, grader or rubric, run names and evidence locations. Include case selection, order, model settings where relevant, repeat policy and any planned independent review.
- [x] Separate development cases from reserved examples before tuning. Include a realistic failure, a nearby valid control and a plausible wrong answer that the checker must reject. Check equivalent inputs, downstream effects and interacting changes where relevant.
- [x] Specify how to preserve first attempts, score all alternatives consistently, investigate disagreements and distinguish improvements, regressions, shared failures, ties, instability and missing evidence. Flag critical failures individually. Separate mechanical grades from reviewer judgments.
- [x] Record each iteration's diagnosis, smallest next change, expected effect, decision and rationale. Include the last completed step, next action and resume instructions. Keep raw replies, hidden cases, keys and review sheets private. Publish only sanitized evidence.

**Exit criterion.** A maintainer can plan a trial and explain what would change the decision using the written protocol alone.

### 16. Exercise the full cycle outside the plugins

- [x] Work through [Parcel](examples/parcel/evaluations/suite.json) from a clean installation with no model account. Document the inclusive threshold, reproduce a faulty comparison, protect neighboring weights and equivalent formatting, and reserve a new input before editing.
- [x] Compare the unchanged baseline, minimal repair and a credible alternative or removal. Keep inputs and grading fixed. Show the failing assertion, passing control and a deliberate fault that would expose a weak grader.
- [x] Pause and resume the same run. Show how to start a new named run when inputs or grading change. Compare first attempts and preserve failures. Demonstrate replay or historical reporting using the appropriate supported interface.
- [x] Minimize a failure and distinguish implementation, requirement, fixture, grader and environment problems. Correct a faulty check on both sides, preserve the original evidence and repeat the affected comparison.
- [x] Decide whether to refine, simplify, keep, discard or defer. Check the frozen candidate on reserved inputs. If a case guides another edit, replace it before claiming fresh confirmation. Retain the smallest useful regression and its valid control.
- [x] Publish a worked example with commands, expected observations, limits and a completed decision record. Have a fresh checkout reproduce it without private files, plugins or a custom scheduler.

### 17. Pilot the protocol in the three consumers

Use the linked reports as historical evidence. Reused examples count as known controls. Record fresh observations separately and keep live calls opt-in.

| Pilot | Question to answer | Starting evidence |
| --- | --- | --- |
| Project Realignment | Can the coordinator choose the right depth and can reviewers distinguish unknown coverage from a confirmed gap? | [Coverage comparison](https://github.com/RareLight/project-realignment/blob/0ae08e0c603d7473975f6e8bc64e0ca96fbd1f27/evaluations/reports/v1.1.1.md) |
| Prompt Workshop | Can a shorter instruction preserve meaning, exceptions and unrelated behavior? | [Instruction removal](https://github.com/RareLight/prompt-workshop/blob/c0d6148d469be670ce29716532960b2bf677c798/evaluations/reports/v1.0.1.md) |
| Plugin Marketplace | Can we separate response quality, observed skill selection and persistent state? | [Installed comparisons](https://github.com/RareLight/plugin-marketplace/blob/6cbcd0aa225bee2889193fb7e7ff1d0f4efed2c2/evaluations/refinement.md) |

- [x] Have each consumer apply the draft record to a bounded decision. Keep its fixtures, acceptance thresholds, grading rules and integration checks local. Compare an unchanged configuration with one controlled intervention.
- [x] Exercise structured grading and [blind prose review](README.md#review-prose-without-seeing-the-configurations) where appropriate. Check reviewer agreement before reveal on consequential disputes. Bound matched repeats and report inconclusive results without turning them into passes.
- [x] Collect each project's decision, retained regression, limitations and reproducibility notes. Record actual duplication, mistakes, time spent and recovery work. Revise the protocol using those observations.

### 18. Decide what to automate

- [x] For each recurring step, compare the existing workflow, clearer instructions, a local helper and a shared change. Favor shared automation for a demonstrated cross-project need or a defect in the framework's own contract.
- [x] Evaluate linking related runs, checking comparison inputs, summarizing changes across iterations and tracking promotion of cases. For each proposal name the error or cost it would prevent, evidence from pilots, maintenance burden and a test that could disprove the benefit.
- [x] Record adopt, defer or reject decisions. A documented workflow can close this stage if existing interfaces suffice. Keep domain judgments, automatic code changes and publication decisions outside the runner.
- [x] For accepted changes, reproduce the problem first, implement the smallest compatible fix and test valid and invalid inputs. Challenge mixed revisions, stale or missing evidence, duplicate replies, interrupted grading, reviewer leakage and misleading aggregate improvements where applicable.
- [x] Compare the revised workflow with the original on the same pilots. Remove steps that add cost without protecting a requirement. Record measured benefits and unresolved risks.

### 19. Verify compatibility and decide on release

- [x] Review the combined changes against the [1.x compatibility policy](docs/DESIGN.md#compatibility-policy). Check existing commands, exit codes, adapters, stored reports, review integrity and offline defaults. Document any optional additions and migration steps.
- [x] Verify instructions, links, example outputs and privacy in a clean checkout. Run the framework suite and Parcel offline. For runner changes, repeat the [upgrade and rollback rehearsal](#12d-verify-compatibility-and-decide-readiness) with the built wheel, historical evidence and all three consumers.
- [x] Confirm routine CI remains offline and separate from publication. Record local and hosted results, gaps, tested revisions and rollback steps. Make individual release and adoption decisions for the framework and consumers.
- [x] Decide whether the evidence justifies 1.1.0, a documentation update alone or further work. If shipping, verify the published artifact against the tested build. For each adopting consumer, update the exact dependency and suite version together and verify its CI.

### Evidence and handoff

- **15–16.** The [record](docs/EXPERIMENT_RECORD.md) and [Parcel walkthrough](examples/parcel/EXPERIMENT.md) were exercised with a Git archive of `056b85c` and the released 1.0.0 wheel on Python 3.12.16. The documented shell blocks reproduced all five runs, the one-call pause and resume, rejection across different answer keys and the independent padded boundary check. The [published walkthrough](https://github.com/RareLight/regression-lab/blob/4d29be146399fbf60a21b73fa0225eb28a72ce35/examples/parcel/EXPERIMENT.md) matches the tested copy.
- **17.** The [three consumer pilots](docs/archive/PILOTS.md) tested the scope of existing checks with controlled faults and restored each control. Offline replay verified 50 prior responses. The earlier peer review remained at 29/30 agreements. No new model behavior was measured. The coordinator's depth decision and fresh installed trials remain consumer tasks.
- **18.** The [automation review](docs/archive/PILOTS.md#automation-decisions) found a narrower remedy. Identify the exact assertion for each claim and check that it fails on the intended fault. All three faults survived the offline smoke command alone and all three were caught by the named tests. No shared code change was accepted, so additional runner fault tests and migration work do not apply.
- **19.** All 37 framework tests and the four Parcel controls passed with the installed release. Consumer validation and offline suites passed. The public interfaces, Python support, suite and report formats, published wheel, workflows and three consumer pins are unchanged. Keep the released wheel and restore the prior documentation for rollback. No artifact release or consumer upgrade is planned.
- [x] The [hosted workflow for `4d29be1`](https://github.com/RareLight/regression-lab/actions/runs/52324047904) passed the installed-wheel tests and Parcel smoke checks on CPython 3.10 through 3.15. The full experimental walkthrough ran locally. Reopen runner development if a reproducible gap remains after following the protocol.

### 21. Finding prior decisions

We checked the [three deliberate faults](docs/DECISIONS.md#which-assertion-catches-the-fault) again and reviewed the consumer reports against the current package files. The reviewed registers cover eight topics. The following diagnostic tested whether a fresh session could identify a topic from a question.

- We used isolated, tool-free Codex CLI 0.180.0 sessions with gpt-6.3-astra at low effort. Each lookup received eight synthetic questions together and a sorted list of the eight second-level register headings. No project files, private runs or prior messages were accessible. A match required the exact heading of the owning topic.
- The first lookup matched 6/8. The repeat matched 5/8. Both missed the optional guide link and the unwaived score of 12. The repeat also missed checkpoint recovery. Adding each entry's opening decision paragraph to the headings produced 8/8 matches on the same questions. Separate answer checks with the two originally missed entries recovered the decisions, limits and relevant reports.
- **Limit.** This was a supplied index and one expanded lookup. It did not test unaided repository search, measure time saved or establish that the extra context caused the improvement. Use the topic and opening rationale when a title is ambiguous. Treat these examples as known controls. Reserve fresh questions for the comparison with the prior workflow.

### 22. Comparing historical review with the existing workflow

- [x] Freeze the cutoff, candidate, decision criteria, eight screening pairs and four reserved pairs. Verify that both configurations have the same report choices and receive no future outcomes.
- [x] Compare independent selections and recommendations. Save blind judgments and disagreements before revealing labels. Verify the selected texts and replay all 48 author replies.
- [x] Check the frozen workflow against the reserved pairs. Neither configuration gained a decision on the screen, so no split required a repeat or revision.
- [x] Record the [decision and limitations](docs/archive/HISTORY_PILOT.md#review-and-limitations). Revisit selective retrieval only if actual reviews repeatedly miss prior evidence. Carry the unsupported zero assumption into semantic preservation testing.

### 26. Check model compatibility and independent grading

- [x] Freeze the [matched requests, historical evidence and released packages](docs/archive/MODEL_COMPARISON.md#design). Collect 48 first replies and 16 scheduled repeats across four author configurations. Verify all 64 offline.
- [x] Calibrate two reviewers, include six archived replies and preserve original scores before adjudication. [Audit and recheck](docs/archive/MODEL_COMPARISON.md#reviewer-agreement-and-audit) the effect of omitted evidence and unclear coverage criteria.
- [x] Record [where behavior transferred](docs/archive/MODEL_COMPARISON.md#results-by-task), remaining uncertainty, cost and reopening conditions. Update the experimental procedure and record. Keep the runner, consumer pins and packages unchanged.

### 27. Maintain the regression suites

- [x] Connect the [short failure record](docs/EXPERIMENT_RECORD.md#from-a-reported-failure) to the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle). Keep synthetic reproductions and controls with their owners.
- [x] Check the cadence against the four offline workflows and separate targeted, release, model and installed checks. Retain the existing weekly monitoring.
- [x] Complete a [maintenance review](docs/archive/PILOTS.md#maintenance-review). Challenge existing tests with initial and reserved faults, verify the replacement against the old fault and review duplicate calls, stale claims, automation and release costs.

### 28. Formalize the method and experimental controls

- [x] Define [bounded evolutionary refinement](experiments/EVOLUTION.md), when to use it and how to compare alternatives without exposing reserved cases. Add [optional branch history](docs/EXPERIMENT_RECORD.md#optional-branch-history) to the private record.
- [x] Rehearse [Parcel selection](experiments/SELECTION.md) with Regression Lab 1.0.0. Replayed 38 local replies. Two complementary parents survived until a stronger child passed both protections and all four selection cases. The example refused an extra call.
- [x] Verify the exercise rejects six deliberate faults in temporary copies. These bypassed the veto, dropped a specialist, kept a redundant tie, admitted a paused run, accepted unresolved evidence or exceeded the allowance. All 37 framework tests and four offline Parcel checks passed. Runner, packages and pins are unchanged.

### 29–33. Compare refinement methods and check consumer transfer

- [x] Record the [shared first edit](docs/archive/REFINEMENT.md#a-shared-first-edit), independent scores, spend and lack of divergent selection.
- [x] Review [consumer outcomes](docs/archive/REFINEMENT.md#consumer-transfer), preserve original grading and check transfer separately from installation.

### 33B. Independent software pilot

- [x] Run the [synthetic catalog](experiments/catalog/README.md). Compare fixed and searched configurations, check all 64 against a reference and confirm on a second distribution. Record the storage and timing trade-offs.
- [x] Repeat the deterministic analysis and replay 744 replies. Keep fast test checks in CI and timing out of pass criteria.

### 34. Promotion decision

- [x] Record the [promotion decision and reopening conditions](docs/archive/REFINEMENT.md#decisions-after-the-pilots). The experiment needed no shared runtime changes.

### 34A. Capture ordinary outcomes

- [x] Extend the existing [record](docs/EXPERIMENT_RECORD.md#ordinary-development). Rehearse three retrospective decisions, including a comparison that stopped early and a grader correction. Treat quota interruptions as operational events.
- [x] Try it prospectively on benchmark design. Link the follow-up correction to that decision.
- [x] Review the Workshop and Realignment revisions. [Separate repeated evidence from duplicated work](docs/EVIDENCE.md#plugin-maintenance-review), keep the discriminating controls and remove duplicate attribution fields from short records.

### 34B. Check benchmark structure

- [x] Document the six [public tasks](experiments/benchmarks/README.md), alternatives, constraints, gains, evidence limits and private split procedure.
- [x] Enumerate the small spaces. Verify different parent choices, early stopping, noise, late failure, adversarial controls, deterministic replay and resumption. Run the [offline tests](experiments/benchmarks/test_v1.py) in CI.

### 34C–34D. Compare methods and test prospective choices

- [x] Freeze the private splits and comparison budget. Compare conventional engineering, random, local and evolutionary methods. Report measured cost, uncertainty, failures and the first different choice.
- [x] Confirm both groups of locked finalists, replay the original histories after the tie correction and [report paired outcomes](docs/archive/ORDERING.md#frozen-orders-on-unseen-workloads). Keep the current workflow.
- [x] Check predictions on fresh scheduling and batching workloads and two synthetic prompt tasks under two model settings. [Retain manual choice](docs/archive/DECISION.md#decision-and-reopening-conditions). Revisit after recurring misses or material changes.

### Maintenance after 34D

- [x] Consolidate the ordinary and reported-failure records. Separate advanced checks, experiments requiring user approval and historical studies. Keep the maintenance and checklist links used by consumers.
- [x] Move supporting guides to [docs](docs/DESIGN.md), completed reports to the [archive](docs/archive/REFINEMENT.md#research-archive) and research fixtures to [experiments](experiments/benchmarks/README.md). Keep the [older formats](tests/compat/README.md) under active test for 1.x compatibility.
- [x] Verify the offline example, pause and resume, faulty key, restored comparison and all three consumer suites. [Review CI cost and coverage](docs/DECISIONS.md#choosing-a-refinement-method).

### 35–37. Conditional work

- [ ] If repeated work warrants it, qualify an existing tool in isolation before integration.
- [ ] If a real consumer supplies a bounded problem, compare against a credible engineered solution with fresh workloads. Seek approval for search only after focused repairs stall.
- [ ] If a distinctive name is justified, rehearse migration and rollback separately, preserving 1.x compatibility.

**Next maintenance review.** Start with the next real finding, material environment change or release candidate. Revisit claims affected by that event. Record actual duplication if equivalent live work is scheduled twice.

**Resumption.** At each pause, record the last completed item, evidence reference, unresolved decision and next action here. Keep private run details in the owning project's ignored run directory. Mark conditional work complete only with evidence or a reason it did not apply.
