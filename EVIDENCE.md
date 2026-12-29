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
| Regression Lab, [short instruction repair](REFINEMENT.md#a-shared-first-edit), protocol at `559504c` | The first shared revision grew from 16 to 19 words. Both copies passed all six fresh cases after the original passed three. The entire study used 49 calls. | Stop on saturation. To compare methods, first show that distinct eligible parents can survive. |
| Project Realignment and Regression Lab, [reviewer correction](REFINEMENT.md#consumer-transfer), reported at `c09e682` | Both reviewers missed the same source facts. Four of six judgments changed when that evidence was supplied. The two unknown-contract failures survived. | Keep the original scores and correction separate. Require a calibration pair that depends on the same kind of source facts. Recheck a surviving unsupported claim independently. |

**What earned its place.** The before-and-after check established cause, the first result justified stopping, and the source link distinguished a broken evaluation from a remaining defect. Calls and instruction growth help interpret the repair. The historical review lacks comparable effort measurements, so no time saving is claimed. Keep costs optional and avoid a mandatory category list or a separate reporting system.

## First prospective use

- **Decision.** Starting from Lab `c09e682`, can the [offline benchmarks](examples/benchmarks/README.md) show both when to stop and when two methods can choose different viable parents?
- **Observation.** Parcel reached zero errors. The cache rules chose different parents. A [test](examples/benchmarks/test_v1.py) caught the triage rule assigning FLAG to blank and null IDs without a specification. Keeping those outcomes unresolved fixed the check. All nine tests passed without model calls.
- **Action.** Keep the correction with this one design decision. Use the public cases for development and reserve independent tasks for comparison.

## Next observations

For the next Realignment review, compare the original and second-pass findings. For the next Workshop revision, preserve the user's action boundary and any added instruction cost. For the next Lab comparison, record whether the methods had an opportunity to diverge. At the following maintenance review, link each recurring problem to a discriminating check and retire fields that did not inform a decision. Leave genuinely unobserved outcomes open.
