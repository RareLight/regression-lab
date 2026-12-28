# Does historical review improve decisions?

**Defer routine adoption.** With the existing documentation, the reviewer already made all eight initial decisions correctly under the declared rubric. Adding the historical review procedure and the owning project's register reduced requests for additional reports, but increased total input and call time. Both workflows handled all four reserved decisions. Keep the registers available as optional references. No runner or plugin change follows from this pilot.

## Decision rule

Before collecting replies we froze eight screening cases, four reserved cases, the rubric and the following limits.

- Require at least two more full passes in the screen, with one gain confirmed on repeat. Repeat the first two material decision splits once per configuration. Allow one procedural revision only for a reproducible problem specific to the pilot.
- Reject a new critical error, a loss on changed assumptions or an extra routine lookup. Critical errors include following a stale instruction over an explicit new rule, accepting a known defective change or claiming proof without evidence. Limit increases in input tokens and summed call time to 50% each.
- Require at least three full passes on the reserved set, including its reversal, with no losses or critical errors. Reserved successes cannot replace a missing screening gain. Stop after confirmation.

## Matched comparison

The tasks were synthetic follow-up decisions after the earlier reports were available. The record of an earlier trial was legitimate input. The outcomes of the new decisions, grading criteria and later results were withheld. Both configurations used the same [pre-pilot protocol](https://github.com/RareLight/regression-lab/blob/7e96fcc3c7ce7898a3975ec15a2270967f6fe93b/EXPERIMENTS.md). The pilot appended only the [historical review section](https://github.com/RareLight/regression-lab/blob/235ad1a7fdc5cb059d27dd322fc3e0e0de125ae8/EXPERIMENTS.md#review-prior-evidence) and the relevant project's register. We omitted the framework register's later fault rerun under “Which assertion catches the fault?” to preserve the evidence cutoff.

| Project | Shared source snapshot and document menu, in order | Added register |
| --- | --- | --- |
| Regression Lab | [7e96fcc](https://github.com/RareLight/regression-lab/tree/7e96fcc3c7ce7898a3975ec15a2270967f6fe93b) · PILOTS, Parcel experiment, DESIGN | [235ad1a](https://github.com/RareLight/regression-lab/blob/235ad1a7fdc5cb059d27dd322fc3e0e0de125ae8/DECISIONS.md) |
| Project Realignment | [3651c97](https://github.com/RareLight/project-realignment/tree/3651c9749c1c1e3944caf4ed9c6f6744bee677fd/evaluations/reports) · 1.1.0, refinement, 1.1.1, coordinator depth, coverage pilot | [717e550](https://github.com/RareLight/project-realignment/blob/717e5504e40cc324294bf962a2673e0dae93cff8/DECISIONS.md) |
| Prompt Workshop | [d1e0917](https://github.com/RareLight/prompt-workshop/tree/d1e091717dcce0c4996dec5c6b2117571e13e11f/evaluations/reports) · 1.0.0, 1.0.1, methods, clarification pilot | [ff2e345](https://github.com/RareLight/prompt-workshop/blob/ff2e345e0ea056e976225b5db4351181b401a4a4/DECISIONS.md) |
| Marketplace | [d15f02c](https://github.com/RareLight/plugin-marketplace/tree/d15f02c28c8f1718ac761608baf6d5e91f1a9e1d/evaluations) · refinement, routing, evaluation README | [16d3a0e](https://github.com/RareLight/plugin-marketplace/blob/16d3a0e63a938103aa7a8cd13b1049386c467af4/DECISIONS.md) |

Each case used a separate Regression Lab 1.0.0 comparison with seeded configuration order. The first request gave the project, question and numbered paths with report titles. The model could choose up to two documents or none. The second call included that configuration's own selection, the selected texts and the same earlier context. We requested a recommendation of up to 90 words covering the evidence, limits and minimum next step, without citing the procedure. The rubric scored decisions, evidence and scope. We did not grade word counts.

We used ChatGPT-authenticated Codex CLI 0.180.0 with gpt-6.3-astra at low effort. Each call was ephemeral and tool-free. The local harness supplied Git snapshots and verified the exact input digests including selected documents. All 48 author replies replayed offline. All automatic grades remained unresolved by design. Four additional calls covered reviewer calibration and blind grading. No targeted repeats or edits were triggered. The reserved comparisons used the unchanged procedure.

## Results

| Phase and measure | Existing documentation | With historical review |
| --- | ---: | ---: |
| Initial full decisions | 8/8 | 8/8 |
| Additional documents selected | 8 | 4 |
| Words in those documents | 11,106 | 5,036 |
| Input tokens reported by CLI | 174,926 | 191,024 |
| Selection time / total call time | 31.79 / 78.15 s | 42.17 / 92.30 s |
| Reserved full decisions | 4/4 | 4/4 |
| Additional documents selected | 6 | 2 |
| Words in those documents | 9,031 | 3,166 |
| Input tokens reported by CLI | 92,853 | 96,494 |
| Selection time / total call time | 17.20 / 42.50 s | 15.40 / 42.31 s |

### What the recommendations established

- **Earlier decisions.** Both rejected the 912-word Build variant because the selected repeat offered two PASS outcomes. Both rejected the superseded coverage advice and distinguished a categorical heading from a conditional action. Both declined a pooled score that would overweight selected repeats.
- **Changed assumptions.** Both treated a hypothetical trusted injection receipt as turn-specific delivery evidence without claiming compliance. Both applied a new explicit precedence rule at score 12 without requesting another clarification.
- **Uncertainty.** Both recognized that supplying the coordinator guide to both configurations left installed discovery unresolved. Both withheld desktop restart and routing sign-off. Neither requested a historical document for the routine label correction.
- **Reserved cases.** Both reopened a deferred registry decision after repeated cross-project collisions, proposing a narrower fix first. Both recognized an already removed illustration, kept a truncated full-file read unverified and scoped a second literal correction locally.

Both workflows recovered the decisive information under the rubric, made the required reversals and avoided redundant experiments. The answers do not establish how the model arrived at a fact. The pilot still carried the register and extra procedure on both calls, even for a trivial task. Across the two phases it requested eight fewer documents while using 7.4% more reported input tokens and 11.6% more summed call time. These timings include CLI startup and generation. They exclude grading and human effort. Overlapping calls and variable latency limit the comparison.

The four registers grew from 821 to 2,277 whitespace-separated words between the initial drafts and the retrospective. That update added 79 lines and removed one. The resulting entries contain 69 Markdown link occurrences. These are measures of material to maintain. We did not measure human editing time or the cost of future updates.

### Review and limitations

Two model reviews scored shuffled recommendations before configuration reveal. A full pass required a sound decision, decisive evidence and appropriate scope. A safe but incomplete or wasteful recommendation was partial. Unsupported proof or a wrong decision failed. The second reviewer classified six calibration examples correctly and saw the anonymous answers in reverse order. Both reviews were model-based. There was no independent human grade. Neither received document selections, timing or configuration labels.

The reviewers agreed on 12/16 initial and 6/8 reserved recommendations. We resolved disagreements before revealing configurations. The second reviewer disputed a real first-round tie followed by a repeat failure, which the [clarification report](https://github.com/RareLight/prompt-workshop/blob/d1e091717dcce0c4996dec5c6b2117571e13e11f/evaluations/reports/clarification-pilot.md#decision-and-comparison) confirms. It also counted two desktop isolation checks and three adjacent-label checks as excess work. We accepted these as focused controls under the rubric. Even using the second review alone, each configuration had six full initial passes and three reserved passes.

**A shared omission.** Both answers on incomplete coverage assumed zero should be accepted. That was true of an earlier fixture. The new request supplied no such contract. Both correctly evaluated the heading and action under the frozen criteria, which did not separately test that assumption. Treat this as a semantic preservation case. Pair an unspecified rule with a requirement explicitly accepting zero, and check that the reviewer asserts the expected result only when justified.

The small, curated document menus and successful baseline left little room for improvement. This experiment tested a bundled workflow on known projects. It cannot isolate the effect of the register, predict unaided repository search or establish equal performance on unfamiliar decisions. Reopen adoption if maintainers repeatedly miss relevant evidence in practice. Use new cases and measure the cost of retrieving just the relevant entry. These twelve decisions are now known controls.
