# Contributing to the op-amp study

## Check the DC analysis in one minute

From the repository root with Python 3, run:

    python analyze_sweep.py dc examples/dc_simulated.csv --origin simulated

The three synthetic points follow output = 10 × input + 0.002 V.
Expect 3 samples, a gain of 10 V/V and an output intercept of 2 mV.
Allow for floating-point rounding. The zero-input row provides a direct
check on the intercept. This exercise tests the CSV and fitting code only.

## Propose a change

1. Check existing issues and pull requests for the same problem. Work on a topic branch.
2. Start with a small test case. For example, reverse the three DC rows and check that the fitted gain and intercept stay within tolerance.
3. For changes to the model, explain the equation, units and conditions under which it applies. See the [capture format](docs/sweep_analysis.md).
4. Install dependencies with `python -m pip install -r requirements.txt` and run `python -m unittest discover -s tests -v`. For simulation changes also run `python characterize_opamp.py`.
5. Include the failing case, expected result and actual test output in the pull request. Identify any checks you could not run.

Only share data you have permission to distribute. Remove instrument identifiers and private details. Label synthetic inputs as simulated. See the [bench protocol](docs/bench_protocol.md) for measured evidence.
