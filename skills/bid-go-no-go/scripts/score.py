#!/usr/bin/env python3
"""Weighted go / no-go score from a scorecard CSV. Standard library only.

Usage:
  python3 score.py scorecard.csv [--go 3.5] [--no-go 2.5]

The CSV needs the columns factor, weight, score, must_pass and note (note may be blank).
Scores run from 1 (weak) to 5 (strong). A must-pass factor scored 2 or lower makes the
result a no-go whatever the total says. Leave a score blank if you cannot rate it yet: it is
reported as unrated and left out of the total, so the total is not quietly flattered.

The bands are a starting point. Agree your own with the people who make the decision, and
treat the score as a way to compare opportunities, not as the decision itself.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

REQUIRED = {"factor", "weight", "score", "must_pass"}


def load(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"{path}: missing columns {sorted(missing)}")
        return list(reader)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--go", type=float, default=3.5, help="weighted score at or above which the band is go")
    parser.add_argument("--no-go", type=float, default=2.5, help="weighted score below which the band is no-go")
    args = parser.parse_args()

    rows = load(args.csv)
    rated, unrated, failed = [], [], []
    for row in rows:
        name = row["factor"].strip()
        raw = (row.get("score") or "").strip()
        if not raw:
            unrated.append(name)
            continue
        try:
            score, weight = float(raw), float(row["weight"])
        except ValueError:
            raise SystemExit(f"{name}: score and weight must be numbers, got {raw!r} and {row['weight']!r}")
        if not 1 <= score <= 5:
            raise SystemExit(f"{name}: score must be between 1 and 5, got {score}")
        rated.append((name, weight, score))
        if row["must_pass"].strip().lower() in {"yes", "y", "true", "1"} and score <= 2:
            failed.append(name)

    total_weight = sum(w for _, w, _ in rated)
    if not total_weight:
        raise SystemExit("no rated factors with a weight above zero")
    weighted = sum(w * s for _, w, s in rated) / total_weight

    print(f"{'factor':<32} {'weight':>6} {'score':>5} {'w x s':>6}")
    for name, weight, score in rated:
        print(f"{name[:32]:<32} {weight:>6g} {score:>5g} {weight * score:>6g}")
    print(f"\nweighted score = {sum(w * s for _, w, s in rated):g} / {total_weight:g} = {weighted:.2f} (1 to 5)")

    if failed:
        band = "no-go: must-pass factor failed (" + ", ".join(failed) + ")"
    elif weighted >= args.go:
        band = "go"
    elif weighted < args.no_go:
        band = "no-go"
    else:
        band = "go with conditions"
    print(f"band = {band}")
    if unrated:
        print(f"unrated, so left out of the total: {', '.join(unrated)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
