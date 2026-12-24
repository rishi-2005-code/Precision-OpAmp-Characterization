"""CSV analysis only. The experimenter must specify the capture origin."""
import argparse
import csv
import json
import math

from bench_metrics import dc_gain, bandwidth


COLUMNS = {
    "dc": ("input_V", "output_V"),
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
    args = parser.parse_args()
    try:
        x, y = read_pairs(args.csv, COLUMNS[args.kind])
        if args.kind == "dc":
            gain, offset = dc_gain(x, y)
            result = {"gain_V_per_V": gain, "intercept_V": offset}
        else:
            result = {"bandwidth_Hz": bandwidth(x, y)}
        print(json.dumps({"origin_declared": args.origin, "samples": len(x), **result},
                         allow_nan=False))
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
