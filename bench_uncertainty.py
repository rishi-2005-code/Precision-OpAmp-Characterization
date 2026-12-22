"""First-order uncertainty for independent voltage measurements."""
import math

def gain_uncertainty(vin, vout, u_in, u_out):
    if not all(map(math.isfinite,(vin,vout,u_in,u_out))) or vin==0 or min(u_in,u_out)<0:
        raise ValueError("Expected nonzero input and nonnegative uncertainties")
    gain=vout/vin
    return gain, math.hypot(u_out/vin, gain*u_in/vin)

def combined_standard(*components):
    if not components or any(not math.isfinite(v) or v<0 for v in components):
        raise ValueError("Expected nonnegative finite uncertainty components")
    return math.hypot(*components)
