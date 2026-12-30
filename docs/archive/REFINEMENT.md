# Which refinement method earned its cost?

## Research archive

These completed studies and preserved examples are references. They impose no steps on an ordinary fix or release. For an [approved experiment](../../EXPERIMENTS.md#propose-an-experiment), use the [current search procedure](../../experiments/EVOLUTION.md) or the [historical review procedure](../../EXPERIMENTS.md#review-prior-evidence).

| Question | Evidence |
| --- | --- |
| Can the suite catch a plausible fault? | [Consumer pilots](PILOTS.md), [maintenance review](../EVIDENCE.md#plugin-maintenance-review) |
| Does more historical context help? | [History pilot](HISTORY_PILOT.md), [decision register](../DECISIONS.md) |
| Could the grader explain a result? | [Model and reviewer comparison](MODEL_COMPARISON.md) |
| Did competing approaches actually diverge? | [First edit](#a-shared-first-edit), [software catalog](../../experiments/catalog/README.md), [ordering study](ORDERING.md) |
| Did search earn its cost on fresh work? | [Prospective comparison](DECISION.md) |
| How can I reproduce the mechanics offline? | [Parcel selection exercise](../../experiments/SELECTION.md), [benchmark controls](../../experiments/benchmarks/README.md) |

## A shared first edit

**Decision.** Keep conventional refinement as the default. The first edit corrected all observed errors before a second parent could be chosen. This demonstrates an instruction repair. It leaves the comparative value of branch selection unknown.

### Design

A synthetic display groups tags while ignoring case and hyphens. Leading zeros matter. Groups retain first appearance order, but the last literal spelling represents each group. The original instruction kept the first spelling and overlooked hyphens. We froze literal answers and checked them against an independent ordered mapping. We verified rejection of wrong spelling and lost punctuation. Selection and confirmation inputs stayed out of the edit request. Confirmation used previously unseen interleaved revisions, multiple internal separators and interactions between leading zeros and revisions.

Both paths started with the same revision and could change one short instruction. We shared the proposal, screen and selection while the parent and evidence were identical. Each path had a nominal allowance of 33 calls. We stopped at saturation. The common first attempt cost 11 calls once. The unused 22 per path stayed unused. We budgeted 10 baseline calls, up to 55 actual development calls, 24 separate confirmation calls, four reviewer calls including calibration, and seven slots for interruptions only. The absolute limit was 100. This replaces the human review assumption in the [original design](#stage-29-comparison-design).

| First responses | Original | Shared edit |
| --- | ---: | ---: |
| Development | 2/4 | 4/4 |
| Mandatory controls | 2/2 | 2/2 |
| Selection | 1/4 | 4/4 |
| Fresh confirmation | 3/6 | 6/6 on each path |

The 16-word instruction grew to 19 words. The edit gained one case in each confirmation family against the original, with no losses. Both paths used byte-identical finalists and tied on every case. Two scheduled repeats per configuration preserved all six initial verdicts, including the original failure on one repeated input. These are checks for instability. They add no independent task families.

### Audit and limits

Regression Lab 1.0.0 used ChatGPT-authenticated Codex CLI 0.180.0, gpt-6.3-astra at low effort, without tools. Independent gpt-6.2-astra and gpt-6.1-sol reviewers each passed six calibration controls. They saw shuffled inputs and answers without configuration identities or expected answers. Both agreed with the reference on 24/24 confirmations including repeats. A private analysis script shadowed its answer function with a schedule identifier. We qualified the function and completed adjudication offline from saved replies and unchanged sheets before revealing labels.

All 49 attempted calls returned, including one proposal and four reviewer calls. Reported totals were 422,550 input tokens including cached context, 1,593 output tokens and about 199 summed call seconds. Replayed all 44 task responses. No API fallback or customer data.

Require complementary eligible revisions and enough budget for a subsequent choice before repeating a method comparison. Record the first distinct choice. A future pilot should test this prerequisite offline and then replicate independently on several problems. Do not induce artificial losses to ensure a branch. The [selection exercise](../../experiments/SELECTION.md) remains a useful controlled check of that mechanism.

## Consumer transfer

After the shared solution, we used focused conventional changes. The decision unit for a handoff was the whole conversation. A single added duty vetoed a candidate. We retained each owner's current release. The following reports link to the cases and limits.

| Owner | What changed | Result |
| --- | --- | --- |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/blob/main/evaluations/reports/action-transfer.md) | Shorten the shared instruction or require an action check, keeping the companion fixed | Both improved one question but both retained unsupported actions. A strict threshold paired with waiver at equality is now a downstream control. |
| [Project Realignment](https://github.com/RareLight/project-realignment/blob/main/evaluations/reports/contract-transfer.md) | Cross contracts and evidence, then vary instructions while holding historical facts fixed | Direct reviews respected contract uncertainty. Neither deletion nor explicit grounding removed the false assumption from historical recommendations. |
| [Marketplace](https://github.com/RareLight/plugin-marketplace/blob/main/evaluations/reports/selection.md) | Vary installed combinations, explicit selection, intervening review and a fresh conversation | Explicit selection succeeded. Automatic results varied. A missing command did not establish why. A fresh retention task preserved the decision but elicited unsupported coverage advice. |

The two supplied-text studies together used 79 attempts of 80 including two reviewers, recalibration, selected cross-model checks and downstream probes. The recorded usage was 1,217,262 input tokens including cached context and 8,222 output tokens. The installed trials used 27 separate CLI turns and six desktop turns. They have different instrumentation and are excluded from that token total. No release candidate survived to warrant a new installation, merge experiment or broader model sweep. The repeated Sol failures are targeted evidence, not a comparison of overall model quality.

**A correction that matters.** Both reviewers agreed on the original 33 verdicts. Both lacked the same historical context. After supplying the relevant facts and testing an extra calibration pair about the earlier installation, four of six history judgments changed. Agreement checks consistency. Add one calibration pair that actually requires the evidence in the packet. Keep the withheld contract separate from evidence that the authors were allowed to cite.

## What transfers to ordinary software?

The [catalog pilot](../../experiments/catalog/README.md#first-result) used the same release for execution, exact JSON grading and replay. Its owner supplied an independent scan, literal results, rejection examples, inputs, memory constraint and timing. Checking all allowed masks exposed how easily an optimizer could appear to succeed by improving on a weak baseline. The simple greedy solution was already optimal on the development workload.

- **Keep** controlled mutations with valid neighbors, finite property checks, paired transformations and differential checks. Their value differs. The answer-key interventions in the [maintenance review](PILOTS.md#can-an-incorrect-answer-key-pass-the-suite) exposed surviving faults. The new transformations exercised missing boundary combinations. Differential testing verified agreement here, with no new implementation fault observed.
- **Keep** the ordinary comparison as the default. The instruction trial never separated parent policies and the software trial found no practical benefit. Neither gives evidence about complex code search. No surviving change required merging branches. Do not attribute success to reflection, recombination or a particular optimizer.
- **Keep local** the simulation, timing, domain claims and installation traces. The offline CLI has one local configuration. One run per distinct implementation using the existing Python interface worked. No shared scheduler, metric schema, permanent lineage store or search API is justified yet.

### Did the new checks detect their intended faults?

We ran each affected test module on a clean staged archive, with one deliberate fault, and again after restoring the original file. All five faults produced assertion failures, with clean and restored tests passing. The faults reversed the answer at the waived threshold, forced acceptance of zero into an unspecified contract, leaked the exemption into the recall question, reversed indexed result order and changed the independent reference from matching any field to matching every field. These check the fixtures and implementations. They cannot guarantee a future model answer.

## Decisions after the pilots

| Question | Decision and trigger |
| --- | --- |
| Build shared infrastructure? | Defer. Record a repeated error or avoidable cost across independent consumers before proposing a new interface. The current wrapper needs separate verification for latency, available evidence and deployment. |
| Adopt external tooling? | Defer integration. Use [Hypothesis](https://github.com/HypothesisWorks/hypothesis) if enumeration becomes impractical, [mutmut](https://github.com/boxed/mutmut) for repeated Python fault campaigns, and [pyperf](https://github.com/psf/pyperf) before consequential latency claims. Evaluate [GEPA](https://gepa-ai.github.io/gepa/api/optimize_anything/optimize_anything/) for text optimization, [Magpie](https://github.com/bloa/magpie) or [Gin](https://github.com/gintool/gin) for code search and [pymoo](https://pymoo.org/constraints/) for complex trade-offs only after a measured need. Check licensing, maintenance, transitive dependencies, isolation, Python support and actual billing including holdouts first. No dependency adoption test ran. |
| Move into a real application? | Defer until an owner has a real unresolved problem, representative workload, explicit costs and an independent correctness check. Synthetic results do not establish production benefit. |
| Rename the framework? | Retain Regression Lab and describe the broader scope. [Evolution Lab](https://github.com/kvnloo/evolution-lab) is already used in a related field. Reassess identity independently of methodology when scope stabilizes. Preserve the [compatibility commitments](../DESIGN.md#compatibility-policy), existing environments, imports, CLI, schemas and pins. |

## Stage 29 comparison design

This archived plan proposed a ceiling for one inexpensive, single-turn synthetic task with exact answers, independent of Parcel and the consumer pilots. Freeze the actual record before proposals. Establish an independent contract, challenge the grader with a plausible fault and a valid alternative, and require a reproducible miss with a passing neighbor. Stop if there is no room to distinguish methods.

| Allocation | Attempted model calls |
| --- | ---: |
| Common baseline on two development pairs, two protections and four selection cases | 10 |
| Conventional refinement | 33 |
| Adaptive search | 33 |
| Sealed comparison of baseline and both finalists on six fresh cases and two scheduled repeats each | 24 |
| **Ceiling** | **100** |

Use the same proposer, critique format, edit scope, context limit and isolated trial settings. Alternate which method runs first. Share the identical baseline once. Use the two different development pairs to check that the miss recurs. If reproduction needs extra calls, deduct them equally from development allowances or revise the design before starting. Keep challenge generation, workflow changes and merges outside this first comparison. The variable of interest is the parent policy.

Each full attempt costs one proposal including diagnosis, two calls for the first development pair, two protections, two calls for the remaining pair and four for selection. Stop early on a protected failure or a new loss on either development pair. Require at least one development gain over the parent or a shorter tie. Allow an unchanged development score for a different edit when the parent already passes all four. Neither method sees selection solutions. Charge rejected proposals too. Stop an arm after two consecutive attempts that add no eligible revision under its policy, when it cannot fund a full attempt or when its time limit expires. Return unused allowance. There is no fixed population size. Report whether the policies ever chose different parents.

Freeze the six confirmation cases as three independent failure and control pairs. Prespecify two repeat inputs, one target and one neighbor. Compare all three revisions in concealed, balanced order. Audit exact grades with two calibrated independent reviewers using the same evidence. This budget assumes human review and local grading. Set equal review time limits. If using model reviewers instead, reserve their calls before launch and recalculate the ceiling.

**Advance search to further pilots** only if it gains at least two first-attempt cases in distinct families over each comparator, loses none to either, passes all protections, remains stable on both repeats and stays within the frozen limits. Check any added complexity against the recorded maintenance limit. This is a practical pilot threshold with a small sample. Report the paired counts and uncertainty without claiming statistical significance.

**Retain conventional refinement** on a clear loss. Record an inconclusive result for identical paths, ties, smaller or mixed effects, unstable judgments, missing comparisons or unequal conditions. In that event keep conventional refinement and state what new evidence would justify another trial. A method decision alone authorizes no product change.
