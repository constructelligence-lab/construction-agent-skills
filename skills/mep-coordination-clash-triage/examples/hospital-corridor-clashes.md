# Worked example: hospital corridor clashes

*Synthetic. The clash report is invented to show the shape of a good answer. It is not a recorded model
run, and no real model was checked.*

## What the user said

> Navisworks clash run on level 2 east corridor: 412 clashes. Mostly ductwork against cable tray, sprinkler
> pipe against duct, drainage against beams. Void is 900 mm from soffit to ceiling. Medical gases run
> along the corridor too. The specification gives drainage and medical gas priority. Level 2 east first
> fix starts in three weeks.

## A good answer

**Grouped results**

| Group | Results | Real or artefact | Moves | Why | If fixed in the field | Decide by |
| --- | --- | --- | --- | --- | --- | --- |
| A. Supply duct vs cable tray, gridlines 4 to 11 | 186 | Real, but one problem: the tray and the duct are modelled at the same level for 40 m | Cable tray drops 150 mm | Duct is larger and fixed by the air-handling unit; the tray is easier to move | A crew re-hanging tray over 40 m, and the tray then clashes with ceiling grid hangers | Next week's meeting |
| B. Sprinkler branch vs duct | 97 | About 70 are tolerance hits (insulation touching), and about 27 are real at duct crossings | Sprinkler branches rise over the duct | Small pipe; sprinkler head positions are not affected | Cutting and re-fitting branches after the pressure test | 2 weeks |
| C. Drainage vs steel beams | 54 | Real: falls cannot be maintained under the beams at gridlines 7 to 9 | Nothing can move cheaply; needs a beam penetration or a re-route | Gravity drainage has priority under the specification and cannot rise | Core drilling a steel beam on site is not acceptable without the engineer | **This week** |
| D. Medical gas vs cable tray | 41 | Real | Cable tray | Medical gas has priority under the specification, and its separation from electrical services is specified | Rework of a medical gas installation after testing | Next week's meeting |
| E. Hangers and sleeves | 34 | Artefact: hangers and sleeves the installer allows for | — | — | — | Filter from the next run |

**The five to resolve this week:** C (drainage, needs the structural engineer), A (the 186 results that
are one problem), D (medical gas separation), the sprinkler crossings in B, and agreeing the filter for E.

**The pattern.** Groups A, B and D all happen because nobody has agreed which layer of the 900 mm void each
service gets. An agreed service zone drawing for the corridor would remove most of this list before the
next run.
