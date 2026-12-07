# Worked example: late design information on a school roof

*Synthetic. The project, dates and analysis results are invented to show the shape of a good answer. The
schedule result came from the user's planner in this scenario; nothing here was computed by the skill.*

## What the user said

> Extension of time under clause 2.26.6 (late information). RFI-062 on roof drain positions asked 2 Feb,
> answer needed by 6 Feb per the RFI, answered 16 Feb: 7 working days late. Notice of delay sent 7 Feb.
> Our planner inserted a fragnet "Await RFI-062 response" (7 days) between "Roof drain set-out" and
> "Membrane install" in programme update 6 (data date 31 Jan). Completion moved from 31 July to 7 August.
> Roof membrane was near-critical, with 2 days of float. Separately, we lost 8 days to wind on the
> membrane later in Feb (our risk under the contract). Mitigation: moved the roofing crew to the
> canopy roof while waiting.

## A good answer

**1. Summary.** Late design information on the roof drain positions (RFI-062) delayed the roof membrane by
seven working days. Analysed in programme update 6, this moves the completion date from 31 July to 7 August.
We seek an extension of time of five working days under clause 2.26.6.

**2. Contract basis.** Clause 2.26.6. Notice of delay given on 7 February, the day after the answer was due.

**3. The event**

| Date | Fact | Record |
| --- | --- | --- |
| 2 Feb | RFI-062 asked for the roof drain positions, answer needed by 6 Feb | RFI-062 |
| 6 Feb | No answer received | RFI register |
| 7 Feb | Notice of delay issued | Notice 01 |
| 7–15 Feb | Membrane installation could not start; roofing crew moved to the canopy roof | Daily reports 7–15 Feb |
| 16 Feb | RFI-062 answered | RFI-062 response |

**4. Method.** Time impact analysis using programme update 6, data date 31 January, the last update
before the event. A fragnet — a short sequence of activities representing the event — "Await RFI-062
response" of 7 working days was inserted between "Roof drain set-out" and "Membrane install".

**5. Effect.** The membrane was near-critical, with 2 days of float (slack before completion is
affected). The 7-day fragnet uses the 2 days of float, puts the membrane on the critical path (the
longest chain of activities, which sets the completion date) and moves completion by 5 working days, from
31 July to 7 August.

**6. Concurrency.** Eight days were lost to wind on the membrane later in February. That delay is at our
risk and occurred after the RFI-062 period, so it is not concurrent with this event. It is excluded from
this analysis and from the extension sought.

**7. Mitigation.** The roofing crew was moved to the canopy roof from 7 to 15 February, so no labour stood idle.

**8. Extension sought.** Five working days, to 7 August. Costs arising from the delay are reserved and will
be submitted separately.

**Coherence check — fix before sending**
- The summary must say five days, not seven. The event was seven days long, but two were absorbed by float.
  *(Corrected above.)*
- Was the wind delay entirely after 16 February? If any wind days fell between 7 and 15 February, they
  overlap the event and must be dealt with as concurrency.
- Attach the fragnet logic and the before and after programme printouts.
