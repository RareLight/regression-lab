# Regression Lab decisions

Draft for the [historical review pilot](EXPERIMENTS.md#review-prior-evidence). Keep shared methodology here. Link to the owning project's evidence for individual tests. Use the [entry template](EXPERIMENT_RECORD.md#decision-register-entry) for new topics.

## Evidence behind a passing offline check

**2026-12-28 · Adopted** — Identify the assertion protecting each consequential claim in the experiment record. Keep domain checks with consumers. Relying on the offline smoke command alone missed three deliberately introduced faults.

- **Current.** The [comparison procedure](EXPERIMENTS.md#2-design-a-comparison-that-can-catch-an-error) asks which assertion can distinguish the intended fault from a valid control.
- **Conditional.** The [three consumer pilots](PILOTS.md#new-offline-comparisons) identify the tested revisions, faults and focused tests. All three focused checks passed before the edit, failed on the intended assertion and passed after restoration. This establishes discrimination for those faults only.
- **Reconsider when** a suite or assertion changes. Repeat the affected fault and its valid control before relying on the replacement. Revisit [shared automation](PILOTS.md#automation-decisions) if several projects still miss the same kind of error.
