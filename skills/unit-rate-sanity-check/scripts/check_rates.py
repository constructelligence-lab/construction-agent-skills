#!/usr/bin/env python3
"""Mechanical checks on an estimate or priced bill of quantities. Standard library only.

Usage:
  python3 check_rates.py estimate.csv [--tolerance 0.005] [--outlier 3]

Columns: code, description, quantity, unit, rate, and optionally total. Money columns may contain
currency symbols and thousands separators.

What it checks:
  - quantity x rate against the stated total
  - blank, zero or negative quantities and rates
  - the same unit written different ways (m2, sq m, SM) and similar descriptions measured in
    different units
  - duplicated descriptions
  - rates far from the median of lines that share a unit and a cost-code division
  - the share of the total carried in lump sums

What it cannot check: whether a rate is right for your market, or whether scope is missing. That
needs a person, and your own data.
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

UNIT_ALIASES = {
    "m2": {"m2", "m²", "sqm", "sq m", "sq.m", "sm"},
    "m3": {"m3", "m³", "cum", "cu m", "cu.m"},
    "m": {"m", "lm", "lin m", "rm"},
    "sf": {"sf", "sq ft", "ft2", "ft²", "sqft"},
    "cy": {"cy", "cu yd", "yd3", "yd³"},
    "lf": {"lf", "lin ft", "ft"},
    "ea": {"ea", "no", "nr", "each", "pcs", "pc"},
    "ls": {"ls", "lump sum", "item", "sum"},
    "t": {"t", "tonne", "tonnes", "ton", "tons"},
    "hr": {"hr", "hrs", "hour", "hours", "mh", "manhour"},
}
LOOKUP = {alias: canon for canon, aliases in UNIT_ALIASES.items() for alias in aliases}


def money(value: str) -> float | None:
    text = re.sub(r"[^\d.\-]", "", value or "")
    if text in {"", "-", ".", "-."}:
        return None
    return float(text)


def unit(value: str) -> str:
    raw = (value or "").strip().lower()
    return LOOKUP.get(raw, raw)


def division(code: str) -> str:
    digits = re.sub(r"\D", "", code or "")
    return digits[:2] if digits else (code or "").split(".")[0].strip()


def stem(description: str) -> str:
    words = re.findall(r"[a-z]+", (description or "").lower())
    return " ".join(w for w in words if len(w) > 3)[:40]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--tolerance", type=float, default=0.005, help="relative tolerance on quantity x rate")
    parser.add_argument("--outlier", type=float, default=3.0, help="flag rates this many times above or below the group median")
    args = parser.parse_args()

    with args.csv.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = {f.strip().lower() for f in reader.fieldnames or []}
        missing = {"code", "description", "quantity", "unit", "rate"} - fields
        if missing:
            raise SystemExit(f"{args.csv}: missing columns {sorted(missing)}")
        rows = [{k.strip().lower(): (v or "").strip() for k, v in row.items() if k} for row in reader]

    findings: list[tuple[str, str, str]] = []
    grand = lump = 0.0
    groups: dict[tuple[str, str], list[tuple[str, float]]] = defaultdict(list)
    units_by_stem: dict[str, set[str]] = defaultdict(set)
    seen: dict[str, str] = {}
    raw_units: dict[str, set[str]] = defaultdict(set)

    for n, row in enumerate(rows, start=2):
        ref = f"line {n} ({row.get('code') or 'no code'})"
        qty, rate, total = money(row["quantity"]), money(row["rate"]), money(row.get("total", ""))
        u = unit(row["unit"])
        raw_units[u].add(row["unit"].strip())
        if qty is None or rate is None:
            findings.append((ref, "blank quantity or rate", row["description"]))
            continue
        if qty <= 0 or rate <= 0:
            findings.append((ref, f"zero or negative value (qty {qty:g}, rate {rate:g})", row["description"]))
        computed = qty * rate
        if total is not None and abs(computed - total) > max(1.0, abs(total) * args.tolerance):
            findings.append((ref, f"qty x rate = {computed:,.2f} but total says {total:,.2f}", row["description"]))
        line_total = total if total is not None else computed
        grand += line_total
        if u == "ls":
            lump += line_total
        else:
            groups[(division(row["code"]), u)].append((ref, rate))
        key = stem(row["description"])
        if key:
            units_by_stem[key].add(u)
            if key in seen:
                findings.append((ref, f"description repeats {seen[key]}: possible double count", row["description"]))
            else:
                seen[key] = ref

    for (div, u), members in groups.items():
        if len(members) < 3:
            continue
        median = statistics.median(rate for _, rate in members)
        for ref, rate in members:
            if median and (rate > median * args.outlier or rate < median / args.outlier):
                findings.append((ref, f"rate {rate:,.2f}/{u} is far from the median {median:,.2f}/{u} of other {u} lines in division {div or '?'}", "fine if it is different work; check if it should be similar"))

    for u, spellings in raw_units.items():
        if len(spellings) > 1:
            findings.append(("all lines", f"unit written {len(spellings)} ways: {', '.join(sorted(spellings))}", "standardise before totalling"))
    for key, units in units_by_stem.items():
        if len(units) > 1:
            findings.append(("similar descriptions", f"'{key}' is measured in {', '.join(sorted(units))}", "check the measurement basis"))

    print(f"{len(rows)} lines, total {grand:,.2f}")
    if grand:
        print(f"lump sums carry {lump:,.2f} ({lump / grand:.0%} of the total)")
    if not findings:
        print("no mechanical problems found. Scope and market checks still need a person.")
        return 0
    print(f"\n{len(findings)} finding(s):\n")
    print("| Where | What looks wrong | Note |")
    print("| --- | --- | --- |")
    for where, what, note in findings:
        print(f"| {where} | {what} | {note} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
