# Experiment record

Copy the relevant parts into the project's private notes. Use one record per decision and one row per comparison. See the [protocol](EXPERIMENTS.md) and [completed example](examples/parcel/EXPERIMENT.md#decision-record).

## From a reported failure

For a small fix, use these three lines alone. Expand below when the [maintenance cycle](EXPERIMENTS.md#maintenance-cycle) calls for a comparison.

- **Observation** — Owner, affected revision and environment, expected behavior and source, observed consequence.
- **Reproduction** — Minimal synthetic input or sequence, valid neighbor, first divergence and any difference from the original setting.
- **Disposition** — Fix or defer, distinguishing assertion or rubric, evidence before and after, remaining uncertainty and next trigger.

## Ordinary development

Use these three lines for one decision in the owner's existing notes, including an ordinary success or an early stop. For a failure, add any missing details to the entry above instead of making a second entry.

- **Decision** — Task, intended result and source. Mark prospective or retrospective. Link the owning revision once. Supply the owner, date or revision separately only when the link leaves it unclear.
- **Observation** — Method, first result, follow-up and evidence link. Include the comparison revision and cause if known.
- **Action** — Keep, correct, stop or defer. Give the reason and the smallest check or event that would change the decision.

Append only costs that matter and can be established, such as calls, elapsed time, review effort, code or instruction growth and ongoing maintenance. Missing cost is unknown. Link reports instead of copying them. See the [counting rules and first review](EVIDENCE.md).

## Before collecting results

- **Decision and owner** — What problem matters, to whom, and which choices are open?
- **Prior evidence** — Link the topic and report. What was tried and learned? Which claims still apply, under which assumptions, and what changed? See [historical review](EXPERIMENTS.md#review-prior-evidence).
- **Remaining question** — What would a new result change? If nothing, record the decision and skip data collection. Otherwise name the smallest useful check and what it adds.
- **Prediction** — What result should change, by how much, and what would disprove it?
- **Constraints** — Which requirements, exceptions and critical failures govern the decision? Where does the expected answer come from?
- **Variants** — Identify the original revision, intervention, alternative or removal and the one variable being changed.
- **Cases** — List the failure, valid neighbor, fault used to challenge the check and relevant interactions. Identify the reserved set privately without exposing answers.
- **Evidence for each claim** — Name the assertion or rubric, its owning suite, observed failure with the seeded fault and result after restoration. What remains outside this check?
- **Method** — Identify the release target and any secondary checks. Record suite, runner, dependency and grader revisions, host, model settings if used, order, isolation, rubric, blinding and reviewer plan.
- **If models or reviewers change** — Which saved replies will both reviewers grade blind? Which known errors and valid alternatives test the rubric? Record agreement before adjudication separately from changes in newly generated answers.
- **Limits** — Set the time or call budget, repeat condition, stopping rule and scope of authorized actions.

## Optional search controls

- Allowed changes, baseline engineering solution, search methods and independent evaluator.
- Constraints that reject a result, objectives with units and direction, resource limit, uncertainty and minimum useful effect.
- Conditions for sharing identical work, logical charge to each path, actual shared spend and the first decision at which the policies differ.
- Independent reviewer packet check. Choose a valid claim depending on the supplied evidence and a plausible overclaim. Check that each reviewer can distinguish both before scoring. Archive corrections separately.
- Replication unit, seed or workload, stability repeats, untouched confirmation, and what to report if the search never exercises the distinguishing choice.

## Evidence by iteration

| Phase and run names | Change tested | Matched first outcomes | Repeats, cost and missing evidence | Diagnosis and next decision |
| --- | --- | --- | --- | --- |
| | | | | |

Link private evidence here. Separate automatic grades, reviewer verdicts and adjudication. Record gains, regressions, ties, shared failures and unresolved cases with denominators. Call out critical misses independently. Preserve earlier rows after correcting a check.

## Optional branch history

For a [bounded comparison](EVOLUTION.md), freeze the shared starting revision and evidence, the two parent policies, resource limits per method, protected cases, advancement threshold and stopping rules. List the private partitions and who can see each one. Record the overlap check and confirmation custodian. Keep separate histories for the two methods and exclude this section from blind packets.

Copy once per attempt, including rejected or interrupted work.

- **Identity** — Method, attempt, parent revision(s), choice reason, component, exact diff and resulting revision.
- **Prediction** — Observable failure and source, competing explanation, expected gain, threatened behavior and disconfirming result.
- **Evidence** — Private run links, first wins and losses against parent and original, protections, unresolved cases, repeats and review status.
- **Cost** — Attempted calls by purpose, retries, shared charges, tokens, time, review effort, instruction growth and remaining allowance by phase.
- **Disposition** — Keep, replace, reject or pause, with reason. Record surviving strengths, failed edits, limits on reuse and next hypothesis.
- **Checkpoint** — Surviving parents, attempts per parent, consecutive stalls, next eligible action and link to the resume details below.

## Pause or resume

- Last completed step, current state, pending work and remaining allowance
- Original environment, unchanged snapshots, private run path and exact resume invocation
- Next action or decision, including anything that would invalidate resumption

## Decision

- Frozen revision, reserved results, installed checks where applicable and limitations
- Keep, simplify, revise, reject or defer, with the reason and any rollback
- Permanent regression, valid control, owning suite and evidence that the test discriminates
- For overlapping checks, the unique fault or equivalent replacement, cost, keep or retire decision and condition for restoration
- Sanitized report, release owner and any repeated work worth simplifying
- Topic link, changed claims and the condition for reopening the decision

## Decision register entry

Optional for projects using a searchable `DECISIONS.md`. Use a stable topic heading without a date, version or verdict so links survive a change of mind. Copy only the sanitized entry below. Keep run details and unpublished cases in the private record.

```md
## Topic people will search for

**YYYY-MM-DD · Decision** — State the choice, affected scope, alternatives and decisive reason.

- **Claim and applicability** — Give each material claim its own status, assumptions and limits.
- **Evidence** — Link the report, relevant implementation, regression case and valid control where available.
- **Reconsider when** — Name the changed assumption or observation and the smallest check that could reverse the decision.
```

Use **adopted** for a new choice, **retained** for an existing choice that survived a challenge, **rejected** for an alternative with demonstrated harm, **deferred** for an option whose benefit does not yet justify action, and **inconclusive** when evidence cannot distinguish the options. When replacing a decision, keep its dated rationale under the same topic, mark it **superseded** and link to the dated replacement. Link back from the replacement. Track [claim applicability](EXPERIMENTS.md#assess-each-claim) separately.
