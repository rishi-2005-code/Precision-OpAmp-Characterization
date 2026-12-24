"""CSV analysis only. The experimenter must specify the capture origin."""
import argparse
import csv
import json
import math

from bench_metrics import dc_gain, bandwidth
from step_metrics import timing


COLUMNS = {
    "dc": ("input_V", "output_V"),
    "step": ("time_s", "output_V"),
    "ac": ("frequency_Hz", "amplitude_V"),
}


def read_pairs(path, columns):
    """Read two named columns, tolerating a spreadsheet BOM and extra metadata."""
    x, y = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, strict=True)
        names = reader.fieldnames or []
        if len(set(names)) != len(names):
            raise ValueError("duplicate CSV header")
        for column in columns:
            if column not in names:
                raise ValueError(f"missing column {column}")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"line {reader.line_num}: wrong number of fields")
            for column, readings in zip(columns, (x, y)):
                try:
                    value = float(row[column])
                    if not math.isfinite(value):
                        raise ValueError
                except ValueError as exc:
                    raise ValueError(f"line {reader.line_num}: expected a finite {column}") from exc
                readings.append(value)
    if len(x) < 2:
        raise ValueError("at least two sample rows required")
    return x, y


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=COLUMNS)
    parser.add_argument("csv")
    parser.add_argument("--origin", required=True, choices=["measured", "simulated"])
    parser.add_argument("--initial-v", type=float)
    parser.add_argument("--final-v", type=float)
    parser.add_argument("--fraction", type=float, help="settling band as a fraction of the step")
    args = parser.parse_args()
    if args.kind == "step":
        if args.initial_v is None or args.final_v is None:
            parser.error("step requires --initial-v and --final-v")
    elif any(v is not None for v in (args.initial_v, args.final_v, args.fraction)):
        parser.error("voltage endpoints and settling fraction apply only to step captures")
    try:
        x, y = read_pairs(args.csv, COLUMNS[args.kind])
        if args.kind == "dc":
            gain, offset = dc_gain(x, y)
            result = {"gain_V_per_V": gain, "intercept_V": offset}
        elif args.kind == "step":
            fraction = 0.001 if args.fraction is None else args.fraction
            result = timing(x, y, args.initial_v, args.final_v, fraction)
            result.update(initial_V=args.initial_v, final_V=args.final_v, fraction=fraction)
        else:
            result = {"bandwidth_Hz": bandwidth(x, y)}
        print(json.dumps({"origin_declared": args.origin, "samples": len(x), **result},
                         allow_nan=False))
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
