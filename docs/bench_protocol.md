# Bench characterization protocol

This is a proposed experiment, not measured evidence. Use a low-voltage evaluation board, its vendor-recommended supply and decoupling, and a current-limited supply. Record device marking, board revision, supply voltage, load, resistor tolerances, ambient temperature and instrument calibration dates.

1. With power off, verify wiring and common ground. Confirm input common-mode and output swing limits from the actual datasheet.
2. Set a small DC input and measure input and output with a calibrated DMM; derive closed-loop gain from a linear fit across several points.
3. Measure offset with input referenced to the appropriate common-mode voltage, correcting for source resistance and input bias current.
4. Sweep a small sinusoid with the output well below clipping and slew limits. Normalize amplitude to low-frequency gain; interpolate the -3 dB crossing.
5. Apply a bounded step and capture both input and output; report 10–90% rise time and settling band relative to the final output. Record probe loading and sample rate.

Preserve raw captures, instrument settings and uncertainties separately from the behavioral model outputs. Do not infer silicon compliance from simulated results.
