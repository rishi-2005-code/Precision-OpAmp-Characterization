"""Step timing from an already captured output waveform."""
import math

def timing(time_s, output_v, initial_v, final_v, fraction=0.001):
    t, y = list(time_s), list(output_v)
    if len(t)!=len(y) or len(t)<2 or not all(map(math.isfinite,t+y+[initial_v,final_v,fraction])):
        raise ValueError("Need finite paired samples")
    if any(b<=a for a,b in zip(t,t[1:])) or initial_v==final_v or not 0<fraction<1:
        raise ValueError("Invalid time grid, step or tolerance")
    # Interpolate elapsed times before subtracting the crossing instants.
    # Adding a fractional interval to a large timestamp can round it away.
    t = [stamp - t[0] for stamp in t]
    if not math.isfinite(t[-1]):
        raise ValueError("Observation duration outside floating-point range")
    step = final_v-initial_v
    if not math.isfinite(step):
        raise ValueError("Step amplitude outside floating-point range")
    z = [(v-initial_v)/step for v in y]
    if not all(map(math.isfinite,z)):
        raise ValueError("Normalized waveform outside floating-point range")
    def crossing(level):
        if z[0]>=level:
            return None
        for i in range(1,len(z)):
            if z[i-1]<level<=z[i]:
                return t[i-1]+(t[i]-t[i-1])*(level-z[i-1])/(z[i]-z[i-1])
        return None
    lo, hi = crossing(.1), crossing(.9)
    outside = [i for i,v in enumerate(z) if abs(v-1)>fraction]
    first = outside[-1]+1 if outside else 0
    return {"rise_s": None if lo is None or hi is None else hi-lo,
            "settling_s": None if first>=len(t) else t[first],
            "observed_until_s": t[-1]}
