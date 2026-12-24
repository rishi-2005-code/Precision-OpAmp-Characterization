# Analyze captured sweeps

Run from the repository root. For DC, use columns input_V,output_V and at least two distinct input points. The tool fits an intercept and slope rather than forcing the fit through zero.

For AC, use frequency_Hz,amplitude_V, with positive increasing frequencies and a small-signal output amplitude. Include a flat low-frequency baseline and continue past the first downward -3 dB crossing.

    python analyze_sweep.py dc capture.csv --origin measured
    python analyze_sweep.py ac sweep.csv --origin simulated

The origin is an operator declaration, not independently verified provenance. Retain the original instrument settings, calibration records and fixture details. No clipping correction, automatic baseline detection, or uncertainty estimate is applied by this CLI. Use bench_uncertainty.py for independent first-order voltage uncertainty propagation.

## Step captures

Use columns `time_s,output_V` and strictly increasing timestamps. Supply the
known pre-step and target levels in volts, including for falling steps.

    python analyze_sweep.py step examples/falling_simulated.csv --origin simulated --initial-v 1 --final-v 0

The example gives a 10–90% transition time of 1.6 seconds and first sustained
in-band sample at 2 seconds. Times are relative to the first sample. The band
defaults to 0.1% of the absolute step size. Use `--fraction 0.02` for 2%.
A JSON null marks a missing crossing or a capture that ends outside the band.
Settling is assessed only through the last recorded sample.
