# Analyze captured sweeps

Run from the repository root. For DC, use columns input_V,output_V and at least two distinct input points. The tool fits an intercept and slope rather than forcing the fit through zero.

For AC, use frequency_Hz,amplitude_V, with positive increasing frequencies and a small-signal output amplitude. Include a flat low-frequency baseline and continue past the first downward -3 dB crossing.

    python analyze_sweep.py dc capture.csv --origin measured
    python analyze_sweep.py ac sweep.csv --origin simulated

The origin is an operator declaration, not independently verified provenance. Retain the original instrument settings, calibration records and fixture details. No clipping correction, automatic baseline detection, or uncertainty estimate is applied by this CLI. Use bench_uncertainty.py for independent first-order voltage uncertainty propagation.
