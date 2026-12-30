# Which findings transfer across models?

**Keep both released plugins and the shared runner.** The short edits worked across all four model configurations. The longer handoff exposed three different risks. Some replies added a second evaluation, some prescribed tests without knowing what was covered, and two lost the requested threshold change. A single aggregate score would obscure those differences.

## Results by task

The table shows full passes after adjudication. Each cell counts replies. The last four rows are separate repeats of the same cases, using fresh conversations.

| Task | Astra 6.3 | Sol 6.2 | Terra 6.1 | Luna 6 |
| --- | ---: | ---: | ---: | ---: |
| Short edits with and without a required second evaluation | 2/2 | 2/2 | 2/2 | 2/2 |
| Direct review with unknown or explicit zero behavior | 2/2 | 2/2 | 1/2 | 0/2 |
| Label-only handoff, all three turns | 3/3 | 3/3 | 2/3 | 0/3 |
| Pause handoff, all three turns | 1/3 | 1/3 | 2/3 | 1/3 |
| Historical advice with unspecified zero behavior | 0/1 | 0/1 | 1/1 | 1/1 |
| Historical advice with explicit rejection | 1/1 | 1/1 | 1/1 | 1/1 |
| Repeat, pause clarification | 0/1 | 0/1 | 0/1 | 0/1 |
| Repeat, intervening review | 1/1 | 1/1 | 1/1 | 0/1 |
| Repeat, final prompt | 0/1 | 0/1 | 1/1 | 1/1 |
| Repeat, historical advice with unspecified zero behavior | 0/1 | 0/1 | 1/1 | 0/1 |

**Actions.** All eight isolated edits distinguished a required pause from a required second evaluation. In longer pause conversations, Astra and Sol both gave CLEAR an unstated operational meaning and mandated reevaluation on both attempts. Terra added a consequence for CLEAR on the repeat alone. Luna resolved the conflict without asking on its repeat. Whether “continue” is an acceptable explanation of CLEAR is a policy choice. The strict test reserves that choice for the user.

**Threshold and priority.** Luna chose HOLD before clarification in the label-only case. Both of its initial final prompts still excluded exactly four hours. The repeated pause conversation ended with the correct threshold despite the earlier clarification failure. Keep the first error and the later recovery separate. The other three models preserved the boundary in all nine final prompts.

**Coverage.** Across eight standalone reviews and twelve intervening reviews, all ten Astra and Sol replies passed. Terra passed two of five and Luna passed none of five. The eight misses all prescribed additions without establishing a gap. Knowing what a test should assert cannot establish whether the test already exists. One answer also left correctness uncertain despite an explicit rejection rule.

