#!/usr/bin/env python3
"""Recompute a payment application's schedule of values. Standard library only.

Usage:
  python3 check_pay_app.py payapp.csv --retention 5 [--stored-retention 5] [--claimed-total 123456]

Columns:
  item, description, scheduled_value, previous, this_period, stored
optional:
  previous_certified   the amount certified last time for this line, to check 'previous' against
  claimed_to_date      the completed-and-stored-to-date figure the applicant wrote, to check the arithmetic

Money columns may contain currency symbols and thousands separators.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path


def money(value: str | None) -> float:
    text = re.sub(r"[^\d.\-]", "", value or "")
    return float(text) if text not in {"", "-", "."} else 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--retention", type=float, required=True, help="retention percent on completed work")
    parser.add_argument("--stored-retention", type=float, help="retention percent on stored materials (default: same)")
    parser.add_argument("--claimed-total", type=float, help="the total earned less retention that the applicant claimed")
    args = parser.parse_args()
    stored_rate = args.retention if args.stored_retention is None else args.stored_retention

    with args.csv.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        need = {"item", "description", "scheduled_value", "previous", "this_period", "stored"}
        missing = need - {f.strip() for f in reader.fieldnames or []}
        if missing:
            raise SystemExit(f"{args.csv}: missing columns {sorted(missing)}")
        rows = list(reader)

    findings = []
    totals = dict(scheduled=0.0, previous=0.0, this=0.0, stored=0.0, work=0.0)
    print(f"{'item':<6} {'scheduled':>12} {'to date':>12} {'%':>6} {'balance':>12}")
    for row in rows:
        item = row["item"].strip()
        sched, prev, this, stored = (money(row[k]) for k in ("scheduled_value", "previous", "this_period", "stored"))
        work = prev + this
        to_date = work + stored
        pct = to_date / sched * 100 if sched else 0.0
        totals["scheduled"] += sched
        totals["previous"] += prev
        totals["this"] += this
        totals["stored"] += stored
        totals["work"] += work
        print(f"{item:<6} {sched:>12,.2f} {to_date:>12,.2f} {pct:>5.0f}% {sched - to_date:>12,.2f}")

        if sched and to_date > sched + 0.005:
            findings.append((item, f"billed {pct:.0f}% of scheduled value", to_date - sched))
        if this < 0:
            findings.append((item, "negative this period: work billed before has been reduced", -this))
        if "previous_certified" in row and row["previous_certified"].strip():
            cert = money(row["previous_certified"])
            if abs(cert - prev) > 0.005:
                findings.append((item, f"'previous' {prev:,.2f} does not match last certificate {cert:,.2f}", prev - cert))
        if "claimed_to_date" in row and row["claimed_to_date"].strip():
            claimed = money(row["claimed_to_date"])
            if abs(claimed - to_date) > 0.005:
                findings.append((item, f"to-date written as {claimed:,.2f}; previous + this + stored = {to_date:,.2f}", claimed - to_date))

    retention = totals["work"] * args.retention / 100 + totals["stored"] * stored_rate / 100
    earned = totals["work"] + totals["stored"]
    print()
    print(f"scheduled value            {totals['scheduled']:>14,.2f}")
    print(f"completed work to date     {totals['work']:>14,.2f}")
    print(f"stored materials           {totals['stored']:>14,.2f}")
    print(f"earned to date             {earned:>14,.2f}  ({earned / totals['scheduled']:.1%} of scheduled)" if totals["scheduled"] else "")
    print(f"retention                  {retention:>14,.2f}  ({args.retention:g}% work, {stored_rate:g}% stored)")
    print(f"earned less retention      {earned - retention:>14,.2f}")
    print("(subtract the total of previous certificates to get the amount due this period)")
    if args.claimed_total is not None and abs(args.claimed_total - (earned - retention)) > 0.005:
        findings.append(("total", f"claimed {args.claimed_total:,.2f}; recomputed {earned - retention:,.2f}", args.claimed_total - (earned - retention)))

    if findings:
        print(f"\n{len(findings)} finding(s):\n")
        print("| Item | Issue | Amount |")
        print("| --- | --- | --- |")
        for item, issue, amount in findings:
            print(f"| {item} | {issue} | {amount:,.2f} |")
    else:
        print("\nno arithmetic findings. Progress and evidence still need a person.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
