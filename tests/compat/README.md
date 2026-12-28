# Frozen compatibility examples

These are synthetic inputs and saved outputs for [the installed-wheel tests](../test_compatibility.py). They travel with the test suite only. Keep them fixed across 1.x releases. Add another example for a new format. Avoid regenerating expected results with the candidate under test.

- `parcel-0.1.json` comes from the Parcel example at `85c6a28`. The 0.1.0 CLI produced `report-0.1.json` with four passes, including the inclusive boundary.
- `adapter-0.3.json` and `lab.py` exercise the adapter hooks. The published 0.3.0 wheel produced `report-0.3.json`, `plan-0.3.json` and `synthetic-0.3.json` using an offline run. The custom judge accepts the optional prefix in `Label 007` and preserves the leading zeros. The default judge would fail this reply. The second deliberately returns `8` instead of `008`. Reproducing that failure is part of compatibility. All replies are synthetic.

The tests update only the framework pin in a temporary copy. They read old reports directly, replay completed replies and verify that a new installation cannot resume a different protocol. The simulated comparison runs without a login or network.
