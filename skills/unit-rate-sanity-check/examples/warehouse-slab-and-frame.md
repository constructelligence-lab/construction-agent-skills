# Worked example: warehouse slab, frame and cladding

*Synthetic. The estimate is [templates/estimate.csv](../templates/estimate.csv), with errors planted on
purpose. The script output below is a real run of `scripts/check_rates.py` on that file; the review
that follows is written to show the shape of a good answer and is not a recorded model run.*

## What the user said

> Sanity check this before it goes in on Friday. 4,200 m² distribution warehouse, single storey, portal
> frame. Measured from the tender drawings rev C. Excludes external works and drainage. All-in labour
> rates. Prices taken last month, no escalation.

## Script output

```text
14 lines, total 2,068,655.50
lump sums carry 185,000.00 (9% of the total)

| line 7 (03 30 00)  | qty x rate = 14,880.00 but total says 1,488.00 | Edge formwork |
| line 10 (05 12 00) | description repeats line 8: possible double count | Structural steel |
| line 11 (05 12 00) | zero or negative value (qty 0, rate 22) | Intumescent paint |
| line 2 (03 30 00)  | rate 68.50/m2 is far from the median of other m2 lines | fine if different work |
| all lines          | unit written 2 ways: m2, sq m | standardise |
| all lines          | unit written 2 ways: ea, nr | standardise |
```

## A good answer

| Line | What looks wrong | Why it matters | What to check |
| --- | --- | --- | --- |
| 10 | Structural steel appears twice: 182 t at 2,950 | Overstates the bid by **536,900**, enough to lose it | Delete the duplicate, then check the tonnage against the steel schedule |
| 7 | Edge formwork total is 1,488; the arithmetic gives 14,880 | Understates by **13,392** | Fix the formula in the source sheet; check other lines that use the same formula |
| 11 | Intumescent paint has a zero quantity | Either excluded or forgotten; fire protection to a warehouse frame is often required | Check the fire strategy, then measure it or write the exclusion down |
| — | No cranage or access equipment for steel erection | Often left out when steel is priced as supply and erect from a supplier quote | Confirm the steel quote includes cranage |
| — | Roof panel area (4,350 m²) is only 3.5% over the slab area | A pitched roof plus overhangs is usually larger | Re-measure from the roof plan at rev C |
| 2, 3 | Slab and mesh in m² against m², fine, but written two ways | Not a cost error, but it hides mistakes in totals | Standardise the units |

**Corrected total, before scope changes:** 2,068,655.50 − 536,900 + 13,392 = **1,545,147.50**.

**Three figures to check against your own data before Friday:** the steel rate per tonne, the slab rate
per m² including the power float, and the preliminaries lump sum, which is 12% of the corrected total.

*Whether any of these rates are right for your region is for your own cost data to say, not this review.*
