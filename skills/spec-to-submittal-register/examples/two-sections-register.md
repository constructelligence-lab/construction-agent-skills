# Worked example: register rows for two sections

*Synthetic. The specification text is invented to show the shape of a good answer. It is not a recorded
model run.*

## What the user said

> Two sections to start with. 05 12 00 Structural steel, 1.3 Submittals: A. shop drawings showing all
> members and connections; B. connection design calculations stamped by an engineer; C. mill certificates;
> D. welder qualifications. Part 3: "submit the erection sequence for review before erection". 09 51 13
> Acoustical ceilings, 1.3: A. product data; B. samples 300 x 300 of each tile; C. reflected ceiling plan
> coordinated with services. 1.8: "provide spare tiles, 2% of each type" (not a submittal). Steel on site
> 2 June, lead time 8 weeks after approval. Ceilings install 1 Sept, lead time 4 weeks. Review period is
> 10 working days (2 weeks); allow one resubmission.

## A good answer

| Section | Clause | Submittal | Type | Needed | Responsible | Date to submit |
| --- | --- | --- | --- | --- | --- | --- |
| 05 12 00 | 1.3.A | Shop drawings: members and connections | Shop drawings | Before fabrication | Steel subcontractor | **10 Mar** |
| 05 12 00 | 1.3.B | Connection design calculations, stamped | Calculations | Before fabrication | Steel subcontractor | **10 Mar** |
| 05 12 00 | 1.3.C | Mill certificates | Certificates | Before installation | Steel subcontractor | With delivery `[confirm]` |
| 05 12 00 | 1.3.D | Welder qualifications | Qualifications | Before fabrication | Steel subcontractor | **10 Mar** |
| 05 12 00 | Part 3 | Erection sequence | Method | Before erection | Steel subcontractor | **5 May** |
| 09 51 13 | 1.3.A | Product data | Product data | Before ordering | Ceilings subcontractor | **7 Jul** |
| 09 51 13 | 1.3.B | Samples 300 × 300, each tile | Samples | Before ordering | Ceilings subcontractor | **7 Jul** |
| 09 51 13 | 1.3.C | Reflected ceiling plan coordinated with services | Shop drawings | Before installation | Ceilings subcontractor, with M&E | **7 Jul** |

**How the dates were worked back** (a 2-week review, plus a 2-week resubmission and review):
- Steel: on site 2 June − 8 weeks lead time = approved by 7 April − 4 weeks = **submit by 10 March**.
- Erection sequence: needed before erection (2 June) − 4 weeks = **5 May**.
- Ceilings: install 1 September − 4 weeks lead time = approved by 4 August − 4 weeks = **submit by 7 July**.

*This assumes the subcontractor revises within the second review period. Add your own allowance for the
time they take to revise.*

**Not a submittal:** 09 51 13 1.8 spare tiles — add it to the closeout list instead.
