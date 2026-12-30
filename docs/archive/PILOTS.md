# Experiment protocol pilots

**Decision.** Keep the 1.0.0 runner. Add the [protocol](../../EXPERIMENTS.md), [record](../EXPERIMENT_RECORD.md) and [Parcel walkthrough](../../examples/parcel/EXPERIMENT.md). In each consumer the existing project tests protected a claim that its offline smoke check did not cover. The useful change was to require evidence for each claim in the experiment record.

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

These are retrospective checks of stored evidence. They do not establish fresh model behavior. The linked [pilot reports](../../IMPLEMENTATION_CHECKLIST.md#17-pilot-the-protocol-in-the-three-consumers) contain the original decisions and limits.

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

## Maintenance review

**2026-12-28.** We applied the [maintenance cycle](../../EXPERIMENTS.md#maintenance-cycle) to two decisions. Could a changed answer key silently accept the wrong behavior? Could we avoid repeating the same model calls across repositories? We tested the first question in clean source archives and the second with simulated replies. We made no live model calls.

### Can an incorrect answer key pass the suite?

The [model comparison](MODEL_COMPARISON.md#results-by-task) exposed a stale four-hour cutoff in a long handoff. We reduced that failure to the existing short conversation. A typo correction must preserve the original strict threshold. The first disagreement with an inclusive implementation is four hours. The final user decision then includes four and keeps the waiver. This tests whether the checker protects the decision. It does not reproduce the model's behavior on a shorter prompt.

The marketplace test supplied its own answer key as the simulated answer. The Prompt Workshop shipping test checked only that the changed and repaired answers differed. In the shipping example, free shipping starts at 5000 cents. Changing the comparison to strict charges 350 cents at exactly 5000. Repairing it restores the zero fee. We used these requirements to supply independent answers in each repository.

| Check | First faults, introduced separately | Reserved fault after freezing the tests |
| --- | --- | --- |
| [Project Realignment](https://github.com/RareLight/project-realignment/blob/84907ae20fa594e0ea2a7189a8266ba4c7d8ae62/evaluations/test_lab.py) and [Prompt Workshop](https://github.com/RareLight/prompt-workshop/blob/e96039bd69184f5507f59c82b99351b74259298b/evaluations/test_pilot.py) shipping | Change the expected overcharge from 350 to 35 cents in each copy | Mark the repaired implementation as a regression while retaining a zero overcharge |
| [Prompt Workshop](https://github.com/RareLight/prompt-workshop/blob/e96039bd69184f5507f59c82b99351b74259298b/evaluations/test_pilot.py) and [marketplace](https://github.com/RareLight/plugin-marketplace/blob/73402caf03f9ec62980cc954c39530bee3734ee0/evaluations/test_lab.py) handoff | Keep the old cutoff or drop the waiver in the expected final sentence in each copy | Change the expected first disagreement from four hours to five |

**Result.** The original unit suites missed all six initial faults and all four reserved faults. The revised suites caught 6/6 and 4/4 respectively. Every clean and restored suite passed. The separate printer, calibration and catalog smoke checks stayed green throughout. Only evaluation tests and documentation changed.

To repeat, take Git archives of Project Realignment `c154a79`, Prompt Workshop `35b295b` and marketplace `32442a0`. Use each project's pinned test environment. Run the original unit suite and offline command, then repeat with just the linked replacement test file. Change only the grading key in `evaluations/lab.py` or Workshop's `evaluations/pilot.py`. Use a fresh run name each time. Require the intended assertion to fail and repeat after restoration.

An initial restoration check failed in two working copies after the one-character change. A separate reproduction showed that Python could import a cached value after a same-length edit within the same timestamp. We discarded that comparison and reran both phases in clean archives with bytecode writes disabled for all commands. We verified the restored text and absence of cached bytecode before each check.

### Which comparisons overlap?

We compared the complete Workshop source pilot, Realignment's shipping family and the marketplace's short handoff with the released packages. With correct simulated replies, the pilot planned 32 calls, the shipping comparison six and the handoff 12. All 18 calls in the two narrower comparisons also appeared in the pilot.

- The three Realignment shipping requests matched the pilot under native and Realignment-only instructions.
- The three handoff turns matched in all four configurations, including their simulated conversation histories.
- We checked rendered prompt digests, case definitions and grades for correct, faulty and empty answers. Reordered JSON keys and outer whitespace on exact replies remained valid. Different prior replies can change later prompts.

**Decision.** Plan a single observation for genuinely identical work when conducting a combined campaign. This could avoid up to 18 of those 50 first calls. No actual savings were established. Keep each project's standalone cases and offline checks. The projects can run independently, a pilot cannot substitute for a host trial, and a new candidate or changed history can break the match. Reconsider shared scheduling only if measured duplicate work recurs despite this planning step.

The new Workshop shipping check replaces its narrower predecessor. We gave the changed and repaired cases the same faulty key. Both tests failed on that fault and passed before and after it. The replacement also checks the amount and reordered case. No other cases were retired.

### Decisions to revisit

- **Model transfer.** The short edits passed across all four tested models. The [longer comparison](MODEL_COMPARISON.md#results-by-task) still found unsupported actions, missing evidence and lost updates. Keep the long cases. Recheck the affected claims after material changes.
- **Historical advice.** Keep the [targeted lookup](../../EXPERIMENTS.md#review-prior-evidence) optional. Reuse the current requirement as the source of truth. Older examples cannot supply a missing contract.
- **Shared costs.** The [grader audit](MODEL_COMPARISON.md#diagnostic-recheck) required six additional calls to recalibrate and recheck 34 items. Supply the relevant source facts and separate the decision from unsupported additions before scoring. Reconsider a shared helper if repeated grading corrections across projects can be traced to the same omission.
- **Release.** Retain the shared runner, pins and plugin versions. The demonstrated gaps were in local tests. There is no new installable candidate. Follow each owner's release procedure if a behavior change is proposed.
