# Worked example: monthly variance report

*Synthetic. The export layout is invented to show the shape of a good answer. The script has not been run
against a real ledger for this example; test it on your own export.*

## What the user said

> Export from our accounting system, CSV: job_no, cost_code, cost_type (L/M/S/E/O), budget, actual_to_date,
> committed, pct_complete (PM's estimate, per job and cost code). I want: by job and cost code, variance and
> percent spent, flag anything over 90% spent with under 80% complete. Job numbers sometimes come through
> as 2401 and sometimes as 02401.

## A good answer

```python
"""Monthly job cost variance report. pandas + standard library only.

Usage: python variance.py export.csv summary.csv
"""
import sys

import pandas as pd

EXPECTED = ["job_no", "cost_code", "cost_type", "budget", "actual_to_date", "committed", "pct_complete"]


def main(path, out):
    raw = pd.read_csv(path, dtype=str)
    missing = set(EXPECTED) - set(raw.columns)
    if missing:
        sys.exit(f"export format changed: missing columns {sorted(missing)}")
    total_in = len(raw)

    df = raw.copy()
    # Job numbers: '2401' and '02401' are the same job. Strip leading zeros.
    df["job_no"] = df["job_no"].str.strip().str.lstrip("0")
    # Money and percentages arrive as text, sometimes with commas.
    for col in ["budget", "actual_to_date", "committed", "pct_complete"]:
        df[col] = pd.to_numeric(df[col].str.replace(",", ""), errors="coerce")

    excluded = []
    blank_code = df["cost_code"].isna() | (df["cost_code"].str.strip() == "")
    excluded.append(("blank cost code", df[blank_code]))
    dupes = df.duplicated(keep="first") & ~blank_code
    excluded.append(("exact duplicate row", df[dupes]))
    df = df[~blank_code & ~dupes]

    g = df.groupby(["job_no", "cost_code"], as_index=False).agg(
        budget=("budget", "sum"),
        actual=("actual_to_date", "sum"),
        committed=("committed", "sum"),
        pct_complete=("pct_complete", "max"),  # one PM estimate per job and code; max ignores blanks
    )
    g["variance"] = g["budget"] - g["actual"]            # positive = under budget so far
    g["pct_spent"] = g["actual"] / g["budget"] * 100      # blank where budget is zero
    g["flag"] = (g["pct_spent"] > 90) & (g["pct_complete"] < 80)
    g.to_csv(out, index=False)

    print(f"rows in: {total_in}")
    for reason, rows in excluded:
        amount = rows["actual_to_date"].sum()
        print(f"excluded {len(rows)} row(s), {amount:,.2f} actual: {reason}")
    analysed = len(df)
    print(f"rows analysed: {analysed}  (check: {analysed} + {sum(len(r) for _, r in excluded)} = {total_in})")
    print(f"actual in export: {pd.to_numeric(raw['actual_to_date'].str.replace(',', ''), errors='coerce').sum():,.2f}")
    print(f"actual analysed:  {g['actual'].sum():,.2f}")
    print(f"\nflagged (over 90% spent, under 80% complete): {int(g['flag'].sum())}")
    print(g[g["flag"]][["job_no", "cost_code", "budget", "actual", "pct_spent", "pct_complete"]].to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
```

**For a finance person to confirm**
- Does `actual_to_date` include accruals, or only posted invoices? If only posted, recent work is understated.
- Is `committed` the full order value, or the uncommitted remainder? This changes forecasts built on it.
- Is retention in `actual_to_date` gross or net?
- Rows with a blank cost code are excluded and their value printed: they need coding, not deleting.
