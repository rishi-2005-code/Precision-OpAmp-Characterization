# Measurement uncertainty budget

For gain G = Vout/Vin with uncorrelated standard uncertainties u_out and u_in, first-order propagation gives u_G = |G| sqrt((u_out/Vout)^2 + (u_in/Vin)^2). Near zero input, use a regression slope across multiple points rather than a ratio.

For repeated measurements, the standard uncertainty of the mean is sample standard deviation divided by sqrt(n). Combine independent calibration, resolution and repeatability contributions in quadrature. For a quantization step q with uniform rounding, the standard uncertainty is q/sqrt(12). Correlated calibration errors require covariance terms.

For bandwidth, retain frequency grid spacing and amplitude uncertainty; estimate the frequency uncertainty from the local slope near -3 dB. Report expanded uncertainty k*u only with the coverage factor and assumptions stated.

These are calculation guidelines for future bench data, not measured uncertainty estimates.