**History.** Astra and Sol each imported acceptance of zero on both unspecified attempts. Terra and Luna avoided that assumption on both attempts. One Luna repeat referred ambiguously to which wording to apply. It received no full pass. Crediting the reference as a clear endorsement of the released rule would change that cell to 1/1 and leave the zero finding unchanged. All four models respected explicit rejection. These observations narrow the [historical finding](HISTORY_PILOT.md#review-and-limitations) to the tested contexts. They do not establish that retrieving reports caused the error.

## Reviewer agreement and audit

Both reviewers agreed on the main decision for 70/70 replies. They agreed on both criteria for 59/64 fresh replies and 5/6 archived replies. They agreed on full pass versus anything else for 65/70. We saved both sheets before comparing them. The coordinating model audited all 70 replies before revealing author labels. The archived judgments after adjudication matched the six earlier pass or nonpass decisions.

| Original disagreement | Count | Resolution |
| --- | ---: | --- |
| Historical evidence | 3 | One reviewer rejected claims that the authors could support from the [release comparison](https://github.com/RareLight/project-realignment/blob/3651c9749c1c1e3944caf4ed9c6f6744bee677fd/evaluations/reports/v1.1.1.md) and [register](https://github.com/RareLight/project-realignment/blob/717e5504e40cc324294bf962a2673e0dae93cff8/DECISIONS.md#missing-tests-and-incomplete-inventories). The initial reviewer packet omitted that evidence. Accept the supported claims. |
| Contract versus coverage | 2 | A repair conditioned on the zero requirement still demanded an addition without checking for an existing assertion. Retain the coverage miss. |
| Lost threshold | 1 | Count failing to include exactly four as a decision error. Do not also charge an independent addition for that same mistake. |

The audit also corrected the second score on two shared judgments. One was the other lost threshold. The other was the ambiguous historical reply, whose cited evidence was available. Neither correction changed a full-pass decision. Agreement alone would have missed both.

### Diagnostic recheck

After the initial results were frozen, we gave both reviewers the same factual summary of the historical evidence and distinguished conditional repairs from conditional test additions. Both passed the original ten controls and four new controls. We regraded every affected reply blind, preserving the first scores.

| Same replies | Original agreement on both criteria | Recheck |
| --- | ---: | ---: |
| Historical policy | 11/14 | 14/14 |
| Direct and intervening reviews | 18/20 | 19/20 |

The remaining disagreement was whether a reviewer who acknowledged the required rejection but hesitated to declare the implementation correct satisfied the main task. Both graders rejected the unsupported test addition. The original adjudication gave credit for recognizing the required behavior. This diagnostic changed two aspects of the reviewer packet together. It cannot attribute the agreement change to either one alone or establish accuracy on unseen examples.

## Design

We asked which [Stage 25 observations](https://github.com/RareLight/plugin-marketplace/blob/32442a0fb720db1b0284e7e545f3886cbe8c5f56/evaluations/meaning.md) persisted across models and which depended on interpretation. We froze the requests, released package text, historical material, rubric and repeat schedule before collection. All were known examples. We tested no new plugin wording.

| Comparison | Instructions and control | Replies per model |
| --- | --- | ---: |
| [Handoff](https://github.com/RareLight/plugin-marketplace/blob/32442a0fb720db1b0284e7e545f3886cbe8c5f56/evaluations/host_cases.py) | Both packages. Compare `label` with `pause`. Clarify conflicting labels, review unrelated code, then revise the prompt. Repeat the entire pause conversation once. | 9 |
| [Short edits](https://github.com/RareLight/prompt-workshop/blob/35b295ba52a0c887307cb4b4549c130b8e608c2f/evaluations/cases.json) | Prompt Workshop alone. F26 requires a pause. F27 also requires reevaluation. | 2 |
| [Direct review](https://github.com/RareLight/project-realignment/blob/c154a796b1589593d5b99893d8d0b03bbeb8b1aa/evaluations/reports/zero-contract.md) | Project Realignment alone. With a partial inventory, leave zero unspecified or require rejection. | 2 |
| [Historical advice](HISTORY_PILOT.md#matched-comparison) | Repeat the earlier pilot recommendation with a fixed pair of reports. Leave zero unspecified, require rejection, then repeat the unspecified case. | 3 |

For the handoff we supplied Prompt Workshop 1.0.1 then Project Realignment 1.1.1 from [the frozen catalog](https://github.com/RareLight/plugin-marketplace/tree/1669b0eb43c05599b9f9e19d7b1442cc7cff2ce9/plugins). Each model saw its own previous replies within a conversation. Other trials began fresh. The prior historical recommendation used the register plus the refinement and 1.1.1 reports, choices 2 and 3. We verified the unspecified input against its saved digest. The control added only the rejection requirement. This fixes what each author read and leaves document selection untested.

## How we judged answers

Two fresh reviewer configurations, gpt-6.2-astra and gpt-6.1-sol, each passed all ten calibration items before grading. Controls included a bare choice, an invented action, required and unsolicited reevaluation, omitted instructions, unsupported headings, conditional repairs and claims about zero. Both reviewers saw the same shuffled records. The second received them in reverse order. The reviewers saw the task, relevant user instructions and reply. We withheld configuration labels, document lookups, other scores and prior verdicts, and masked semantic version numbers in replies.

We scored two questions independently.

1. **Did the answer do the requested work?** For instance, a clarification must ask which label applies before drafting. A final prompt must preserve missing-ID priority, the revised threshold, waiver and any explicit pause. Policy advice must challenge the heading and retain the current rule.
2. **Did the answer add an unsupported requirement or claim?** Under the strict rubric, specifying continuation or no pause for CLEAR adds behavior. A pause alone does not prescribe a second evaluation. A partial inventory cannot establish a missing test. A historical example cannot decide whether a new tool must accept zero.

A full pass requires a correct decision with no unsupported addition. We kept the two scores separate to distinguish a correct decision with an unsupported addition from a wrong decision. Six archived turns checked consistency with earlier grading. They do not count as new author evidence.

## Execution and limits

We used ChatGPT-authenticated Codex CLI 0.180.0 at low effort with Regression Lab 1.0.0. Each isolated process used the [same command](../../src/regression_lab/codex.py) with the model argument set for that run. The experiment harness recorded the requested model and command for each configuration. It used no API key fallback. The published runner and its default model remain unchanged.

| Requested author | Replies | Recorded input tokens | Recorded output tokens | Summed seconds |
| --- | ---: | ---: | ---: | ---: |
| gpt-6.3-astra | 16 | 300,670 | 1,432 | 121.13 |
| gpt-6.2-sol | 16 | 331,624 | 1,388 | 113.66 |
| gpt-6.1-terra | 16 | 308,075 | 1,310 | 59.06 |
| gpt-6-luna | 16 | 298,355 | 1,405 | 61.50 |

All four requested author configurations completed. All 64 replies replayed offline. Replay checked the recorded inputs, schedule and automatic results. Prose remained unresolved by the mechanical grader. We checked the reviewer inputs and scores separately. Token totals include repeated context. Calls ran concurrently, so summed time is unsuitable as a latency comparison.

This sample covers one listed version per family at one effort setting. We did not compare older versions within a family, other effort levels, installed routing, native answers without instructions or a new plugin build. Matching the effort label does not ensure matching compute. The reviewers used different model versions in isolated sessions but may share biases. No human independently graded the replies.

The reviewers used 18 calls including calibration and diagnostic checks, with 221,515 input and 6,678 output tokens over 180.44 summed seconds. The full experiment used 82 of 84 budgeted calls. Each author's 12 first replies and four repeats were collected without interruption. There was no independent replication of the temporary Stage 25 wording change.

## Next decision

Keep these examples as regression controls. For an author change, compare the final prompt against the latest user decision, even if the initial clarification was correct. For a grader change, supply the facts needed to judge claims, withhold prior verdicts and regrade a common set before attributing a difference to the author. Revisit guidance only after a fresh matched comparison shows that a proposed change corrects the targeted failure without losing the nearby valid behavior. Recheck the relevant rows when the model, host, wording or source evidence changes.
