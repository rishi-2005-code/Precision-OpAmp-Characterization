"""Ideal noninverting closed-loop gain bounds; no finite open-loop gain model."""
import math

def gain_bounds(rf, rg, rf_tol, rg_tol):
    if not all(map(math.isfinite,(rf,rg,rf_tol,rg_tol))):
        raise ValueError("finite inputs required")
    if rf <= 0 or rg <= 0 or not 0 <= rf_tol < 1 or not 0 <= rg_tol < 1:
        raise ValueError("positive resistors and fractional tolerance in [0,1) required")
    return (1+rf/rg, 1+rf*(1-rf_tol)/(rg*(1+rg_tol)),
            1+rf*(1+rf_tol)/(rg*(1-rg_tol)))

if __name__ == "__main__":
    nominal, low, high = gain_bounds(9000,1000,.001,.001)
    print(f"Ideal nominal={nominal:.6f}, bounds=[{low:.6f}, {high:.6f}]")
