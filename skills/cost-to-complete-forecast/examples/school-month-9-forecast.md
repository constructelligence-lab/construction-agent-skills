# Worked example: month 9 forecast with a margin fade

*Synthetic. The figures are invented to show the shape of a good answer. It is not a recorded model run.*

## What the user said

> Contract sum 6,500,000, approved changes 140,000, pending changes 95,000. Cost lines (budget / committed /
> spent / my cost to complete):
> Groundworks 820k / 845k / 845k / 0
> Frame 1,150k / 1,150k / 1,120k / 30k
> Envelope 980k / 1,010k / 640k / 370k
> M&E 1,600k / 1,580k / 700k / 880k
> Finishes 900k / 610k / 120k / 780k
> Prelims 610k / 400k / 470k / 160k
> Last month the EAC total was 6,040k.

## A good answer

| Line | Budget | Committed | Spent | Cost to complete | EAC | Variance | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Groundworks | 820 | 845 | 845 | 0 | 845 | −25 | Final |
| Frame | 1,150 | 1,150 | 1,120 | 30 | 1,150 | 0 | |
| Envelope | 980 | 1,010 | 640 | 370 | 1,010 | −30 | |
| M&E | 1,600 | 1,580 | 700 | 880 | 1,580 | +20 | |
| Finishes | 900 | 610 | 120 | 780 | 900 | 0 | Two-thirds committed; check the uncommitted 290 |
| Prelims | 610 | 400 | 470 | 160 | 630 | −20 | **Spent is above committed** (70 uncommitted spend) |
| **Total** | **6,060** | | **3,895** | **2,220** | **6,115** | **−55** | |

*All figures in thousands. Cost to complete is the user's figure on every line.*

**Forecast margin**

| | Revenue | Cost | Margin |
| --- | --- | --- | --- |
| Without pending changes | 6,640 | 6,115 | **525 (7.9%)** |
| With pending changes | 6,735 | 6,115 | **620 (9.2%)** |

**Movement since last month.** EAC is up 75 (6,040 → 6,115). This report does not include last month's
figures by line, so the movement cannot be split between lines `[send last month's lines]`. The lines over
budget now are groundworks (−25, final), envelope (−30, committed above budget) and prelims (−20).

**Look at first**
1. Prelims: 470 spent against 400 committed, and 160 still to go. Is the 160 consistent with the time
   left on the programme?
2. Finishes: 290 uncommitted. Is the 780 to complete based on quotes or on the budget?
3. Envelope: 370 to complete on a package committed at 1,010 — is there anything left to buy, or is it all
   with the subcontractor?

**Risks and opportunities:** none given. Pending changes (95) are shown separately, not in the forecast.
