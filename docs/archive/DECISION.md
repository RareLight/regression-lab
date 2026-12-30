# Can we predict when search will pay off?

**Keep the choice manual.** The rule saved evaluations against routine search and found one worthwhile improvement. Two of its three searches did too little or made things worse. Twice a direct change looked good on selection and breached a cost limit on fresh data. Keep a separate transfer check even when the first repair looks decisive.

## Prediction before search

The [test ordering study](ORDERING.md) supplied the starting hypothesis. A direct solution improved both selection workloads and reached the same finalist as the two search policies. We used those two workloads to set the rule. We reserved the two unopened detector graphs for the test and added a separate batching problem and two model tasks.

1. **Abstain** if the requirement, grading, stability or complete outcome is uncertain. Finish a delayed workflow before scoring it. Investigate noise or disagreement first.
2. **Stop** on a complete correct result. Otherwise try a direct repair. Charge both probes to the method that uses them. A numerical repair qualifies at 5% lower total work with no more than 10% extra in either group. An exact task requires all answers correct.
3. **Search locally** if the repair still misses and there is budget after reserving confirmation. Consider retaining alternatives only when interacting changes produce opposite gains in the two groups, both choices respect protections and there is room to try both. Without budget keep the best safe conventional option.
4. **Confirm separately.** Compare each locked choice to the original on new data. Reject a new protected failure, lost correct answer or over 10% extra work in either numerical group. Do not count a gain below 5% over conventional work, or fewer than one additional correct answer on an exact task.

The [frozen example](../../experiments/benchmarks/decision.py) uses only the two measured groups and pre-existing flags. Recurrent failures and unsuccessful prior repairs motivate investigation. They supply no bonus points. A prediction chooses how to spend the remaining budget. It cannot authorize adoption. The owner can decline search or revert to the original at any point.

## Design and accounting

For each problem, compare conventional work (original and direct), the rule, and routine local search. A fourth arm that retains branches checks for missed alternatives. All get the same ceiling and a separate confirmation reserve. Scores are shared only for identical work. Report each path's nominal spend even where outputs coincide. Freeze choices before opening fresh workloads. Select the lowest eligible total with earlier attempts winning ties. Keep the original when no eligible change improves it.

For numeric tasks allow 24 assessments plus one confirmation. A search starts with both probes, then tries 22 legal swaps or single-parameter changes. Local expands the best eligible choice. Retention expands the least tried nondominated choice. Seed 64 is primary. Seeds 65–71 check sensitivity without changing the primary result. These are repeated measurements on the same workloads.

- **Order.** Seven checks, the required gate and elapsed cost through the first failure are unchanged. Direct uses up to 28 marginal coverage counts. One decision covers both remaining graphs. They were never scored in Stage 34C.
- **Batching.** Send 96 records in order. A submission costs six units plus its length. Retry a failing batch in smaller groups and a failing group as individual records. Preserve each valid record exactly once and quarantine every bad one in order. The original uses batches of eight and individual retries. Direct estimates the error rate from the selection data, assumes independent failures and compares 32 predicted batch costs with individual retries. Search varies both sizes. The four error patterns share one domain.

## Numeric outcomes

Lower work is better. Each total covers two fresh groups. A veto retains the original even if the aggregate looks acceptable. The final column counts useful gains over conventional work in eight matched seeds, including the primary seed.

| Workload | Rule choice | Original | Conventional | Rule | Routine local | Retain | Useful rule gains |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Check order | Direct | 76 | 81 veto | 81 veto | 81 veto | 81 veto | 0/8 |
| Sparse errors | Local | 616 | 605 | 571 | 571 | 571 | 7/8 |
| Clustered errors | Local | 616 | 616 | 624 | 624 | 624 | 0/8 |
| Uneven error rates | Local | 1,232 | 1,232 | 1,228 | 1,228 | 1,323 veto | 0/8 |
| Regular errors | Direct | 840 | 954 veto | 954 veto | 1,062 veto | 1,062 veto | 0/8 |

The sparse case saved 34 units over direct engineering (5.6%) and 45 over the original. Local search cost 22 extra assessments. The clustered case lost eight units and the uneven case saved just four. Three of eight clustered choices and seven of eight uneven choices exceeded the transfer limit across seeds. In ordering one group improved from 40 to 30 while the other rose from 36 to 51. On regular errors one group rose from 280 to 393 after the error pattern changed. Both failures would have escaped a selection-only check.

Across five primary decisions the rule spent 81 assessments including confirmation, conventional work 15 and routine search 125. The rule saved 44 versus routine search and spent 66 more than conventional. It missed no useful local or retained result on these five decisions. The two routine searches the rule avoided produced no eligible gain. No measured decision invoked retention, so its activation condition remains untested outside the controls.

Including stability runs and the diagnostic arm, the harness executed 1,770 selection assessments and 165 fresh assessments. The ten original and direct probes were reused across seeds. All 80 search histories replayed. An independent calculation agreed on all 497 batch configurations across 16 streams and on 62,622 small exhaustive cases. Output checks found no lost, reordered or duplicated records. Work units, assessments and actual elapsed time are separate quantities.

## Prompt transfer

Two new synthetic tasks exercised a changing queue and a revision register with ties and deletions. Each response was a JSON array with one mandatory control and two groups of three scored answers. Two independent implementations agreed on all 28 keys before collection. The original and a direct clarification were available to conventional work. Routine local search also tried state tracking and verification reminders on the best eligible formulation. All paths had a ceiling of four selection replies plus one fresh reply. A lost correct answer disqualified a revision. Ties favored the earlier formulation.

Both gpt-6.3-astra and gpt-6.2-sol at low effort passed the original, all variations and the fresh cases on both tasks. The rule stopped after the original in all four cells. Under separate accounting the rule needed eight replies including confirmation, conventional work twelve and routine search twenty. The experiment actually used 20 ChatGPT-authenticated Codex replies with identical work shared, including four fresh replies. The runner reported 192,042 input tokens including 142,592 cached, 2,155 output tokens and about 160 summed seconds. These figures exclude a preliminary runner check.

A single observation per formulation and setting cannot establish model reliability. The fresh cases changed operation combinations under the same contracts. These results only exercise stopping on complete success. They give no evidence about recovering a failing prompt or either installed plugin.

## Decision and reopening conditions

**Do not automate selection or install an optimizer.** We required useful gains over conventional work in at least two independent domains, no new veto, no missed useful local result and fewer assessments than routine search. Only sparse batching showed a useful gain. Counting seeds, model settings or individual records as new domains would overstate the evidence.

Keep the conventional approach and the independent transfer check. Reopen the question after a recurring, independently graded miss or a material change to the workload, model or cost of evaluation. Before trying automatic activation, lock predictions on new domains where an ordinary fix has actually failed. Include a case where the objectives conflict, measure how often search makes things worse and replicate any gain independently. A successful optimizer and a reliable choice of when to invoke it need separate evidence.

## Verification

Run the [decision controls](../../experiments/benchmarks/test_decision.py) with `python -m unittest discover -s experiments/benchmarks -v`. They exercise abstention, decision timing, thresholds, conflicting objectives and the reserved budget. The example takes two complete nonnegative group counts. The caller establishes whether the evidence is usable and handles confirmation. No live calls run in CI.

The study started at `333ac68`. The frozen numeric and model plan digests begin `37699a863d83418e` and `fe3e9f9c8a3ca114`. The corresponding pre-transfer locks begin `471d3a48528ee325` and `3f4525dc27e36107`. Exact assignments, original replies and offline replay scripts stay in the private run directory. The public controls demonstrate the rule independently of those records.
