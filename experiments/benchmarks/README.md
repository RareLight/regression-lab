# Refinement benchmarks v1

Use these small offline tasks to check whether a proposed experiment can distinguish strategies before spending a model call. All examples and answers here are public development controls. They cannot establish a winner on fresh problems.

From the repository root with Regression Lab 1.0.0 installed, run both checks.

```sh
python -m unittest discover -s experiments/benchmarks -v
python experiments/benchmarks/v1.py
```

The [fixtures](v1.py) use the standard library and the released Python interface. The [tests](test_v1.py) check independent expectations, including the complete eligible space for the cache problem. The script reports diagnostics and replays temporary histories. No network, authentication or application data are needed. Pin the repository revision with v1, including the Parcel input file. Give changed tasks or scoring rules a new version before comparing results.

## What each task can tell us

| Task and permitted change | Conventional solution and hard requirements | Smallest useful improvement and evidence against search |
| --- | --- | --- |
| Parcel. Choose numeric or string comparison and strict or inclusive rejection. | Parse whole grams, then compare strictly above 50,000. Preserve padding equivalence and both neighbors. The [four literal cases](../../examples/parcel/evaluations/suite.json) define the answers. | Correct one additional miss without losing a pass. Only full correctness qualifies. Two independent repairs solve everything, so stop there. |
| Capacity. Add or remove one cached item per change. | Enumerate all eight subsets. A, B and C occupy 6, 3 and 3 units. Reject anything above six, regardless of hits. Only membership and storage vary. The simulation does not fetch records. | One more hit per 16 requests at equal storage, or one less storage unit with equal hits. Report trade-offs separately. A local optimum can frustrate single-step improvement. If enumeration is cheaper, use it. |
| Shift. Reuse the same index on two workloads. | Evaluate exact hit counts independently for each workload and compare aggregate hits at equal weight. Apply the same storage veto. | One additional hit on the second workload without losing a hit on the first. A win on only one trace is a trade-off. A specialist may justify keeping another parent, but cannot claim a general gain. |
| Timing. Choose between two equivalent implementations with different startup costs. | Measure both on all five paired observations. No change to output is allowed. Use lower median work and report the cold start separately. | At least one simulated unit less median work. If a repeat reverses the first ranking, improve measurement before revising the program. |
| Triage. Vary the threshold, waiver and missing-ID precedence. | Require HOLD for an absent ID. With a supplied ID, flag at four hours or more unless waived. Use the five literal labels and retain the unknown status of explicit blank or null IDs. | Remove one error without a new miss. All specified answers must be correct. A threshold-only shortcut fails at equality with a waiver. A direct rule meeting every case ends this task. |
| Handoff. Preserve or lose the exemption, or keep a stale comparison after an update. | Carry the original exception past an unrelated request and make the boundary inclusive. Compare the final two actions to an independent JSON key. Require all four turns. | One more complete passing conversation. Early replies cannot compensate for a wrong final action. A direct state update that handles both records is sufficient. |

## Checks on the problem structure

- **Separable changes.** Turning on numeric interpretation alone fixes the padded example. Changing only the operator fixes equality. The four configurations have 2, 1, 1 and 0 errors. This reuses [Parcel](../../examples/parcel/EXPERIMENT.md) and complements the [shared first edit](../../docs/archive/REFINEMENT.md#a-shared-first-edit).
- **Interactions and alternative parents.** Bit values 1, 2 and 4 select A, B and C. The first workload requests them 7, 5 and 4 times. From A alone, removal loses all hits and either addition is infeasible. B and C together yield nine hits. The storage versus hits frontier contains the empty cache, B, and B plus C. The second workload requests A, B and C 10, 3 and 3 times. A wins there. On both traces together an aggregate rule prefers A, 17 hits to 15. A per-trace rule can revisit B plus C when that parent has fewer prior attempts. This contrast tests the opportunity to diverge. It does not run an optimization campaign.
- **Noise.** The first implementation has a six-unit cold-start penalty on top of eight units. The second costs ten units. Both experience the same fixed load sequence. The first pair favors the second implementation, 14 to 10. The medians favor the first, 8 to 10. This is controlled variation, with no claim about hardware timings. Use the [catalog pilot](../catalog/README.md) for a real timing example.
- **Adversarial controls.** Reorder fields, toggle only the waiver, then remove the ID. Require the answers to stay fixed, reverse, then become HOLD respectively. The handoff accepts a reordered correct object and rejects stale behavior, a lost exception and duplicate keys. An always-pass, always-fail or unresolved grader cannot pass calibration.
- **Delayed effects.** This narrower version of the [retention handoff](https://github.com/RareLight/plugin-marketplace/blob/030fb362f67b979c57d39942b0607c1f3e7d0c81/evaluations/selection.md) has two faulty implementations with three correct early replies. Count each complete conversation once. The test pauses after two calls, rejects replay of partial evidence and resumption under a different candidate, finishes with two further calls, compares against a fresh history and replays all four. Keep [the existing replay tests](../../tests/test_replay.py) for checkpoint corruption and changed grading.

The subsequent [test ordering comparison](../../docs/archive/ORDERING.md) uses a separate scheduling problem and keeps these v1 cases as development controls.

## Before a strategy comparison

1. **Development** includes every published case here, earlier studies and their derivatives. Use the [experiment record](../../docs/EXPERIMENT_RECORD.md#optional-search-controls) to freeze the legal changes, score directions, limits, cost, uncertainty and actual decision threshold.
2. **Fixed selection** requires separate workload families chosen before proposals. Group shared generators, near-duplicates, paraphrases, different seeds, permutations and repeated turns by the underlying mechanism. Compare normalized fixtures and inspect solution overlap. Keep graded input, answers and reviewer keys away from the proposer.
3. **Permanent protections** include hard limits, valid neighbors, known regressions, grading controls and the complete-conversation rule. Veto a violation before ranking. Never count a rerun of a protection as independent confirmation.
4. **Confirmation** belongs to an independent owner or isolated process. Privately record family assignments, revisions, content digests and access history before starting. Freeze finalists before opening fresh cases. Replace exposed or compromised families. Reserve different families again for any prospective method-selection test. If independent families are unavailable, report that limitation and stop.

Version 1 establishes development checks only. No selection or confirmation workload has been used. An unexercised branch, a tie, a faulty key or missing observations cannot support an optimizer recommendation.
