"""Analyze real or simulated sweep data without conflating their provenance."""
import math
from statistics import mean
from fractions import Fraction

def dc_gain(inputs, outputs):
    """Least-squares slope and intercept; requires at least two distinct inputs."""
    x, y = list(inputs), list(outputs)
    if len(x) != len(y) or len(x) < 2 or not all(map(math.isfinite, x+y)):
        raise ValueError("Need paired finite voltage readings")
    # Centre relative to the first reading. Exact differences preserve small
    # voltage changes riding on a large offset and avoid squaring raw floats.
    x0, y0 = Fraction(x[0]), Fraction(y[0])
    dx = [Fraction(v) - x0 for v in x]
    dy = [Fraction(v) - y0 for v in y]
    mx, my = mean(dx), mean(dy)
    denom = sum((v - mx) ** 2 for v in dx)
    if not denom:
        raise ValueError("Input voltages must vary")
    gain = sum((a - mx) * (b - my) for a, b in zip(dx, dy)) / denom
    try:
        return float(gain), float(y0 + my - gain * (x0 + mx))
    except OverflowError as exc:
        raise ValueError("DC fit outside floating-point range") from exc

def bandwidth(frequency, amplitude):
    """First downward -3 dB crossing, interpolated in log frequency and dB."""
    f, a = list(frequency), list(amplitude)
    if len(f) != len(a) or len(f)<2 or not all(math.isfinite(v) and v>0 for v in f+a):
        raise ValueError("Need paired positive finite readings")
    if any(b<=a for a,b in zip(f,f[1:])):
        raise ValueError("Frequencies must increase")
    baseline = math.log10(a[0])
    db = [20*(math.log10(v)-baseline) for v in a]
    target = -10*math.log10(2)
    for i in range(1,len(f)):
        if db[i-1] > target and math.isclose(db[i], target, rel_tol=0, abs_tol=1e-12):
            return f[i]
        if db[i]<target<db[i-1]:
            frac = (target-db[i-1])/(db[i]-db[i-1])
            return math.exp(math.log(f[i-1])+frac*(math.log(f[i])-math.log(f[i-1])))
    raise ValueError("Sweep does not bracket a downward -3 dB crossing")
