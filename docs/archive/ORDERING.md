# Does retaining branches improve test order?

**Keep the current order until a change survives fresh workloads.** Retaining alternatives changed the search path in every paired trial. It never improved the final order over a direct engineering solution. That solution minimized selection cost but took 26% more work than the starting order on the first four fresh families. The direction reversed on two more families.

## What was frozen

This is one synthetic regression scheduling problem. It tests a decision in a workflow. It cannot tell us whether an optimizer improves prompts or real test latency.

- Every order contains all seven checks exactly once, with the required check among the first three. Charge the elapsed work **including** the first failing check. A green build costs the full suite. Each family has 12 incidents. Repetitions weight incidence within a family. Lower totals are better. Work units are synthetic.
- A separate process sealed ten detector graphs before search. The two selection families model isolated failures and a chain of overlapping detectors. Other families have distinct graph structures and disjoint detector sets across families. We checked for shared sets and compared edge sizes and vertex degrees under relabeling. A common gate, costs and ordering task still link these families. No earlier Parcel, catalog or public v1 task supplies a target order.
- The unchanged order is the rollback option. The engineered order repeatedly picks the check that detects the most remaining incidents per cost, forcing the gate when due. This uses direct knowledge of the selection incidents and up to 28 marginal counts. The three searches see only the two totals for each order they request. None sees the confirmation families.
- Uniform random search samples legal orders without replacement after the common start. Local search swaps two checks of the lowest-total incumbent. Branch retention changes only the parent rule. Keep orders that no other order beats on one selection family while matching or beating the other. Keep the first on ties. Expand the least tried survivor, then the earliest. Both swap methods draw an unseen legal neighbor, with a uniform restart if exhausted. No crossover, critique or adaptive screening.
- Each search gets 24 distinct evaluations including the start. Record the first result saving at least 5% over the start with no selection family more than 10% worse. Continue to the cap for comparison. Rotate and reverse method order. Use matched seeds 0–31 and 32–63, fresh histories and no score sharing. Pick one finalist per method per group across all its attempts by total, then worst family, then lexical order. Freeze both groups before confirmation. Per-seed results measure consistency. A pooled finalist costs the whole group.
- To earn further use, require at least 5% savings over each simpler alternative in **both** rounds, no family over 10% worse than direct engineering, no protection failure and actual divergence for the branch comparison. A broken check or incomplete evidence blocks a win. The [registration](../EXPERIMENT_RECORD.md#optional-search-controls) was completed locally before proposals at base `4008309`. Its SHA-256 begins `0ed4b4a41890581b`. The frozen finalist manifest begins `1b922311decac281`.

## Selection and cost

Exhaustive scoring after the freeze found two orders at the minimum of 197 across 2,160 legal orders. The original scored 273. Direct engineering reached 197 in one scored order. The six nondominated pairs of family totals were (68, 131), (72, 125), (76, 123), (78, 121), (86, 120) and (88, 118). The lowest sum favors (72, 125). Keep other trade-offs visible if the workload mix changes.

Each entry below gives the first group followed by the repeat. Gaps are extra units above the exact selection minimum after 24 attempts. Every search trial found an acceptable improvement over the starting order.

| Search | Finalist total | Seeds at optimum out of 32 | Median gap (range) | Median attempts to first useful order |
| --- | --- | --- | --- | --- |
| Uniform random | 199 / 197 | 0 / 1 | 10 (2–22) / 14 (0–28) | 2 / 2 |
| Local swaps | 197 / 197 | 6 / 7 | 3 (0–16) / 6 (0–29) | 3 / 2.5 |
| Retain branches | 197 / 197 | 3 / 2 | 8 (0–28) / 12 (0–25) | 3 / 2.5 |

Uniform and local first differed at proposal two in every run. The two swap policies first chose different parents and orders at a median of proposal five in each group (ranges 3–19 and 3–14). Across 64 paired seeds, retaining branches beat local search 19 times, tied four times and lost 41 times. Removing retention was the only ablation needed.

Each search spent 1,536 order evaluations across the two groups. The original and direct method spent two each. Actual and nominal selection spend were both 4,612 evaluations of two families each. Of the 1,472 proposals after the starts per search, 1,269 random, 1,069 local and 1,115 retained proposals failed to improve the best total so far. Respectively 401, 123 and 144 were worse than the original. Local and retained proposals were worse than their own parents 937 and 878 times. No swap restart, illegal order or within-trial duplicate occurred. Legality and uniqueness were enforced before scoring. Confirmation cost 30 additional single-family evaluations. Enumeration and verification were separate from search.

## Frozen orders on unseen workloads

Each cell is the work for all incidents in that family. The last column is the best possible order for that family alone, known only after the freeze.

| Family | Original | Direct | Random | Local | Retain | Family minimum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared pair | 36 | 54 | 65 | 54 | 54 | 36 |
| Cyclic overlaps | 61 | 64 | 44 | 64 | 64 | 42 |
| Common hub | 60 | 98 | 44 | 98 | 98 | 24 |
| Balanced partitions | 50 | 45 | 37 | 45 | 45 | 35 |
| **First four** | **207** | **261** | **190** | **261** | **261** | |
| Separate clusters | 48 | 42 | 42 | 42 | 42 | 42 |
| Broad overlap | 46 | 36 | 36 | 36 | 36 | 28 |
| **Repeat on two more** | **94** | **78** | **78** | **78** | **78** | |

The direct, local and retained orders were identical within each group. Against the original they lost 54 units on the first four. Omitting any one family leaves a loss of 16–59. The repeat saves 16, with 6–10 saved if either family is omitted. The random finalist saved 17 against the original on the first four. Leaving one out gives 0–46 saved. Its shared-pair cost exceeded the direct method by 20%, breaching the family limit, and its advantage over direct disappeared on repeat.

**No strategy passed the adoption rule.** A new group of seeds and new families changed together on repeat. This cannot separate their effects for the random arm. Two groups on one task give descriptive paired differences only. Neither 64 seeds nor repeated incidents supply independent task replications. Keep the remaining two families unopened for prospective testing. Require a new independent problem before extending the conclusion.

## Verification and reproduction

Two deterministic checks graded anonymous claims in different orders, one by first completion time and one by charging all incidents still active at each check. Both distinguished a valid score from a one-unit error and rejected a late gate. Both accepted all 30 actual claims and rejected all 30 one-unit undercounts. These were arithmetic checks with preserved first verdicts. There were no human or model ratings. All legal orders on the eight opened families agreed across the scoring implementations.

An independent replay caught a representation bug. Equal score pairs read as JSON lists could survive twice when compared with tuples. The original optimizer received tuples. After normalizing the duplicate check, list and tuple replays reproduced every original proposal, cost, parent and finalist. The new [test](../../experiments/benchmarks/test_ordering.py) protects that tie rule.

Run the public smoke example and controls from the repository root with Python 3.10 or later.

```sh
python experiments/benchmarks/ordering.py
python -m unittest discover -s experiments/benchmarks -v
```

The [example](../../experiments/benchmarks/ordering.py) contains the policies and a separate small demonstration. Exact incident assignments, mappings, first claims, hashes and replay scripts stay in the owner's private study directory. The public controls cannot reproduce private totals by themselves. No framework API, CI network requirement or plugin behavior changed.
