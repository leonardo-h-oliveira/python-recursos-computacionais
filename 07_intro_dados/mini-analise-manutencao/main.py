"""Summarize fictional maintenance events with pandas."""

import argparse
from math import isfinite
from pathlib import Path

import pandas as pd

COLUMNS = {"machine", "outcome", "downtime_min"}
OUTCOMES = {"normal", "failure"}
EXAMPLE_CSV = Path(__file__).with_name("events.csv")


def load_events(path):
    data = pd.read_csv(path, dtype={"machine": "string", "outcome": "string"})
    missing = COLUMNS - set(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}.")
    if data.empty:
        raise ValueError("The CSV has no events.")

    data = data.copy()
    data["machine"] = data["machine"].str.strip()
    if data["machine"].isna().any() or (data["machine"] == "").any():
        raise ValueError("Every event must have a machine name.")
    if not data["outcome"].isin(OUTCOMES).all():
        raise ValueError("The outcome must be normal or failure.")

    minutes = pd.to_numeric(data["downtime_min"], errors="coerce")
    if minutes.isna().any() or not minutes.map(isfinite).all() or (minutes < 0).any():
        raise ValueError("downtime_min must contain finite, non-negative numbers.")
    data["downtime_min"] = minutes
    return data


def summarize_by_machine(data):
    """Count events and failures, total the downtime, and calculate each machine's rate."""
    flagged_data = data.assign(failed=data["outcome"].eq("failure"))
    summary = flagged_data.groupby("machine", as_index=False).agg(
        events=("outcome", "size"),
        failures=("failed", "sum"),
        total_downtime_min=("downtime_min", "sum"),
    )
    summary["failure_rate_pct"] = (summary["failures"] / summary["events"] * 100).round(1)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=EXAMPLE_CSV, help="Optional path to a CSV")
    args = parser.parse_args()
    try:
        summary = summarize_by_machine(load_events(args.csv))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
