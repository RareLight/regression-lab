# Experiment record

Keep one private entry per decision in the owner's existing notes. Append new observations to it. Link the owning revision once. See [short entries](EVIDENCE.md#first-review) or the [worked comparison](../examples/parcel/EXPERIMENT.md#decision-record).

## Ordinary development

- **Decision** — What must happen and why? Identify the target and the source of the requirement.
- **Observation** — How did you check it? Link the first result and any comparison with the original, including a nearby valid case for a fix.
- **Action** — What did you keep, correct or defer? Give the reason and the smallest check that would change the decision.

Stop here for a settled fix or ordinary success. Include the date, owner or revision only if unclear from the link. Note costs that influenced the choice. Distinguish retrospective evidence from a planned trial. Count follow-ups [with the decision](EVIDENCE.md#counting-and-attribution).

## From a reported failure

Use the [same three lines](#ordinary-development). In **Observation**, preserve the smallest synthetic reproduction, affected environment, first divergence and any difference from the original report. Link the regression and valid control in **Action**. If the failure disappears, say what remains unverified.

## Before collecting results

Extend the entry only for an [advanced comparison](../EXPERIMENTS.md#1-decide-what-would-change-your-mind). Skip a run that cannot change the decision.

- **Claim** — Prediction, minimum benefit, protected behavior and vetoes. Link relevant earlier evidence only if it affects the choice.
- **Comparison** — Starting revision, intervention, fixed inputs and settings, release target and secondary checks. Keep a fresh case private.
- **Evaluation** — Independent assertion or rubric, known fault and valid neighbor, expected failure and restored result. Record grader versions, calibration, blinding and order when applicable.
- **Limits** — Authorized scope, cost ceiling, repeat condition and stopping rule.

## Evidence by iteration

| Change and run links | Matched first outcomes | Repeats, cost and gaps | Diagnosis and next decision |
| --- | --- | --- | --- |
| | | | |

Give counts with denominators. Flag critical misses. Separate automatic grades, reviewer votes and adjudication. Retain original results after corrections. Record costs that informed the decision. Leave unavailable measures unknown.

## Pause or resume

- Last completed step, current state, pending work and remaining allowance
- Original environment, unchanged snapshots, private run path and exact resume invocation
- Next action or decision, including anything that would invalidate resumption

## Decision

Complete **Action** with the frozen revision, confirmation and applicable installation checks, limitations and rollback. Link the smallest permanent regression and its valid control. Before retiring a check, record its replacement, unique coverage, cost and restoration condition. Keep raw runs private. Share only a sanitized summary.

## Decision register entry

Optional for projects using a searchable `DECISIONS.md`. Use a stable topic heading without a date, version or verdict so links survive a change of mind. Copy only the sanitized entry below. Keep run details and unpublished cases in the private record.

```md
## Topic people will search for

**YYYY-MM-DD · Decision** — State the choice, affected scope, alternatives and decisive reason.

- **Claim and applicability** — Give each material claim its own status, assumptions and limits.
- **Evidence** — Link the report, relevant implementation, regression case and valid control where available.
- **Reconsider when** — Name the changed assumption or observation and the smallest check that could reverse the decision.
```

Use **adopted** for a new choice, **retained** for an existing choice that survived a challenge, **rejected** for an alternative with demonstrated harm, **deferred** for an option whose benefit does not yet justify action, and **inconclusive** when evidence cannot distinguish the options. When replacing a decision, keep its dated rationale under the same topic, mark it **superseded** and link to the dated replacement. Link back from the replacement. Track [claim applicability](../EXPERIMENTS.md#assess-each-claim) separately.

## Optional search controls

For [approved experiments](../EXPERIMENTS.md#propose-an-experiment) only. See the [search plan](../experiments/EVOLUTION.md#optional-search-controls).

## Optional branch history

Keep the [per-attempt notes](../experiments/EVOLUTION.md#optional-branch-history) with the private experiment.
