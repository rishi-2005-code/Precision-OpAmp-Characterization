# Precision op-amp characterization (educational simulation)

AI-assisted portfolio study. Run `python characterize_opamp.py` (Python 3, NumPy). The model covers three closed-loop gains, three illustrative gain-bandwidth corners and three temperature points. It reports closed-loop DC gain, -3 dB bandwidth, modeled input/output offset, slew-limited step response and 0.1% settling. The temperature parameter affects offset only. The AC model is single-pole; it cannot establish phase margin, real stability, noise, PSRR, CMRR or actual silicon performance. The step response is a simplified unit-step output command, not a complete circuit transient simulation. Assertions check internal model consistency, not datasheet compliance. No TI vendor model, lab equipment or physical silicon was used.

Reference: Texas Instruments OPA192 product page, https://www.ti.com/product/OPA192 (motivates metrics and nominal scales; parameters are illustrative, not device characterization). Next steps: independently review and rerun; compare with vendor SPICE model; build a low-voltage bench and measure gain, offset, bandwidth and step response with DMM, generator and oscilloscope; automate instrument control using SCPI/PyVISA. Keep simulated and measured evidence separate.


## Reproduce

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python characterize_opamp.py
```

The script generates `sweep.csv` and `summary.json` for 27 modeled conditions. The 135 assertions check model consistency. GitHub Actions reproduces the study and publishes the generated outputs as a workflow artifact.

This standalone repository mirrors the op-amp study from [Analog-Validation-Characterization](https://github.com/rishi-2005-code/Analog-Validation-Characterization/tree/main/opamp_characterization).

## Analyze your own capture

The standalone helpers fit DC gain and intercept, interpolate the first downward -3 dB crossing, estimate step rise and settling times, and propagate independent voltage uncertainties. They do not provide new silicon measurements.

- [Bench protocol](docs/bench_protocol.md)
- [CSV analysis and provenance](docs/sweep_analysis.md)
- [Uncertainty budget](docs/uncertainty_budget.md)

Run the regression suite with `python -m unittest discover -s tests -v` from the repository root. Input files labeled measured must come from an actual instrument capture; simulated fixtures are software tests only.
