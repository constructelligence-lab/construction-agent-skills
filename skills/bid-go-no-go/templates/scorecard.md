# Bid go / no-go scorecard

Copy this table for each opportunity. Rate each factor **strong**, **neutral** or **weak**, give a one-line
reason, and leave `[confirm]` where you do not know yet. Must-pass factors are marked **MP**: a weak
must-pass is a no-go unless it can be fixed before the bid goes in.

| # | Factor | MP | Rating | Reason (one line, from the facts) |
| --- | --- | --- | --- | --- |
| 1 | Relevant experience on this type of job | | | |
| 2 | People and crews available when it starts | MP | | |
| 3 | Bonding and insurance capacity | MP | | |
| 4 | Cash flow: payment terms, retention, the size of the job against working capital | MP | | |
| 5 | Contract form and risk allocation (LDs, consequential loss, pay-when-paid, design liability) | MP | | |
| 6 | The client: how they pay, how they behave in disputes, whether they have repeat work | | | |
| 7 | Competition and whether they buy on price alone | | | |
| 8 | Strategic value: a new sector, region or client worth investing in | | | |
| 9 | Cost of bidding: estimating hours against the chance of winning | | | |
| 10 | Site, programme and technical risk you can see now | | | |

**Recommendation:** go / go with conditions / no-go

**Decided by:** factor __ and factor __

**Flips if:**

**Questions to answer before committing (with owner):**

1.
2.
3.

---

## CSV layout for `scripts/score.py`

Scores are 1 (weak) to 5 (strong). Weights are relative: they do not need to add up to anything.

```csv
factor,weight,score,must_pass,note
Relevant experience,2,4,no,Three similar schools in five years
Crew availability,3,2,yes,Superintendent free only from May
Bonding capacity,3,4,yes,Uses 30% of remaining capacity
Cash flow,2,3,yes,30-day payment; 5% retention
Contract risk,2,3,yes,Uncapped LDs [confirm]
Client,1,4,no,Pays on time; one previous job
Competition,1,2,no,Six bidders; lowest price wins
Strategic value,1,3,no,
Cost of bidding,1,3,no,About 120 estimating hours
Site and programme risk,2,3,no,Occupied site during term time
```
