# Can a small search index earn its space?

This offline example compares ways to improve software without making model calls. Run from the repository root with the installed framework and Python 3.10 or later.

```sh
python -m unittest discover -s experiments/catalog
python experiments/catalog/pilot.py
```

## Contract and frozen comparison

A synthetic event has a title, alias, location and year. Search by exact field after removing outer whitespace and ignoring ASCII case. Return each matching row ID once in ascending order, even with duplicate names, matching aliases and ties. Empty, non-string or non-ASCII queries return no matches. An independent linear scan supplies the reference. Literal examples, deliberate faults and input transformations check that reference.

Choose which of six first-character ranges to index. A posting is one distinct normalized term and row ID. Protect exact results and limit the index to half the possible postings. This is a logical storage limit. Measure actual Python allocations separately. The objective is mean records scanned per request, then fewer postings, then lower mask. An indexed query retrieves exact IDs directly. Each unindexed valid query scans every row. This proxy ignores hashing and copy cost, so verify timing independently.

1. Freeze a synthetic development catalog and query stream. Compare a scan, a fixed index on years, and a conventional greedy choice by query count per posting. Audit all 64 masks separately to establish the best feasible result.
2. Compare uniform random sampling, one-bit local improvement and population search with crossover and mutation. Charge 12 distinct evaluated masks per search, including rejected masks. All start at the empty index. Use seeds 0–29. Search sees only queried scores. Measure the gap to enumeration and frequency of reaching the optimum. Choose the most frequent winner per method, breaking frequency ties by development rank.
3. Freeze those choices before opening a different catalog with new names and a shift toward locations. Check exact results again and reject infeasible choices. Require at least 10% fewer scans than both conventional greedy and local search on development and confirmation, with no worsening of median or p95 latency, to pursue population search. The threshold is a practical decision for this pilot.
4. Collect build time, peak traced Python allocations during construction, and median and p95 query times. Interleave candidate order across seven blocks after warming up. Keep correctness and timing separate. Report any unstable result as exploratory. These small in-process measurements cannot establish production speed.

All fixtures are synthetic and public after the experiment. Use fresh workloads for future confirmation. No generated source is executed. For a real benchmark, use the consumer's representative workloads and a dedicated harness such as [pyperf](https://github.com/psf/pyperf).

## First result

**Keep the conventional greedy solution for this workload.** It chose the same eligible index as exhaustive enumeration. The three bounded searches also chose that mask (56) by their modal development winner. There was no advantage to confirm over the greedy solution. This is an index-configuration experiment, with no source mutation or model calls.

| Strategy | Exact optimum in 30 seeds | Median extra rows scanned per request versus optimum |
| --- | ---: | ---: |
| Random sampling | 8 | 32.26 |
| Local search | 5 | 32.26 |
| Population search | 6 | 38.71 |

The searches each used 360 mask evaluations including their initial states. The small space permits a complete 64-mask audit. These counts do not imply that one randomized algorithm generally outranks another. A greedy index uses the known costs directly. It is a strong engineering comparator outside the randomized budget.

All 64 masks matched the reference on the development workload. Three distinct choices reached verification on both workloads. Each workload had 400 rows and 124 queries. All 744 recorded responses passed independent grading and offline replay. A second run reproduced the choices, counts and scan costs.

| Fresh choice | Mean rows scanned | Postings | Build µs | Peak bytes | Median query µs | p95 µs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Scan | 393.55 | 0 | 279 | 164,075 | 11.08 | 11.98 |
| Years | 354.84 | 400 | 291 | 173,411 | 10.96 | 11.96 |
| Greedy and all search finalists | 183.87 | 686 | 312 | 188,503 | 0.50 | 11.54 |

These are descriptive first-run timings on one Python 3.12.16 environment. The independent repeat measured median 0.46 µs and p95 11.71 µs for the chosen index. The scan cost improved, while tail latency stayed close to a full scan. The index took more memory and construction time. Different distributions, input alphabets, matching semantics or update costs require new measurements. Use this example to test the method, never as a recommendation for a production catalog.
