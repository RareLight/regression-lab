# Experiment record

Copy the relevant parts into the project's private notes. Use one record per decision and one row per comparison. See the [protocol](EXPERIMENTS.md) and [completed example](examples/parcel/EXPERIMENT.md#decision-record).

## Before collecting results

- **Decision and owner** — What problem matters, to whom, and which choices are open?
- **Prediction** — What result should change, by how much, and what would disprove it?
- **Constraints** — Which requirements, exceptions and critical failures govern the decision? Where does the expected answer come from?
- **Variants** — Identify the original revision, intervention, alternative or removal and the one variable being changed.
- **Cases** — List the failure, valid neighbor, fault used to challenge the check and relevant interactions. Identify the reserved set privately without exposing answers.
- **Evidence for each claim** — Name the assertion or rubric, its owning suite, observed failure with the seeded fault and result after restoration. What remains outside this check?
- **Method** — Record suite, runner, dependency and grader revisions, host, model settings if used, order, isolation, rubric, blinding and reviewer plan.
- **Limits** — Set the time or call budget, repeat condition, stopping rule and scope of authorized actions.

## Evidence by iteration

| Phase and run names | Change tested | Matched first outcomes | Repeats, cost and missing evidence | Diagnosis and next decision |
| --- | --- | --- | --- | --- |
| | | | | |

Link private evidence here. Separate automatic grades, reviewer verdicts and adjudication. Record gains, regressions, ties, shared failures and unresolved cases with denominators. Call out critical misses independently. Preserve earlier rows after correcting a check.

## Pause or resume

- Last completed step, current state, pending work and remaining allowance
- Original environment, unchanged snapshots, private run path and exact resume invocation
- Next action or decision, including anything that would invalidate resumption

## Decision

- Frozen revision, reserved results, installed checks where applicable and limitations
- Keep, simplify, revise, reject or defer, with the reason and any rollback
- Permanent regression, valid control, owning suite and evidence that the test discriminates
- Sanitized report, release owner and any repeated work worth simplifying
