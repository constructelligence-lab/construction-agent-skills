# Worked example: a fit-out subcontractor's application 6

*Synthetic. The application is [templates/pay-app.csv](../templates/pay-app.csv), with errors planted on
purpose. The script output is a real run of `scripts/check_pay_app.py`; the review is written to show the
shape of a good answer and is not a recorded model run.*

## What the user said

> We're the main contractor. Drylining sub's application 6 is in, claiming 521,000 earned less retention.
> 5% retention on everything. CO-003 was approved at 18,000. Our site manager reckons the ceilings are about
> half done and no doors are hung yet. Stored materials: they've sent a photo of ceiling tiles in their
> yard, nothing for the doors.

## Script output (abridged)

```text
earned to date             543,000.00  (66.4% of scheduled)
retention                   27,150.00
earned less retention      515,850.00

| 4     | 'previous' 60,000.00 does not match last certificate 55,000.00 | 5,000.00 |
| 8     | billed 117% of scheduled value                                  | 3,000.00 |
| total | claimed 521,000.00; recomputed 515,850.00                       | 5,150.00 |
```

## A good answer

| Line | Issue | Amount at stake | Evidence needed |
| --- | --- | --- | --- |
| Total | The claimed figure is 5,150 more than the recomputed one | 5,150 | Arithmetic: ask for a corrected application |
| 4 | "Previous" is 60,000, but we certified 55,000 last time | 5,000 | Use our certificate |
| 8 | CO-003 billed at 21,000 against 18,000 approved | 3,000 | Cap at the approved value, unless a revised change order is approved |
| 5 | 25,000 stored materials off site, evidenced by one photo | 25,000 | Does the contract allow off-site materials? If so: an invoice, proof of insurance, and the materials marked for this project |
| 6 | Doors: 10,000 of work this period, but no doors hung | 10,000 | What work does the 10,000 cover? |
| 6 | 40,000 of doors stored, with no evidence | 40,000 | Delivery notes, or a site check |
| 1 | Preliminaries at 100% with the job about two-thirds through | Judgement | Check against the agreed preliminaries payment schedule |

**Arithmetic to fix.** With lines 4 and 8 corrected, earned to date is 535,000 and earned less retention is
**508,250** (535,000 × 0.95), against **521,000** claimed: **12,750** comes off before any judgement call.
**Judgement calls needing evidence:** up to **75,000** more (lines 5 and 6). Ceiling *work* billed is 50,000 (42%), which is consistent with
the site manager's "about half done"; the question on line 5 is the stored materials, not progress.

**Note to the subcontractor**

> Thank you for application 6. Before we can certify, please send a corrected application with
> "previous" on line 4 matching our certificate (55,000) and CO-003 at its approved value of 18,000.
> Please also send a description of the work billed on line 6, and
> evidence for the stored materials on lines 5 and 6: delivery notes, invoices and insurance for materials
> held off site. We will certify the amounts supported by the evidence by `[date under the contract]`.
