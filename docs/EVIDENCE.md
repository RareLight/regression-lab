# What changed the decision?

Use the [three-line entry](EXPERIMENT_RECORD.md#ordinary-development) in the owner's existing notes. Start with the question and expected behavior while the outcome is still unknown. Keep private reports local. Publish only a sanitized finding with permission.

## Counting and attribution

- Count one development decision with its follow-ups. A second review, retries, assertion failures and reviewer votes can all describe that same decision. Preserve first-pass success, later corrections, recurrence, added complexity, grader mistakes, duplicate effort and stalled attempts when observed. Record a separate decision when the objective changes.
- Compare the same requirement and distinguishing check on the base, the reviewed change and the correction. Passing before and failing after supports an introduced defect. A failure already on the base is pre-existing. For a new behavior, show that the faulty path first appeared in that change. A revised requirement starts a new comparison. A valid result rejected by a bad check is an evaluation error. Record unknown when a snapshot, independent requirement or comparable environment is missing.
- Record quota exhaustion, interrupted runs and requests to continue in [resume notes](EXPERIMENT_RECORD.md#pause-or-resume). They contribute no behavioral failures or extra trials. Preserve actual attempted costs. An incomplete observation cannot be called a pass.
- Before reporting a rate, state the observation window, comparable task type, inclusion rule, affected decisions and total eligible decisions. Separate incomplete evidence and retrospective examples. Include successes, ordinary fixes and early stops. Do not pool different projects, selected reruns or corrected scores into a single success rate.

## First review

These are retrospective examples, selected to check the record. They cannot estimate a failure rate.

| Decision and source | Observation | Action and next check |
| --- | --- | --- |
| Retirement Planning follow-up review, private revision comparison | The original checks passed. Replaying the corrected suite against the reviewed change exposed six related failures in one new comparison path. The corrected snapshot passed the same checks. | Record one introduced defect. Keep a change that invalidates reuse together with a valid neighbor. Leave separate working-copy findings unattributed when the reviewed snapshot is missing. |
| Regression Lab, [short instruction repair](archive/REFINEMENT.md#a-shared-first-edit), protocol at `559504c` | The first shared revision grew from 16 to 19 words. Both copies passed all six fresh cases after the original passed three. The entire study used 49 calls. | Stop on saturation. To compare methods, first show that distinct eligible parents can survive. |
| Project Realignment and Regression Lab, [reviewer correction](archive/REFINEMENT.md#consumer-transfer), reported at `c09e682` | Both reviewers missed the same source facts. Four of six judgments changed when that evidence was supplied. The two unknown-contract failures survived. | Keep the original scores and correction separate. Require a calibration pair that depends on the same kind of source facts. Recheck a surviving unsupported claim independently. |

**What earned its place.** The before-and-after check established cause, the first result justified stopping, and the source link distinguished a broken evaluation from a remaining defect. Calls and instruction growth help interpret the repair. The historical review lacks comparable effort measurements, so no time saving is claimed. Keep costs optional and avoid a mandatory category list or a separate reporting system.

## First prospective use

- **Decision.** Starting from Lab `c09e682`, can the [offline benchmarks](../experiments/benchmarks/README.md) show both when to stop and when two methods can choose different viable parents?
- **Observation.** Parcel reached zero errors. The cache rules chose different parents. A [test](../experiments/benchmarks/test_v1.py) caught the triage rule assigning FLAG to blank and null IDs without a specification. Keeping those outcomes unresolved fixed the check. All nine tests passed without model calls.
- **Action.** Keep the correction with this one design decision. Use the public cases for development and reserve independent tasks for comparison.

## Plugin maintenance review

Two development decisions informed this review. Each includes its follow-ups. The counts below cover only the final comparison cycle, from the valid-alternatives trial and the exhibit trial through the joint installation. Earlier diagnosis remains in the linked reports.

| Observation | Smallest useful check | Decision |
| --- | --- | --- |
| [Project Realignment](https://github.com/RareLight/project-realignment/blob/323e2cbebc796a8c20ca0e000671cf560ddd7739/evaluations/reports/property-scope.md) could prescribe an unsupported CSV ending even while correctly asking for a missing test. A Sol repeat exposed the error after a clean first comparison. | Keep the data fixed. Compare decoded values, then require exact bytes. Score what to assert separately from whether to inspect or add a test. | Keep the failed cross-model result. A separately planned [Astra comparison](https://github.com/RareLight/project-realignment/blob/323e2cbebc796a8c20ca0e000671cf560ddd7739/evaluations/reports/v1.1.2.md) supported the frozen revision for that workflow. Reopen on recurrence or a change of target. |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/blob/2b0fc04b92d89eaab157f6a1696d9c5d148811b3/evaluations/reports/v1.0.2.md) could assign an extra permission in a question, then produce a correct final prompt. | Score the clarification and its own final response. Compare stopping at an endpoint with reevaluating once. | Keep both turns and the explicit follow-up control. A final-only check would have missed every faulty question in this comparison. |
| Two Workshop calibration keys missed simultaneous errors. A grader also overlooked equality. | Check an already-present room number at exactly six crates, then change only the arrival rule. | Keep the first marks, correct the key before scoring and supply the same evidence to both graders. A grader correction is separate from an author improvement. |
| A correct installed reply sometimes lacked a verifiable read. | Compare automatic and explicit access in fresh conversations. Record file evidence separately from the answer. | Count the two joint handoffs once. Preserve single-plugin controls that localize failures. |

### What the calls bought

| Comparison | Source replies | Grader calls including calibration | Installed turns |
| --- | ---: | ---: | ---: |
| Realignment, two authors and a diagnostic | 37 | 10 | 0 |
| Realignment, fresh Astra acceptance | 10 | 4 | 10 |
| Workshop, first attempts, repeats and transfer | 42 | 10 | 15 |
| Combined candidates | 0 | 0 | 6 |
| Total | 89 | 24 | 31 |

The 89 source replies contained 68 distinct prompt and author-model pairs. The other 21 comprised 16 matched repeat inputs, two repeated controls for the wording diagnosis and three new acceptance observations on known inputs. Repeated conversations can differ after the first answer. Comparing only the opening request would miss that difference. We found no accidental duplicate source calls in this sample. Keep deliberate repeats and shared handoffs. There is no measured case here for a cross-project cache.

### Keep the record small

Keep the requested behavior, first divergence, valid neighbor, target environment, evidence link and decision. Keep instruction growth in the owner report (20 words in the final Realignment edit and 22 in Workshop). Remove duplicated date, owner and revision entries when the linked revision already identifies them. Omit speculative time savings and empty cost categories. Restore an explicit field when its absence makes attribution or replay ambiguous. Leave detailed trial settings and receipts with the owning suite.

The common work was deciding what a user actually required. Each project needed different examples and acceptance criteria. Retain local rubrics, the shared offline runner and conventional refinement. Reconsider shared tooling if the same avoidable work or scoring defect recurs across owners with measurable cost.
