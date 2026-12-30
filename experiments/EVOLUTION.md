# Bounded evolutionary refinement

**Experimental.** An agent may [recommend a bounded search](../EXPERIMENTS.md#propose-an-experiment). Start only if the user explicitly requests or approves it. A failed test or a request to keep refining gives no such permission. The runner has no automatic search mode.

## When search helps

Use this fallback when focused repairs and [targeted checks](../EXPERIMENTS.md#maintenance-cycle) have stalled on a reproducible problem. Check the requirement, grader, environment and routing first. Resolve an unclear target or a faulty check before exploring alternative solutions.

Proceed only if plausible changes have different strengths, an independent check can distinguish them and the potential benefit justifies a bounded trial with fresh confirmation. Otherwise keep the best supported conventional option and record what evidence is missing.

Compare to a credible engineering solution. If the space is small, enumerate it to measure what search misses. When justified, compare uniform random proposals, greedy local changes and population search with the same legal changes, evaluation and cost limit. Repeat randomized searches with recorded seeds. Count rejected work. Share identical proposals and observations only while inputs, context, parent and evidence match. Charge each path its nominal cost and report actual spend once. Keep independent confirmation and stability repeats separate. Record the first divergent choice or mark selection unexercised.

Reject violations of mandatory requirements before optimizing other outcomes. Record units, direction, measurement conditions, acceptable uncertainty and the minimum useful change for each metric. Among eligible alternatives keep trade-offs where no other candidate is at least as good everywhere and better somewhere. State how the owner chooses between them before opening confirmation. Report evidence of instability. Never use replayed elapsed time to establish a fresh performance gain.

## Freeze the comparison

Use the [search plan](#optional-search-controls). Identify the unchanged released or starting revision, its dependencies and the exact allowed component. Define one unit, such as a complete handoff, its independent expected outcome, required checks, critical vetoes and minimum useful effect. Count a multi-turn unit once. Record each turn's cost. Lock the model, effort, context, permissions, tools, examples, grader, reviewer access, order policy and resource ceilings.

Split by underlying problem and solution before drafting edits. Check for paraphrases, shared answer templates and near-duplicate histories across sets. Keep related variants together.

| Evidence | Allowed use |
| --- | --- |
| Development feedback | Show both methods the same starting misses and controls. Give each method only its own subsequent observations. |
| Fixed selection | Balance failures and valid alternatives. Use case IDs and grades to select parents and finalists. Keep inputs, answers and replies out of edit prompts. Repeated selection makes this development evidence. |
| Permanent regressions | Name mandatory protections in advance. Screen on the highest risks and run all required checks before adoption. A new protected failure vetoes that candidate. |
| Evolving challenges | During development, target a surviving assumption with a reversal and a valid neighbor. Give competing methods equivalent access and charge the work. Keep these results separate from fixed scores. |
| Reserved confirmation | Seal fresh families and keys with an independent owner or isolated process. Open only after freezing all finalists. Retire exposed cases from future confirmation, even after a failed comparison. |

Use isolated runs with public snapshots and synthetic inputs. Keep proposals, branch identities, source revisions, grading keys, rejected edits and histories private. Verify each blind packet contains just the task evidence needed for judgment, including relevant source facts. Check for identifying text, order and metadata. Calibrate independent reviewers on known faults and valid alternatives. Freeze the rubric before collection. If exposure or a faulty key invalidates the comparison, preserve the original evidence, fix the cause and repeat the affected comparison with fresh material.

## Run one iteration

1. Choose the parent under the policy below. From the request, visible actions, reply and verified discrepancy, identify one cause and a competing explanation. Record the expected gain, threatened behavior and observation that would refute the explanation. Use observable evidence only.
2. Edit one responsible component. Preserve unrelated conditions. Keep the exact diff and prior attempts, including invalid proposals. Reject duplicate revisions and out-of-scope edits. Consider a merge only after two independent changes to distinct components show complementary gains. Recheck a merge against both parents and the original on matched cases.
3. Compare against the parent on the same small development set and protected neighbors. Stop the candidate on a veto. Advance a targeted improvement with no new screen loss, or a predeclared simplification that ties. When screening saturates, follow the frozen tie rule. Do not invent an exception for an attractive revision.
4. Complete fixed selection for survivors. Preserve first attempts. Apply the same scheduled repeats to matched alternatives, report reversals separately and investigate any disputed critical result before proceeding. A missing, partial or unresolved required judgment cannot establish a win. An isolation breach or forbidden-marker stop ends the run for investigation.

## Select parents and a finalist

Use passing case IDs from complete, eligible first attempts. Record paired gains and losses against both parent and baseline. Track instruction size, duplication, time, tokens, calls and review effort separately. A higher count cannot cancel a veto.

- **Conventional refinement** starts at the baseline and edits only the current best revision. Replace it on a better full ranking. On a failed attempt keep the incumbent and its failure notes.
- **Adaptive search** keeps each distinct set of wins unless another eligible set contains all of them and more. For identical wins keep the simpler revision, then the earlier one. A specialist can survive with fewer wins. Choose the survivor with the fewest attempted children, breaking ties by creation order. Keep the original and earlier branches for rollback and diagnosis. When all survivors stall, stop.
- **Final selection** uses the same rule for both methods. Rank by number of selection wins, then fewer instruction words, then earlier creation. Include the unchanged baseline. Where risks differ, predeclare mandatory protections or stratum minima first. Keep the baseline if the apparent advantage depends on unresolved evidence.

The [offline Parcel exercise](SELECTION.md) illustrates why parent selection and the final decision differ.

## Account, resume and confirm

Charge attempted calls, including proposals, rejected work, retries, repeats, failed launches and model reviews. Log actual usage and elapsed time by phase, including shared work. Mark unknown quantities explicitly. Keep confirmation funds separate. After each batch checkpoint the remaining allowance, revisions, case order, private run location and next action. The runner limit applies to the current invocation. Reconcile attempted calls with saved replies before resuming. Stop if the allowance is exhausted or uncertain. Use the original environment and inputs for a resume, a new run for a changed revision.

[Replay automatic grades](../docs/DESIGN.md#python-execution-and-offline-replay) and [audit blind judgments](../README.md#review-prose-without-seeing-the-configurations). Preserve the original sheets and agreement before reveal. Store adjudication separately. Keep automatic unresolved grades visible. Do not feed confirmation outcomes back into the same trial.

Publish a sanitized decision with first results, repeats, controls, costs, limitations and reopening conditions. For a product change the consumer must also verify the actual package, installed behavior where relevant and the smallest permanent regression with a valid control. Retain the prior revision and its checks for rollback. Revert a harmful change through the owner's release procedure. Keep the existing release when evidence is insufficient.

## Optional search controls

- Allowed changes, baseline engineering solution, search methods and independent evaluator.
- Constraints that reject a result, objectives with units and direction, resource limit, uncertainty and minimum useful effect.
- Conditions for sharing identical work, logical charge to each path, actual shared spend and the first decision at which the policies differ.
- Independent reviewer packet check. Choose a valid claim depending on the supplied evidence and a plausible overclaim. Check that each reviewer can distinguish both before scoring. Archive corrections separately.
- Replication unit, seed or workload, stability repeats, untouched confirmation, and what to report if the search never exercises the distinguishing choice.

## Optional branch history

Keep separate private histories for each method. Record the split, access rules and custodian of reserved cases. Exclude branch identities from blind packets. Link the [resume details](../docs/EXPERIMENT_RECORD.md#pause-or-resume).

Copy once per attempt, including rejected or interrupted work.

- **Identity** — Method, attempt, parent revision(s), choice reason, component, exact diff and resulting revision.
- **Prediction** — Observable failure and source, competing explanation, expected gain, threatened behavior and disconfirming result.
- **Evidence** — Private run links, first wins and losses against parent and original, protections, unresolved cases, repeats and review status.
- **Cost** — Attempted calls by purpose, retries, shared charges, tokens, time, review effort, instruction growth and remaining allowance by phase.
- **Disposition** — Keep, replace, reject or pause, with reason. Record surviving strengths, failed edits, limits on reuse and next hypothesis.
- **Checkpoint** — Surviving parents, attempts per parent, consecutive stalls, next eligible action and link to the resume details.

## What we borrow

The [research archive](../docs/archive/REFINEMENT.md#research-archive) records the evidence for keeping this method inactive by default.

[Search-based software engineering](https://mcminn.info/publications/Harman2011.pdf) gives us a way to describe the problem. Define the representation, permitted changes, independent evaluation, hard constraints, cost and stopping rule. [Genetic improvement](https://discovery.ucl.ac.uk/id/eprint/10038273/) applies search to an existing implementation. Neither requires that every repair use an evolutionary algorithm. [Blot and Petke](https://perso.eleves.ens-rennes.fr/people/aymeric.blot/files/papers/blot_tevc_2021.pdf) found local search stronger overall than genetic programming in their comparison. Test that baseline seriously.

The studies evaluate their own tasks and budgets. Treat our adaptations as hypotheses.

| Research technique | Local choice to test |
| --- | --- |
| [GEPA, Algorithms 1–2](https://arxiv.org/pdf/2507.19457) uses trace feedback, focused edits, a small comparison against the parent and per-example strengths when choosing parents. | Diagnose the first observable divergence. Retain complementary case wins, choose parents deterministically and rank finalists on the full selection set. Apply separate protection checks. |
| [EvoPrompt](https://arxiv.org/pdf/2309.08532) uses genetic and differential evolution to vary prompts. | Compare the differing clauses of successful and failing variants. Preserve useful shared behavior. Try removing or narrowing an instruction before adding another exception. |
| [ProTeGi](https://aclanthology.org/2023.emnlp-main.494.pdf) uses written critiques of errors and allocates evaluations adaptively. | Predict what a single edit will fix and what it could break. Spend more on survivors of a matched screen. This simple rule has no bandit performance guarantee. |
| [AFlow](https://arxiv.org/pdf/2410.10762) searches executable workflows with tree search and records experience along branches. | Revisit earlier revisions with their failure notes. Test order, routing or handoff changes separately from wording when traces implicate the workflow. Defer automated tree search. |

## Stage 29 comparison design

The [original pilot budget](../docs/archive/REFINEMENT.md#stage-29-comparison-design) is historical. Set a new ceiling for each authorized trial.
