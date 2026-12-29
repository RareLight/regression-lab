# Running an experiment

Start with a decision. If a small fix has a clear expected result, reproduce the failure, fix it and check a nearby valid case. Stop there if the evidence settles the question. Use a matched experiment when the benefit is uncertain, changes interact, a costly rule might be redundant or a passing check could hide a failure.

Use the [experiment record](EXPERIMENT_RECORD.md) in the project's existing notes. Fill only the relevant fields. The [Parcel walkthrough](examples/parcel/EXPERIMENT.md) shows a whole cycle offline. The protocol works with the [CLI](README.md#run-levels), the [Python interface](DESIGN.md#python-execution-and-offline-replay) or ordinary project tests.

## Maintenance cycle

Start with the smallest check that could change the decision. Keep the record beside the owning project. A routine fix with an independent expected result and a passing neighbor can stop there.

Use the [ordinary development entry](EXPERIMENT_RECORD.md#ordinary-development) to include successful work alongside failures. Append later observations to the same decision. At review, [check attribution and denominators](EVIDENCE.md#counting-and-attribution) before comparing outcomes.

1. **Capture privately.** Record the affected decision, current requirement, observed result, version and relevant host conditions. Replace private data with invented values. Preserve the relationship that caused the failure, including earlier turns if necessary. If the synthetic case no longer reproduces it, keep the claim open and note what evidence is missing.
2. **Locate the first divergence.** Check the input, expected answer, grader and environment before changing product behavior. Pair the failure with a nearby valid case. For a changed check, demonstrate that the old check misses a plausible fault and the replacement catches it for the intended reason. See [diagnosis](#4-score-and-diagnose).
3. **Compare and confirm.** For uncertain changes, reserve an unseen example, set a budget and compare one change against the same baseline. Freeze the candidate before confirmation. If confirmation changes the design, replace the used example before making a new claim. Keep an inconclusive result visible.
4. **Keep the regression.** Put the smallest distinguishing case and its valid control in the owning suite. Keep exact checks offline where possible and give judgment calls a separate rubric. Record the assertion, result, limitations, rollback and trigger to revisit. Publish only a sanitized summary.

### When to run checks

| Trigger | Checks and decision |
| --- | --- |
| Commit, push or pull request | Run affected deterministic tests locally. On pushes and pull requests run the repository's offline CI, including focused tests and suite validation. The weekly rerun checks for environment drift. |
| Proposed behavior change | Reproduce on the unchanged revision, then compare the affected family and its closest control under matched settings. Escalate when results conflict, fixes interact or a safeguard might be lost. |
| Release candidate | Challenge the frozen change with plausible faults, reserved examples and the affected integrations. Check the actual installed artifact, including routing and handoffs where applicable. Record skipped checks and remaining uncertainty before the release decision. |
| Material model, grader, host or dependency change | Reopen only affected claims. Regrade shared replies when reviewers change. Check fresh matched requests for behavior, verified reads for routing and an actual restart for persistence. |

### Review the suite

At release review or after a recurring failure, revisit the evidence behind each affected decision. Name the unique fault, valid neighbor and cost of each overlapping check. Before retiring a test, verify that its replacement catches the same faults, accepts the same valid alternatives and still covers the relevant configurations in CI or the release process. Preserve independent and high-consequence checks. Record how to restore any rotated case.

When planning live comparisons, check for identical work across projects. Count a shared observation once only when the inputs, history, instructions, model settings, grading and decision match. Keep deliberate repeats, independent confirmation and host trials separate. Measure recurring costs or errors before adding shared automation. The [first maintenance review](PILOTS.md#maintenance-review) demonstrates the distinction.

## Challenge an evaluation

Choose the smallest useful technique. Keep native tests, expectations and release decisions with the owner. Record the property, its preconditions and an observation that would disprove it.

| Technique | Procedure | Limit |
| --- | --- | --- |
| [Mutation](https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf) | Introduce one plausible defect into an isolated implementation, fixture or answer key. Check clean, changed and restored runs. Save a different fault for verification. | A crash or unrelated assertion proves nothing about the intended fault. Inspect survivors for equivalent behavior. |
| [Property-based testing](https://github.com/HypothesisWorks/hypothesis) | Derive legal inputs from the contract. Enumerate small domains or generate and minimize failures. Preserve the smallest counterexample and a passing neighbor. | Keep the input generator independent of candidate behavior. A finite sample cannot prove the property. |
| [Metamorphic testing](https://eprints.whiterose.ac.uk/id/eprint/110335/) | Declare what a transformation must preserve or change. Pair a harmless reordering with a change that must reverse the decision. | Keep related cases together. A consistently wrong system can satisfy a relationship. |
| [Differential testing](https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf) | Run independent implementations on identical inputs. Minimize disagreements and settle them from the requirement or independent examples. | Agreement alone cannot establish correctness. Leave disputed outcomes unresolved. |

Protect evaluation from the search. A proposer may see only the authorized development evidence. Changes to expected results, mandatory conditions, scoring or benchmark workloads require independent review and a new comparison. Never run untrusted generated code in a trusted adapter.

## Review prior evidence

This section is optional. The [historical review pilot](HISTORY_PILOT.md) found that routinely supplying the whole register and procedure increased input without improving decisions in the sample. Routine fixes with a clear local check can stay local.

When prior evidence could change a decision, look up the behavior or failure in the owning project's `DECISIONS.md`. Follow the topic to its report, current implementation and regression case. If there is no entry, search relevant reports or Git history only as far as needed to resolve the question.

1. What did we try, including alternatives we dropped?
2. What did the evidence establish, and what could the checks have missed?
3. Which assumptions have changed since then?
4. What remains uncertain for this decision?
5. What new observation would change the choice?

**Stop** if the earlier evidence still settles the question. Cite it and record why it applies. **Recheck** only the affected claim if an assumption changed, evidence conflicts or uncertainty could reverse the decision. State what a repeat could teach us, including why a previously unsuccessful approach deserves another trial. If the evidence is missing, say so and proceed from the current requirements. A newer report takes precedence only where it resolves the same question under applicable conditions.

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

## 1. Decide what would change your mind

Write down the observed problem, who it affects, the smallest worthwhile benefit and the decision it would change. Derive the expected result from a requirement or independent calculation. A baseline can be wrong. State a falsifiable prediction, protected behavior and any outcome that rules out adoption regardless of the total score.

Choose a budget and a stopping rule before collecting replies. A deterministic counterexample can settle a claim. For variable outputs, decide what would warrant a matched repeat, which cases need an independent reviewer and when to report uncertainty. Stop when the decision is settled or another trial would cost more than the decision warrants.

## 2. Design a comparison that can catch an error

- Preserve the baseline and identify each candidate by revision or reproducible edit. Change one thing at a time. For a costly intervention, include a version without it. After isolating effects, check combinations that could interact.
- Pair a realistic failure with a nearby valid case. Include equivalent inputs, an opposite change, downstream results or durable side effects where relevant. Check a plausible wrong answer against the actual assertion and verify that a valid answer passes.
- Name the specific assertion that protects each important claim. Verify the unmodified control, introduce a single disposable fault, require the expected assertion to fail and restore the control. A crash or a different failure gives no evidence that the check works. The [consumer pilots](PILOTS.md) show why a green offline run alone is insufficient.
- Reserve representative unseen examples before tuning. Keep them out of the development suite. A case that informed a change becomes a known regression and needs a fresh replacement for independent confirmation.
- Fix the requests, settings, order policy, dependencies, grading rules and environment across variants. Keep answer keys and version labels away from the system being tested. Use isolated copies and synthetic data. Simulate external effects.

## 3. Collect matched evidence

Start with `regression validate` and `regression run --offline --name controls`. Check what the project's offline suite measures. A local command can exercise a real program. An adapter may only calibrate a grader. For a command-based comparison, use separate names for each revision and `regression report --name candidate --against baseline`. Check that the intended variable was the only change. A matching protocol alone cannot establish that a custom grader or environment stayed fixed.

For authorized model trials, use the [opt-in comparison](README.md#opt-in-model-comparisons) with fixed public snapshots. Keep histories independent across configurations and preserve context within a conversation. The default runner repeats a split family at most once. Count repeats separately from first attempts. Review-only turns remain unresolved automatically, so a difference found by reviewers needs a separately named matched trial if the repeat rule calls for one.

Record run names and evidence locations. A limit applies to each invocation. After a pause inspect the state, restore the original inputs and environment and use `regression resume --name NAME` for a CLI run, adding `--live` for live trials. For direct Python execution, repeat the original invocation against the same directory. Start a new name for changed inputs or grading. Keep pending replies, interruptions and critical stops visible. An interrupted request is missing evidence unless a required deadline was itself missed.

## 4. Score and diagnose

Check exact fields mechanically when wording is constrained. For judgment calls, define acceptable meaning and disqualifying errors first. Use [blind review](README.md#review-prose-without-seeing-the-configurations) before seeing labels. When a second opinion matters, compare independent sheets before reveal. Preserve both initial verdicts and document adjudication separately. Reviewer agreement alone cannot establish correctness.

Compare the same cases and turns. Separate gains, regressions, shared passes, shared failures and inconclusive or missing observations. Report counts with denominators, critical failures, cost and instability. Keep the initial screen, selected repeats and reserved examples distinct. Never let a manual pass erase a mechanical failure. Source-text results cannot establish installation, selection or persistence.

Name the target model and host before running a comparison. Separate the results required for release from secondary checks. If the target changes after a miss, preserve the original decision. Freeze a new comparison against the release and reserve a fresh case for the revised scope. The [plugin review](EVIDENCE.md#plugin-maintenance-review) illustrates this distinction.

When changing models or graders could change a decision, use a small overlap sample. Give the new reviewers the same anonymized earlier replies alongside fresh ones. Calibrate them first on a known fault and a valid alternative. A changed judgment on an identical reply calls for checking the rubric. To assess behavior, compare fresh replies under the same criteria. The [model comparison](MODEL_COMPARISON.md) shows how to record both results.

| Possible cause | Smallest useful check |
| --- | --- |
| Requirement unclear | Resolve one example where the competing interpretations disagree. |
| Implementation defect | Reduce the input and trace the first divergence from the requirement. |
| Fixture or answer key wrong | Derive the expected value independently and inspect the actual input. |
| Grader too weak or strict | Try a known fault and a valid alternative. |
| Environment or host | Repeat the same input with the dependency, installation or host condition isolated. |

If the check was wrong, preserve its original results, fix it and reassess **all** configurations under the corrected rule. Keep those results separate. [Offline replay](DESIGN.md#python-execution-and-offline-replay) tests whether recorded automatic results still reproduce. It does not revise them or measure fresh behavior.

## 5. Refine, confirm and retain

Make the smallest change that addresses the diagnosed cause. Rerun the affected comparison and neighbors. Prefer the simpler tie when the checks could have detected harm and safeguards survive. Otherwise retain the protection or defer. Record what changed your decision after each iteration.

For recurring failures or competing fixes with distinct strengths, consider a [bounded comparison of refinement methods](EVOLUTION.md). The [first pilot](REFINEMENT.md) ended before the policies diverged. Keep ordinary maintenance as the default.

Freeze the candidate before opening reserved cases. Verify the actual deliverable where packaging or integration matters. Turn the smallest useful failure and its valid control into a durable project test. Demonstrate that it detects the fault and accepts the repair. Record the decision, unsupported claims, remaining risks and rollback. Release authority stays with the project.

Keep the full record and raw runs private. Share only a sanitized summary with enough revision, method and result detail for another maintainer to evaluate the decision. Report repeated manual work to the framework with its observed cost or error.

If the project keeps a [topic entry](EXPERIMENT_RECORD.md#decision-register-entry), link the evidence and the reason to reconsider. Preserve a superseded decision's rationale and link it to its replacement. The [framework register](DECISIONS.md) covers shared methods. Consumer projects own their product decisions.
