"""CSV analysis only; provenance must be supplied by the experimenter."""
import argparse
import csv
import json
from bench_metrics import dc_gain, bandwidth

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("kind",choices=["dc","ac"])
    p.add_argument("csv")
    p.add_argument("--origin",required=True,choices=["measured","simulated"])
    a=p.parse_args()
    with open(a.csv,newline="",encoding="utf-8") as f:
        rows=list(csv.DictReader(f))
    if a.kind=="dc":
        gain,offset=dc_gain([float(r["input_V"]) for r in rows],[float(r["output_V"]) for r in rows])
        result={"gain_V_per_V":gain,"intercept_V":offset}
    else:
        result={"bandwidth_Hz":bandwidth([float(r["frequency_Hz"]) for r in rows],[float(r["amplitude_V"]) for r in rows])}
    print(json.dumps({"origin_declared":a.origin,"samples":len(rows),**result},allow_nan=False))
if __name__=="__main__":
    main()
