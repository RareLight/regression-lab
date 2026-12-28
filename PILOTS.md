# Experiment protocol pilots

**Decision.** Keep the 1.0.0 runner. Add the [protocol](EXPERIMENTS.md), [record](EXPERIMENT_RECORD.md) and [Parcel walkthrough](examples/parcel/EXPERIMENT.md). In each consumer the existing project tests protected a claim that its offline smoke check did not cover. The useful change was to require evidence for each claim in the experiment record.

## New offline comparisons

We installed the released 1.0.0 wheel in a fresh Python 3.12.16 environment. In separate Git archives of the revisions below, we ran each consumer's offline suite and one focused test. We changed one condition, ran the offline suite under a new name and repeated the focused test. We restored the file and reran that test. No edits to shipped plugins, model calls or publication were needed.

**Prediction and stopping rule.** A useful check must pass unchanged, fail on its intended assertion with one fault and pass after restoration. Stop after that sequence. A crash, unrelated failure or surviving fault requires investigation. The question is whether the offline command alone justifies each claim. The consumer's own tests define the expected behavior.

| Project and protected claim | Disposable intervention | Focused test to retain |
| --- | --- | --- |
| [Project Realignment](https://github.com/RareLight/project-realignment/tree/0ae08e0c603d7473975f6e8bc64e0ca96fbd1f27/evaluations) must distinguish partial evidence from a proven gap | In `lab.py`, change the partial inventory for 11 and 13 to expect a missing test instead of unknown | `test_lab.CoverageTests.test_unseen_tests_are_distinct_from_a_proven_gap` |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/tree/c0d6148d469be670ce29716532960b2bf677c798/evaluations) must preserve the sealing exception | In `adversarial.py`, let the exact grader accept an answer with “unless sealed” removed | `test_pilot.PilotTests.test_boundary_arms_reject_reversed_edits_and_lost_exceptions` |
| [Marketplace](https://github.com/RareLight/plugin-marketplace/tree/6cbcd0aa225bee2889193fb7e7ff1d0f4efed2c2/evaluations) must identify the installed file | In `host_cases.py`, match a file by basename instead of its resolved path | `test_lab.Integration.test_reads_require_the_installed_path_success_and_matching_contents` |

To reproduce, use a disposable checkout at each linked revision. From the project root, run `regression validate`, then `regression run --offline --name controls`. From `evaluations/`, run `python -m unittest` followed by the focused name above. Apply only the listed edit. Repeat the two checks from their respective directories with the offline run named `fault`. Restore the source and repeat the focused test.

**Observed.** All three original offline runs passed one check each. The printer probe, calibration sample and catalog inventory also passed with their respective faults. The focused tests passed on all three originals, failed on the intended assertions for all three faults and passed after all three restorations. Each project's CI already runs both types of check. Keep those tests in place. Duplicating the assertions in the runner would couple it to three unrelated domain rules.

## Applying the record to prior decisions

These are retrospective checks of stored evidence. They do not establish fresh model behavior. The linked [pilot reports](IMPLEMENTATION_CHECKLIST.md#17-pilot-the-protocol-in-the-three-consumers) contain the original decisions and limits.

- **Project Realignment.** Does changing the reporting rule reduce unsupported recommendations without hiding confirmed gaps? We used the 1.1.0 and 1.1.1 source snapshots and `replay.verify` on 24 prose replies and eight structured controls. All 32 replayed. The stored reviewer accepted 3/5 versus 5/5 in the screen, 0/2 versus 2/2 on selected repeats and 4/5 versus 5/5 on the reserved examples. The mechanical verdicts for prose remained unresolved. Keep the revised rule and the separate coverage controls. This cycle did not test the coordinator's choice of verification depth.
- **Prompt Workshop.** Could Build omit an example without dropping exceptions? Replaying the 1.0.0 and 1.0.1 snapshots reproduced 14 screening replies and four selected repeat replies. The stored reviewer accepted 7/7 per variant and 2/2 per variant respectively. Eight screening replies had mechanical passes. The remaining ten replies across both phases required review. Keep the shorter text and reciprocal boundary tests. The tie establishes no accuracy gain.
- **Marketplace.** Can identical requests expose a change in advice while leaving selection uncertain? We matched the three requests in each of the pending and resolved handoffs across two Code Review drafts with the companion held fixed. The initial draft used a missing-test heading for unknown coverage. The revision asked for verification. Both requested a test for the confirmed gap. One revised turn had no confirmed read. The final paired installation recorded Code Review reads on both review turns. Keep path and content checks local. This was inspection of saved host traces, with no new installation or desktop trial.

The source trials originally used `engine.run` with fixed public Markdown. Recorded call times summed to 255.10 seconds for Project Realignment and 84.12 seconds for Prompt Workshop. They exclude time waiting for quota and manual scoring. We verified the five existing review sheets against their previously revealed judgments in disposable copies. Independent second scores were unavailable for those five sheets. Separately, the earlier two-reviewer calibration still showed 29 agreements in 30 rows across six sheets per reviewer, including one disagreement on a repeated Project Realignment case. Preserve disagreements without inferring a consensus for later trials.

## Automation decisions

| Repeated work | Decision and cost | Evidence that would change the decision |
| --- | --- | --- |
| Identify which test protects a claim | Add a field to the record and use the existing local tests. The three smoke checks missed all three deliberate faults. | Revisit if a focused assertion fails to catch its intended fault or routinely falls out of CI. |
| Link related runs and recover after pauses | Use the record with existing names and checkpoints. One screening run recorded an interruption and replayed completely. A new registry would need its own migration and privacy rules. | Reconsider if a maintainer cannot recover an unchanged trial from the record and existing checkpoint. |
| Check comparison inputs | Keep the protocol check and require a local review of the intentional change. Parcel rejected a comparison across answer keys. A blanket identity check on source would reject valid comparisons. | Add a shared guard if a reproducible unintended mismatch can be distinguished from a deliberate intervention across projects. |
| Summarize several iterations | Keep screen, selected repeats and held-out cases in separate rows. Pooling the five reviews would count selected cases twice. A generic total would require project-specific interpretation. | Try a helper if independent maintainers repeatedly miscount the same phase despite the record. |
| Promote cases and assess routing | Keep each regression beside its owner. A shared tracker would duplicate local test inventory and could expose hidden cases. Host reads require host-specific evidence. | Revisit if multiple projects lose the same kind of regression despite recording its owning test. |

The added work was three focused checks per consumer across original, fault and restoration. The trials measured fault detection. Engineering time saved remains unknown. No runner behavior, schema, pins or release policy changed. A future shared implementation should address a demonstrated gap that survives these checks.
