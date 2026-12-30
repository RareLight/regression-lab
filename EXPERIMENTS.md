# Running an experiment

Use the smallest comparison that can settle the decision. Start with the project's own tests or the [offline runner](README.md#try-it-offline). Keep exact checks and rubrics in the owning project.

## Maintenance cycle

1. **Reproduce.** Derive the expected outcome independently. Preserve the original result, environment and any earlier turns that matter. Replace private inputs with a synthetic case. If the failure disappears, record the uncertainty.
2. **Check the cause.** Pair the failure with a nearby valid input. Locate the first divergence, including possible fixture, grader or environment errors. When changing a check, show which fault the old check missed and why the replacement catches it.
3. **Repair and stop.** Compare the smallest repair against the same inputs. Keep the distinguishing test and its valid neighbor. Use [one short entry](docs/EXPERIMENT_RECORD.md#ordinary-development) for the decision and its follow-ups. Stop when the result settles the question and required checks pass.

### When to run checks

| Situation | Next check | Stopping point |
| --- | --- | --- |
| Commit, push or pull request | Run affected deterministic checks locally. Keep offline CI and the weekly drift check. | No unresolved failure in the affected checks. |
| A passing check could hide a fault | [Challenge the evaluation](#challenge-an-evaluation) with a plausible wrong answer and a valid alternative. | The intended assertion fails on the fault and passes after restoration. |
| Effects are uncertain, changes interact or a protection may be lost | Use the [matched comparison](#1-decide-what-would-change-your-mind) below. Isolate changes before combining them. | The evidence settles the decision or the budget ends. Leave remaining uncertainty open. |
| Judgment or variable output matters | [Calibrate and blind the review](#4-score-and-diagnose). Schedule any matched repeat before seeing results. | Preserve disagreement and first results. A critical miss blocks adoption. |
| Release candidate | Freeze the package, challenge it with plausible faults and reserved examples, then verify affected integrations, installation, routing and handoffs. | Record evidence and gaps against the owner's release criteria. |
| Model, grader, host or dependency changed | Recheck only affected claims. Regrade saved replies to test reviewers. Use fresh requests for behavior, verified reads for routing and a restart for persistence. | Limit conclusions to what was observed. |
| Focused checks stalled and a specific experiment could settle the decision | [Propose an experiment](#propose-an-experiment) if it is the best next step. | Wait for explicit approval before starting it. |

### Review the suite

At release review or after a recurring failure, revisit the evidence behind each affected decision. Name the unique fault, valid neighbor and cost of each overlapping check. Before retiring a test, verify that its replacement catches the same faults, accepts the same valid alternatives and still covers the relevant configurations in CI or the release process. Preserve independent and high-consequence checks. Record how to restore any rotated case.

When planning live comparisons, check for identical work across projects. Count a shared observation once only when the inputs, history, instructions, model settings, grading and decision match. Keep deliberate repeats, independent confirmation and host trials separate. Measure recurring costs or errors before adding shared automation. The [first maintenance review](docs/archive/PILOTS.md#maintenance-review) demonstrates the distinction.

## 1. Decide what would change your mind

For an advanced comparison, extend the [same entry](docs/EXPERIMENT_RECORD.md#before-collecting-results). State the minimum useful improvement, protected behavior and vetoes. Define the release target, secondary checks, cost ceiling, repeat condition and stopping rule. Skip trials that cannot change the decision.

## 2. Design a comparison that can catch an error

- Fix the starting revision, dependencies, environment, requests, settings and scoring policy. Change one thing. For a costly rule, compare removal too.
- Pair a realistic failure with a valid neighbor. Test interactions, opposite outcomes and downstream effects where relevant. [Challenge weak checks](#challenge-an-evaluation) before trusting a passing score.
- Reserve unseen cases before tuning. Keep inputs synthetic, side effects simulated and trial copies isolated. Withhold answers and configuration labels.
- Name the target model and host when applicable. If the release target changes after a miss, preserve the original decision and plan a new comparison against the release with fresh evidence. See the [plugin review](docs/EVIDENCE.md#plugin-maintenance-review).

## 3. Collect matched evidence

Start with `regression validate` and `regression run --offline --name controls`. Check what the suite exercises. A passing adapter may only establish that a grader works. For local commands, use distinct run names and `regression report --name candidate --against baseline`. Check the environment separately.

For [authorized model comparisons](README.md#opt-in-model-comparisons), keep each version's conversation intact and histories independent. The runner repeats an automatic split family at most once. Review-only replies remain unresolved automatically. A reviewer-triggered repeat needs a separately named matched run.

Limits apply per invocation. Keep the [checkpoint](docs/EXPERIMENT_RECORD.md#pause-or-resume) and [resume](README.md#resume-a-paused-run) with unchanged inputs and environment. Live runs require `--live` again. Python callers repeat the original invocation against the same directory. Keep interruptions separate from failures unless a required deadline was missed.

## 4. Score and diagnose

Use exact checks for constrained fields. For subjective decisions, freeze the rubric, then calibrate reviewers on a known fault and a valid alternative with the same source evidence. [Blind the replies](README.md#review-prose-without-seeing-the-configurations). Count a conversation once and inspect each consequential turn. A correct final answer can hide a faulty clarification.

When a second opinion matters, compare independent sheets before reveal. Preserve both judgments and any adjudication. Matching labels can include shared errors. When changing reviewers, grade a small overlap of identical replies before inferring a behavior change. See the [reviewer comparison](docs/archive/MODEL_COMPARISON.md).

| Possible cause | Smallest useful check |
| --- | --- |
| Requirement unclear | Resolve one example where the competing interpretations disagree. |
| Implementation defect | Reduce the input and trace the first divergence from the requirement. |
| Fixture or answer key wrong | Derive the expected value independently and inspect the actual input. |
| Grader too weak or strict | Try a known fault and a valid alternative. |
| Environment or host | Repeat the same input with the dependency, installation or host condition isolated. |

For a faulty check, retain the original grades, fix the cause and reassess **all** configurations under the corrected rule in a separate comparison. [Replay](docs/DESIGN.md#python-execution-and-offline-replay) verifies recorded automatic results. It cannot revise them or measure fresh behavior.

## 5. Refine, confirm and retain

Recheck the smallest repair and its valid neighbors. Prefer the simpler tie only when the checks could detect harm and safeguards survive. If repairs stall, stop and record what remains unresolved. A manual pass cannot erase a mechanical failure. Report matched gains, regressions, shared passes, shared failures and missing evidence with denominators. Separate repeats, review decisions and confirmation. A critical miss takes precedence over totals.

Freeze the candidate before opening reserved cases. A case used to revise the design becomes a regression. Replace it for independent confirmation. Source-text trials cannot establish installed behavior. Verify affected release conditions separately. Keep the smallest distinguishing check and valid control. Record the [decision and rollback](docs/EXPERIMENT_RECORD.md#decision). Release authority stays with the owner.

Keep raw runs private. Share a sanitized report with enough revision, method, cost and outcome detail to assess the choice. Link a durable [topic entry](docs/EXPERIMENT_RECORD.md#decision-register-entry) if useful. Preserve the rationale for superseded decisions.

## Challenge an evaluation

Choose the smallest useful technique. Keep native tests, expectations and release decisions with the owner. Record the property, its preconditions and an observation that would disprove it.

| Technique | Procedure | Limit |
| --- | --- | --- |
| [Mutation](https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf) | Introduce one plausible defect into an isolated implementation, fixture or answer key. Check clean, changed and restored runs. Save a different fault for verification. | A crash or unrelated assertion proves nothing about the intended fault. Inspect survivors for equivalent behavior. |
| [Property-based testing](https://github.com/HypothesisWorks/hypothesis) | Derive legal inputs from the contract. Enumerate small domains or generate and minimize failures. Preserve the smallest counterexample and a passing neighbor. | Keep the input generator independent of candidate behavior. A finite sample cannot prove the property. |
| [Metamorphic testing](https://eprints.whiterose.ac.uk/id/eprint/110335/) | Declare what a transformation must preserve or change. Pair a harmless reordering with a change that must reverse the decision. | Keep related cases together. A consistently wrong system can satisfy a relationship. |
| [Differential testing](https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf) | Run independent implementations on identical inputs. Minimize disagreements and settle them from the requirement or independent examples. | Agreement alone cannot establish correctness. Leave disputed outcomes unresolved. |

Protect evaluation from the search. A proposer may see only the authorized development evidence. Changes to expected results, mandatory conditions, scoring or benchmark workloads require independent review and a new comparison. Never run untrusted generated code in a trusted adapter.

## Propose an experiment

An agent can recommend an experiment without waiting for the user to name it. First rule out unclear requirements, faulty checks and environment problems. If a cheaper check would settle the question, use it instead.

- Suggest [evolutionary refinement](experiments/EVOLUTION.md#when-search-helps) for a reproducible failure when direct repairs stall and alternatives have different strengths.
- Suggest [extensive history review](#review-prior-evidence) when a targeted lookup leaves a consequential conflict that earlier evidence could resolve.

Explain what stalled, why this method could change the decision, its scope, cost ceiling and stopping rule. Offer a clear way to stop and a cheaper option where useful. Ask one short question with selectable choices and free text when available.

> Two routing fixes each lose a different protected case. I recommend testing combinations against both cases. Which next step should I take?
>
> - Run an evolutionary search offline. Stop at the first confirmed fix or 20 evaluations, including fresh confirmation.
> - Compare just the two failures in the saved traces.
> - Keep the current version and leave the issue open.

An explicit user request or approval covers only the agreed scope. Reuse it without asking again. Silence, “continue” or a preselected option gives no new permission. Without approval, even in unattended runs, keep the experiment off and continue independent work. Respect a decline and revisit only if the evidence changes. Ask again before expanding the scope or budget. Approval never changes release requirements.

## Review prior evidence

For a specific question, consult the relevant decision or report only if it could change the outcome. Check it against the current requirement. Stop if it still applies. If evidence is missing, proceed from current requirements and flag the gap. An old example alone cannot establish a current requirement.

**Extensive review needs [user approval](#propose-an-experiment).** The [historical review pilot](docs/archive/HISTORY_PILOT.md) found that supplying full registers increased input without improving decisions. For an approved investigation, trace the [topic](docs/DECISIONS.md) to the report, implementation and regression. Identify rejected alternatives, changed assumptions, remaining uncertainty and the observation that would reverse the choice. Newer evidence supersedes only claims it actually resolves.

### Assess each claim

| Claim | What to verify before reuse |
| --- | --- |
| Requirement or counterexample | Does the current requirement still imply the same result for the disputed input? |
| Implementation or regression protection | Does the current code still exercise the same path, and does the assertion distinguish the fault from a valid neighbor? |
| Relative effectiveness of instructions | Did the wording, tasks, model, reasoning settings or grading rubric change materially? Keep useful failure cases even when an old comparison needs repeating. |
| Installation, selection or persistence | Check the package, metadata, host, enabled sources and available traces. A correct answer alone cannot establish selection. |
| Time, usage or maintenance cost | Recheck the workload, environment, pricing or team process before using an earlier measurement to justify an investment. |

Use **current** when the relevant assumptions still hold, **conditional** when the claim applies only within named limits, and **needs revalidation** when a material assumption changed or cannot be verified. Use **superseded** for a claim replaced by linked evidence and **historical** for an observation kept solely for context. Assign these labels to individual claims. A single report can contain several kinds.

Keep prior verdicts, preferred alternatives and review keys out of blind scoring. If the experiment tests historical research itself, give each configuration only the history allowed by the design. Withhold later outcomes from both. Previously used cases remain known controls.
