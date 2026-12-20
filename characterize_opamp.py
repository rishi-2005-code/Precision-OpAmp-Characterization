"""AI-assisted educational single-pole op-amp model; not a TI vendor model."""
import csv, json
import math
from numbers import Real
from pathlib import Path
import numpy as np
OUT = Path(__file__).resolve().parent
A0 = 1e5
SR = 20e6  # V/s, illustrative

def response(gain, gbw, temp):
    # This model represents non-inverting closed-loop gains only.
    try:
        valid = all(isinstance(v, Real) and not isinstance(v, (bool, np.bool_))
                    and math.isfinite(v) for v in (gain, gbw, temp))
    except OverflowError:
        valid = False
    if not valid or gain < 1 or gbw <= 0:
        raise ValueError("Expected finite gain >= 1, positive GBW and finite temperature")
    gain, gbw, temp = map(float, (gain, gbw, temp))
    beta = 1/gain
    dc = A0/(1+A0*beta)
    bw = (gbw/A0)*(1+A0*beta)
    offset = 5e-6 + (temp-25)*0.2e-6  # illustrative signed drift
    if not math.isfinite(bw) or bw <= 0 or not math.isfinite(bw*200) or bw/100 == 0:
        raise ValueError("Bandwidth outside the numerical range")
    f = np.geomspace(bw/100, bw*100, 401)
    h = dc/(1+1j*f/bw)
    measured = f[np.argmin(np.abs(np.abs(h)/dc-1/np.sqrt(2)))]
    dt = 1/(bw*200)
    duration = max(12/(2*np.pi*bw), 2/SR)*3
    if not math.isfinite(duration) or duration / dt > 1_000_000:
        raise ValueError("Requested transient exceeds the numerical sample budget")
    t = np.arange(0, duration, dt)
    y = np.zeros_like(t)
    target = 1.0
    factor = -np.expm1(-2*np.pi*bw*dt)
    for i in range(1,len(y)):
        y[i]=y[i-1]+np.clip((target-y[i-1])*factor,-SR*dt,SR*dt)
    slew = np.max(np.diff(y))/dt
    settled = np.flatnonzero(np.abs(y-target)<=0.001)
    assert settled.size
    settling = t[settled[0]]
    assert abs(measured/bw-1)<0.015
    assert slew <= SR*(1+1e-10)
    assert abs(y[-1]-target)<0.001
    assert 0<dc<gain
    return dict(gain=gain,gbw_Hz=gbw,temperature_C=temp,dc_gain=dc,bandwidth_Hz=measured,input_offset_uV=offset*1e6,output_offset_uV=offset*dc*1e6,peak_slew_V_per_us=slew/1e6,settling_0p1_us=settling*1e6)

def main():
    rows=[response(g,b,t) for g in (1,10,100) for b in (8e6,10e6,12e6) for t in (-40,25,125)]
    with (OUT/'sweep.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    nominal=next(r for r in rows if r['gain']==10 and r['gbw_Hz']==10e6 and r['temperature_C']==25)
    result={'conditions':len(rows),'assertions_per_condition':5,'total_assertions_passed':len(rows)*5,'nominal_gain10':nominal,'evidence':'behavioral simulation only'}
    (OUT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__': main()
