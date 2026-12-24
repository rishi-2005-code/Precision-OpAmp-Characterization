"""First-order uncertainty for independent voltage measurements."""
from fractions import Fraction
import math


def gain_uncertainty(vin, vout, u_in, u_out):
    if not all(map(math.isfinite, (vin, vout, u_in, u_out))) or vin == 0 or min(u_in, u_out) < 0:
        raise ValueError("Expected nonzero input and nonnegative uncertainties")
    # Evaluate the two sensitivities before rounding. A gain times u_in
    # may overflow even when the input contribution after division is finite.
    voltage = Fraction(vin)
    gain = Fraction(vout) / voltage
    try:
        output_term = float(Fraction(u_out) / abs(voltage))
        input_term = float(abs(gain / voltage) * Fraction(u_in))
        return float(gain), combined_standard(output_term, input_term)
    except OverflowError as exc:
        raise ValueError("Gain or uncertainty outside floating-point range") from exc


def combined_standard(*components):
    if not components or any(not math.isfinite(v) or v < 0 for v in components):
        raise ValueError("Expected nonnegative finite uncertainty components")
    total = math.hypot(*components)
    if not math.isfinite(total):
        raise ValueError("Combined uncertainty outside floating-point range")
    return total
