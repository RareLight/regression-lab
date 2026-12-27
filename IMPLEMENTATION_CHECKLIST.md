# Unified regression framework implementation checklist

Target the 0.1.0 development package. Release and publication are separate decisions. Preserve existing project work, validators, independent release policies and installed package contents.

## 1. Discover the common requirements
- [x] Inventory both evaluation suites, marketplace, Python versions, CI and available replay evidence.
- [x] Compare existing open-source evaluation tools and standard libraries with our requirements. Record the reuse decision and exclusions.
- [x] Freeze the three project test baselines and original trial evidence. Identify changes that would count as regressions.

## 2. Establish the package
- [x] Create an independent Python package, console command, versioned suite and result formats and offline CI.
- [x] Document how a project supplies cases, execution, grading, experiment settings and trusted custom code.
- [x] Support declarative cases without a Python adapter, focused runs, bounded smoke and release suites and offline validation.
- [x] Validate missing cases, configuration mistakes, untrusted paths and invalid outcomes before accepting results.

## 3. Extract shared experiments
- [x] Extract native, release and candidate comparisons, seeded order, blinded outputs, matched repeats and isolated turn history.
- [x] Provide deterministic and explicitly opted-in signed-in Codex execution. Guard API overrides, tools, deadlines and missing replies.
- [x] Extract exact, numeric and structured grading. Include calibration, fault injection and transformations with nearby valid controls.
- [x] Save complete turns atomically. Check experiment identity and saved evidence before resuming. Preserve initial failures, interruptions and critical stops.
- [x] Report matched changes, unstable verdicts, missing evidence, time and usage in JSON and Markdown. Keep raw records out of Git.

## 4. Adopt in Prompt Workshop
- [x] Keep the existing entry points, specialized checks, scenarios and CLI behavior available.
- [x] Run a standalone local suite and a release comparison through the packaged engine.
- [x] Replay the saved 40 task and two judge calls. Compare prompts, verdicts and original summary fields without sending requests again.

## 5. Adopt in Project Realignment
- [x] Retain its fixtures, interviews, review rubric, permitted edits, probe and mutation logic.
- [x] Exercise a disposable workspace and assertion-based fault detection through a project adapter.
- [x] Cover the shipping boundary, repaired and reordered controls. Run existing project checks.

## 6. Integrate the marketplace
- [x] Verify packaged catalog identity and skill coexistence. Add combined and independent comparisons and a multi-turn handoff.
- [x] Keep publication workflows and credentials isolated. Distinguish source comparisons from observed host routing.
- [x] Prepare the pinned dependency installation path, offline CI and setup instructions for each consumer.

## 7. Demonstrate reuse
- [x] Build and install an artifact in a fresh environment. Run an unrelated sample from outside these repositories.
- [x] Demonstrate independent onboarding, custom grading and simple configuration without copying the engine.

## 8. Challenge and refine
- [x] Test false acceptance, false rejection, order changes, history leakage, stale checkpoints, corrupt outputs, execution errors and dropped controls.
- [x] Check pause and resume, preserved failures, bounded scheduling and matched comparisons. Replay after changes.
- [x] Run all offline suites, package checks and clean-install smoke tests. Verify no installed-plugin drift.

## 9. Stabilize
- [x] Document setup, upgrades, data handling, extension points, compatibility, maintenance and release criteria.
- [x] Record evidence, unverified capabilities and a release handoff. Preserve previous results.
- [ ] Before 1.0, verify the installed host in a real persistent conversation and review subsequent consumer evidence.

## Evidence at the first framework revision

- Initial project suites passed 54, 24 and 4 tests. The marketplace added two offline integration tests. Both plugin validators passed. Installed package trees were unchanged.
- The independent wheel passed 14 tests in a fresh environment. The isolated parcel example passed four calls outside the source checkout.
- All 42 saved task and judge replies reproduced the original prompt hashes and verdicts. The signed-in synthetic shipping comparison paused after one call and completed with six passes. Candidate and baseline Markdown were identical.
- Each consumer ran its offline adapter locally. Published source and consumer pin updates are separate operations. Before merging a consumer, install from its pinned revision in a clean environment and repeat its tests. Keep original pilot environments for old checkpoints.
