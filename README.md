<h1 align="center">Construction agent skills</h1>

<p align="center"><strong>46 skills that make Claude Code, Codex, Cursor and other AI agents useful on real construction work</strong></p>

<p align="center"><a href="https://constructelligence-lab.github.io/construction-agent-skills/"><strong>Browse and search the skills →</strong></a> · <a href="docs/install.md">Install guide</a> · <a href="#faq">FAQ</a></p>

<p align="center">Bids · estimates · takeoffs · RFIs · submittals · daily reports · punch lists · schedules and delays · safety · contracts · payment · cost reports · renders · BIM · closeout</p>

<!-- begin:badge -->
![skills](https://img.shields.io/badge/skills-46-1f6feb) ![sections](https://img.shields.io/badge/sections-13-2ea043) ![licence](https://img.shields.io/badge/licence-CC%20BY%204.0-2ea043) ![validated](https://img.shields.io/badge/index-validated%20in%20CI-6e7781)
<!-- end:badge -->

<p align="center"><img src="docs/demo-rfi.svg" alt="Illustrative session: the agent loads the rfi-drafting skill, asks one question, and drafts RFI-047 with a proposed answer and the impact if late" width="100%"></p>

Each skill tells the agent what to ask you for, the steps to follow, what a good answer looks like, and
what it must never do (invent a rate, a code requirement, a clause number or a load). Every one comes with
a worked example, and the ones that involve arithmetic come with a script that checks it.

<p align="center"><strong>If this saves you an afternoon, a ⭐ helps other people in construction find it.</strong></p>

## Quick start: install construction skills for Claude Code, Codex or Cursor

**Claude Code** — skills, slash commands and updates in one step:

```text
/plugin marketplace add constructelligence-lab/construction-agent-skills
/plugin install construction@construction-skills
```

**Any agent, one line** (Claude Code, Codex, or an `AGENTS.md` index for Cursor, Gemini CLI and Copilot):

```bash
npx @constructelligence/skills install claude      # or: claude-project | codex | agents-md | dir PATH
```

or, without Node:

```bash
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- claude
#                                                                                         or: codex | claude-project | agents-md | dir PATH
```

**Claude apps:** download a skill's zip from the [latest release](https://github.com/constructelligence-lab/construction-agent-skills/releases/latest)
and upload it. ChatGPT, Gemini and others: see [docs/install.md](docs/install.md).

### Then just ask

You do not need to name a skill. Describe the job, and the agent picks the right one:

| You type | Skill that runs |
| --- | --- |
| "The slab level doesn't match the drawings, draft an RFI" | `rfi-drafting` |
| "Write today's daily report from my voice notes" | `daily-report-from-notes` |
| "Make a snag list from my walk-round photos" | `punch-list-from-photos` |
| "We got an ITT for a 6M school — should we bid it?" | `bid-go-no-go` |
| "Sanity check my estimate before Friday" + a CSV | `unit-rate-sanity-check` (runs a script) |
| "Check the drylining sub's pay app before we certify" | `pay-application-check` (runs a script) |
| "Level these three drylining bids against the scope" | `subcontract-scope-gap-check` |
| "Review this shop drawing submittal against the spec" | `submittal-review` |
| "We need to give notice of delay under clause 2.17" | `notice-letter-draft` |
| "Not sure — what can you help with on my project?" | `construction-skill-finder` |

Or use a slash command in Claude Code: `/construction`, `/rfi`, `/daily-report`, `/punch-list`, `/minutes`,
`/bid-decision`, `/estimate-check`, `/pay-app`, `/notice`, `/jsa`, `/submittal`, `/render`, `/weekly-report`.

## Why these construction AI skills work

- **They ask before they write.** Inputs are plain questions, and the agent asks only for what you have
  not already given it.
- **They do not invent the numbers that matter.** Rates, loads, code requirements, clause numbers and dates
  are left as marked blanks for you to fill, never guessed.
- **They show you a good answer.** Every skill has a synthetic worked example, so you know what to expect,
  and so does the agent.
- **They check the arithmetic with code.** Estimates, pay applications and bid scoring run through
  standard-library Python scripts with sample files, not mental maths.
- **They know their limits.** Every skill ends with guardrails: who signs it off, and what never gets pasted in.
- **They are tested.** CI checks every skill's structure, links, examples and scripts, and runs
  [86 trigger queries](evals/) to make sure the descriptions carry the words people actually use.

<p align="center"><img src="docs/how-skills-work.svg" alt="How a skill is selected and used" width="100%"></p>

## All construction agent skills, by section

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg">
    <img src="assets/skills-light.svg" alt="46 agent skills across 13 sections" width="100%">
  </picture>
</p>

<!-- begin:index -->
### Start here

*Not sure which skill you need? Describe the task and this one picks it.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Construction skill finder**](skills/construction-skill-finder/SKILL.md)<br>`construction-skill-finder` | You have a construction task and do not know which skill fits, or you want to see what is available. | `index` `router` `help` |

### Preconstruction

*Qualifying work, framing the programme, finding risk before you price it.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Bid qualification: go or no-go**](skills/bid-go-no-go/SKILL.md)<br>`bid-go-no-go` | An invitation to bid lands and you need a defensible recommendation before you spend a week estimating it. | `bidding` `risk` `preconstruction` |
| [**Constructability risk review of a drawing set**](skills/constructability-risk-review/SKILL.md)<br>`constructability-risk-review` | You are pricing or planning a job and want a structured list of buildability questions before the bid goes in. | `preconstruction` `drawings` `risk` |
| [**Programme and sequencing options**](skills/programme-and-sequencing-options/SKILL.md)<br>`programme-and-sequencing-options` | You have a target completion date and a rough scope, and you want the plausible sequencing options on the table before you build a CPM schedule. | `preconstruction` `programme` `sequencing` |

### Estimating and takeoff

*Sanity checks, pricing narratives, takeoff review and value engineering.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Unit rate sanity check**](skills/unit-rate-sanity-check/SKILL.md)<br>`unit-rate-sanity-check` | An estimate is nearly finished and you want a second pair of eyes on whether the rates and quantities hang together — before the bid goes in, not after. | `estimating` `pricing` `review` |
| [**Takeoff review checklist**](skills/takeoff-review-checklist/SKILL.md)<br>`takeoff-review-checklist` | A takeoff has been produced — by a person, by software, or by one of the tools in our [open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools) list — and it needs a review that is actually systematic. | `takeoff` `quantities` `quality` |
| [**Change order pricing narrative**](skills/change-order-pricing-narrative/SKILL.md)<br>`change-order-pricing-narrative` | The numbers are agreed internally and now need to be presented so they are hard to argue with — typically for a priced change that a client or a subcontractor will scrutinise. | `change-orders` `commercial` `pricing` |
| [**Productivity assumption stress test**](skills/productivity-assumption-stress-test/SKILL.md)<br>`productivity-assumption-stress-test` | An estimate depends on production rates you have assumed rather than measured, and you want to know how much of the margin is riding on them. | `productivity` `labour` `risk` |
| [**Value engineering options**](skills/value-engineering-options/SKILL.md)<br>`value-engineering-options` | The estimate is over budget and you need savings options that cut cost without quietly cutting value, each with its downside and who must agree. | `value-engineering` `cost` `design` |

### Architecture and design

*Briefs, specifications, code topics and design review.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Design brief from a client conversation**](skills/design-brief-from-conversation/SKILL.md)<br>`design-brief-from-conversation` | You have come out of a client meeting with scattered notes and need a written brief that the client can confirm or correct before design work starts. | `brief` `client` `architecture` |
| [**Specification section draft**](skills/specification-section-draft/SKILL.md)<br>`specification-section-draft` | You need a first draft of a specification section structure so you are editing rather than staring at an empty document — with the understanding that the technical content is yours, not the model's. | `specification` `documentation` `quality` |
| [**Code and accessibility checklist for a design review**](skills/code-and-accessibility-checklist/SKILL.md)<br>`code-and-accessibility-checklist` | You want a structured set of compliance questions to work through for a design, recognising that the model does not know your local code and must not be treated as knowing it. | `code` `accessibility` `compliance` |
| [**Design review agenda that finds problems**](skills/design-review-agenda/SKILL.md)<br>`design-review-agenda` | You are running a design or coordination review and want an agenda that surfaces conflicts rather than walking through the drawings in order. | `coordination` `meetings` `design` |

### Visualisation and rendering

*Image prompts, iteration and critique before a client sees it.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Photorealistic exterior render prompt**](skills/photorealistic-exterior-render/SKILL.md)<br>`photorealistic-exterior-render` | You need a client-ready exterior visual quickly, before the model is advanced enough for a proper render, or to explore a façade direction. | `rendering` `visualisation` `marketing` |
| [**Interior render: iteration prompt**](skills/interior-render-iteration/SKILL.md)<br>`interior-render-iteration` | The first interior image is close but wrong — the light, the proportions or the materials — and you want to change one thing at a time rather than regenerate from scratch. | `rendering` `interior` `iteration` |
| [**Render critique before it goes to the client**](skills/render-critique-before-client/SKILL.md)<br>`render-critique-before-client` | You are about to send a visual to a client and want a hard critique first — one that finds the things an architect, a planner or a contractor would spot immediately. | `rendering` `review` `presentation` |

### Engineering

*Structural and MEP sense checks, with an engineer and never instead of one.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Structural load path sanity check**](skills/load-path-sanity-check/SKILL.md)<br>`load-path-sanity-check` | You are preparing for a coordination or value-engineering discussion and want the obvious load path and stability questions on the table. | `structure` `review` `engineering` |
| [**MEP coordination and clash triage**](skills/mep-coordination-clash-triage/SKILL.md)<br>`mep-coordination-clash-triage` | You have a clash report or a coordination problem list and need to decide which clashes matter, in what order to resolve them, and who should move. | `mep` `coordination` `bim` |

### Scheduling and planning

*Narratives, look-aheads and time impact analysis for delay claims.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Schedule narrative for the owner**](skills/schedule-narrative-for-owner/SKILL.md)<br>`schedule-narrative-for-owner` | The monthly schedule update is done and needs the narrative section: what moved, why, what you are doing about it, and what you need — without excuses and without jargon. | `schedule` `reporting` `communication` |
| [**Three-week lookahead constraint sweep**](skills/lookahead-constraint-sweep/SKILL.md)<br>`lookahead-constraint-sweep` | You are building the next three-week lookahead and want to remove constraints before they stop work, rather than reporting them after the fact. | `lookahead` `field` `planning` |
| [**Delay and time impact narrative**](skills/delay-time-impact-narrative/SKILL.md)<br>`delay-time-impact-narrative` | A delay event has hit the programme and you need the time impact analysis written up as an extension of time submission a reviewer can follow and test. | `delay` `eot` `claims` |
| [**Weekly progress report**](skills/weekly-progress-report/SKILL.md)<br>`weekly-progress-report` | The client wants a weekly update that will be forwarded to their board: the week's progress, the problems and the decisions you need from them, in two pages, built from the records rather than from memory. | `reporting` `progress` `client` |

### Site and field operations

*Turning field notes, photos and meetings into records somebody can act on.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Daily report from messy field notes**](skills/daily-report-from-notes/SKILL.md)<br>`daily-report-from-notes` | The day's notes are a mix of texts, voice-note reminders and scribbles, and the report needs to be written before you go home — with the facts intact and nothing invented. | `field` `records` `daily-report` |
| [**RFI drafting that gets answered**](skills/rfi-drafting/SKILL.md)<br>`rfi-drafting` | Something on site does not match the drawings and you need an RFI that is clear enough to be answered first time, with the schedule impact stated. | `rfi` `documents` `coordination` |
| [**Meeting minutes and action log**](skills/meeting-minutes-and-action-log/SKILL.md)<br>`meeting-minutes-and-action-log` | A meeting is over and you need minutes with decisions, actions, owners and dates, and a running action log that carries open items forward. | `meetings` `minutes` `actions` |
| [**Punch list from site photos and notes**](skills/punch-list-from-photos/SKILL.md)<br>`punch-list-from-photos` | You have walked an area with a phone and a notepad and need a punch list each subcontractor can act on without phoning you to ask what you meant. | `punch-list` `quality` `handover` |

### Quality, documents and closeout

*Submittals, drawing control, inspection plans and the handover file.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Closeout and O&M checklist**](skills/closeout-and-om-checklist/SKILL.md)<br>`closeout-and-om-checklist` | Handover is approaching and you need every closeout deliverable — O&M manuals, as-builts, warranties, certificates, training — listed with an owner and a status. | `closeout` `handover` `documents` |
| [**Defect and warranty claim response**](skills/defect-and-warranty-claim-response/SKILL.md)<br>`defect-and-warranty-claim-response` | A defect report or warranty claim has arrived after handover, and before anyone promises to fix it or refuses, you need to know whether it is a defect, whose it is, and what the contract and warranties say. | `defects` `warranty` `aftercare` |
| [**Drawing revision and title block check**](skills/drawing-revision-check/SKILL.md)<br>`drawing-revision-check` | A new drawing issue has arrived and you need to reconcile it against the register, catch superseded sheets and query revisions that are not explained. | `drawings` `revisions` `document-control` |
| [**Inspection and test plan**](skills/inspection-and-test-plan/SKILL.md)<br>`inspection-and-test-plan` | You need an inspection and test plan that puts the specification's inspections and tests in build order, with hold and witness points and the records each produces. | `quality` `itp` `inspection` |
| [**Specification to submittal register**](skills/spec-to-submittal-register/SKILL.md)<br>`spec-to-submittal-register` | You need the submittal register built from the specification, with every required submittal and the date it must go in to protect the programme. | `submittals` `specification` `procurement` |
| [**Submittal review**](skills/submittal-review/SKILL.md)<br>`submittal-review` | A submittal has arrived and you need it checked against the specification and drawings, with every deviation found and review comments ready to send. | `submittals` `specification` `quality` |

### Safety and compliance

*Task-specific safety documents and method statements, written with a competent person.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Job safety analysis from a task description**](skills/jsha-from-task-description/SKILL.md)<br>`jsha-from-task-description` | You are preparing a task-specific safety analysis and want a structured first draft to edit with the crew, rather than starting from a template that says nothing about this job. | `safety` `jsha` `field` |
| [**Toolbox talk from a real near miss**](skills/toolbox-talk-from-near-miss/SKILL.md)<br>`toolbox-talk-from-near-miss` | Something nearly went wrong on this site and you want a five-minute talk that lands with the crew, rather than a generic briefing they have heard ten times. | `safety` `training` `briefing` |
| [**Method statement draft**](skills/method-statement-draft/SKILL.md)<br>`method-statement-draft` | You need a method statement for a specific activity that describes how this crew will do this job, not a generic template with the job name changed. | `method-statement` `rams` `planning` |
| [**Site safety inspection report**](skills/site-safety-inspection-report/SKILL.md)<br>`site-safety-inspection-report` | Your site walk notes and photos need to become a report with ratings, actions, owners and dates, or the next inspection will find the same things. | `safety` `inspection` `audit` |

### Contracts and commercial

*Notices, contract reviews, payment, buyout and cost forecasting, drafted for review.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Contract risk review preparation**](skills/contract-risk-review/SKILL.md)<br>`contract-risk-review` | A contract or subcontract is on your desk and you want the risk topics organised before it goes to your lawyer, so the expensive hours are spent on judgement rather than on reading out loud. | `contracts` `risk` `commercial` |
| [**Notice letter draft**](skills/notice-letter-draft/SKILL.md)<br>`notice-letter-draft` | An event has occurred and the contract requires written notice under a specific clause, within a time limit. | `notices` `claims` `correspondence` |
| [**Cost-to-complete forecast**](skills/cost-to-complete-forecast/SKILL.md)<br>`cost-to-complete-forecast` | It is month end and you need the cost-to-complete forecast, the estimate at completion and the margin, with the movement since last month explained. | `cost-report` `forecast` `commercial` |
| [**Pay application check**](skills/pay-application-check/SKILL.md)<br>`pay-application-check` | A payment application has landed — your subcontractor's, or your own before it goes to the client — and it needs checking before anyone signs it. | `payment` `commercial` `review` |
| [**Subcontract scope gap check and bid levelling**](skills/subcontract-scope-gap-check/SKILL.md)<br>`subcontract-scope-gap-check` | You have subcontractor quotes that look nothing alike and need them levelled against the scope, with gaps between packages and clarification questions. | `procurement` `scope` `buyout` |
| [**Subcontractor prequalification**](skills/subcontractor-prequalification/SKILL.md)<br>`subcontractor-prequalification` | You need to check whether a subcontractor can handle a package before they are invited to bid or awarded the work. | `procurement` `prequalification` `risk` |

### Business development

*Case studies, proposals and the writing that wins the next job.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**Project case study from the facts**](skills/case-study-from-facts/SKILL.md)<br>`case-study-from-facts` | You have finished a job worth writing about and need a case study for the website, a proposal or a prequalification pack — without inventing anything and without breaching confidentiality. | `marketing` `case-study` `bd` |
| [**Tailoring a proposal to the client's actual concerns**](skills/proposal-tailoring/SKILL.md)<br>`proposal-tailoring` | You have a standard proposal structure and a specific client, and you want the document to answer what *they* are worried about instead of repeating your company history. | `proposals` `bidding` `bd` |

### Automation and analysis

*For the person who would rather script it than retype it.*

| Skill | Use it when | Tags |
| --- | --- | --- |
| [**IFC data extraction script**](skills/ifc-data-extraction-script/SKILL.md)<br>`ifc-data-extraction-script` | You need a repeatable way to pull data out of IFC models — quantities, spaces, properties — instead of clicking through them, and you would rather review code than write the boilerplate. | `ifc` `bim` `python` `automation` |
| [**Job cost analysis in Python or pandas**](skills/job-cost-analysis-in-python/SKILL.md)<br>`job-cost-analysis-in-python` | Your accounting system will give you a job cost export but not the analysis you want, and the work is repetitive enough to script rather than rebuild in a spreadsheet every month. | `job-cost` `python` `analysis` `automation` |

<!-- end:index -->

## FAQ

### What are construction agent skills?

Folders of instructions that teach an AI agent such as Claude Code, Codex or Cursor how to do a specific construction task: what to ask for, the steps, what a good answer looks like and what it must never do. Each one has a worked example, and some include templates and scripts.

### Can AI write an RFI, a daily report or a punch list?

Yes, as a draft for a person to review. The rfi-drafting, daily-report-from-notes and punch-list-from-photos skills turn notes and photos into documents in the usual formats, and mark anything unclear for confirmation instead of inventing it.

### Which AI tools do the skills work with?

Claude Code (as a plugin with slash commands), the Claude apps (as uploaded skills), OpenAI Codex, and any agent that reads AGENTS.md, including Cursor, Gemini CLI and GitHub Copilot. The files are plain Markdown, so they also work as knowledge files in ChatGPT and Gemini.

### Will the AI make up rates, code requirements or clause numbers?

The skills are written to stop that. They leave rates, loads, code requirements, clause numbers and dates as marked blanks for you to fill, and the arithmetic in estimates and pay applications is checked by scripts rather than by the model.

### Are the skills free to use commercially?

Yes. They are released under CC BY 4.0: adapt them to your trades, regions and contract forms and use them commercially, with credit to Constructelligence.

### Is it safe to paste project information into an AI tool?

Use a business tier whose terms exclude your data from training, and follow your company's rules on what may be shared. Never paste contracts under negotiation, bid pricing, personal data or anything under an NDA. Every skill ends with guardrails for its own subject.

## Anatomy of a skill (SKILL.md format)

<p align="center"><img src="docs/skill-anatomy.svg" alt="Anatomy of a SKILL.md" width="100%"></p>

```text
skills/rfi-drafting/
├── SKILL.md                  name, description, inputs, steps, good output, follow-ups, guardrails
├── examples/                 a synthetic worked example: what the user said, and a good answer
├── templates/                forms and CSV layouts the output fills (some skills)
├── references/               checklists and rules of thumb the agent reads when it needs them (some skills)
└── scripts/                  standard-library Python for the arithmetic (some skills)
```

| Part | Why it is there |
| --- | --- |
| `name` and `description` | The description is the only text an agent sees before choosing a skill, so it carries the trigger words. A vague description means the skill never runs |
| **Inputs to collect** | Plain questions. This is what stops the agent inventing a project size, a rate or a clause reference |
| **Instructions** | The steps, in order, including which template or script to use |
| **What good output looks like** | How to tell a useful answer from a fluent one |
| **Worked example** | A synthetic input and a good answer, so the shape is clear |
| **Follow-ups** and **Guardrails** | How to sharpen the answer, what never gets pasted in, and who signs it off |

## Coverage

<p align="center"><img src="docs/skill-map.svg" alt="Map of all skills by section" width="100%"></p>

## How it is built and tested

The first 28 skills started life in the
[construction prompts library](https://github.com/constructelligence-lab/construction-prompts). Since 2.0
they are maintained here by hand, written for agents rather than for pasting into a chat. The prompt
library stays the copy-and-paste version.

```bash
python3 scripts/build_index.py      # index, README tables, finder table, badge
python3 scripts/make_graphics.py    # diagrams, read from the index
python3 scripts/validate.py         # structure, plain-English inputs, examples, links, scripts
python3 scripts/check_triggers.py   # descriptions carry the words people use
python3 scripts/package_zips.py     # one zip per skill, for upload
python3 scripts/build_site.py       # the website: a page per skill, sitemap, llms.txt
python3 scripts/make_social_preview.py  # the 1280x640 social card, from the index
```

CI runs all of these on every push, runs each bundled script on its sample file, tests the installer, and
fails if a generated file was not committed. Every push to main rebuilds the
[website](https://constructelligence-lab.github.io/construction-agent-skills/), and pushing a `v*` tag
builds the zips and publishes a release.
See the [changelog](CHANGELOG.md).

## Ground rules

- **A person owns every output.** These skills produce drafts. Nothing goes to a client, an owner, a
  subcontractor or a regulator without a named reviewer.
- **Never paste** contracts under negotiation, pricing or bid strategy, personal or medical data,
  anything under an NDA, or anything a client has asked you to protect.
- **Verify anything factual** — quantities, dates, clause references, code sections and figures — against
  the source document.
- **Use a business tier** with terms that exclude your data from model training, and a written company rule
  on what may be pasted. Skills do not change what your AI tool does with your data; your tool's terms do.
- **Professional work stays professional.** Structural and MEP skills are sense checks, not calculations.
  Safety skills are written with a competent person. Commercial skills are drafted for your lawyer to
  review, not instead of it.

## Contributing

The most useful contributions come from people who do the work:
[request a skill](https://github.com/constructelligence-lab/construction-agent-skills/issues/new?template=skill_request.md),
[report a skill that missed](https://github.com/constructelligence-lab/construction-agent-skills/issues/new?template=skill_feedback.md),
or add the way you would phrase a request to [evals/triggers.jsonl](evals/triggers.jsonl).
To add a skill, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

**CC BY 4.0.** Adapt them for your trades, regions, contract forms and house style, and use them
commercially. Credit Constructelligence and link to the licence.

<!-- begin:family -->
## More from Constructelligence

Open construction resources from the same team, all maintained alongside this one:

| Repository | What it is |
| --- | --- |
| [AI in construction](https://github.com/constructelligence-lab/ai-in-construction) | A practical guide to AI in construction: what works today, what the data has to look like, the risks, and a 90-day plan. |
| [Construction data migration](https://github.com/constructelligence-lab/construction-data-migration) | A guide and toolkit for moving a contractor between systems, and proving nothing was lost. |
| [Construction project records](https://github.com/constructelligence-lab/construction-project-records) | Open schemas, templates and a checker for RFIs, submittals, change events, daily reports and punch lists. |
| [Construction reference data](https://github.com/constructelligence-lab/construction-data) | Cost codes, units, waste factors, pay units, trade sequence, glossary and metric formulas in CSV. |
| [Construction reference MCP server](https://github.com/constructelligence-lab/construction-mcp) | An offline MCP server that gives AI assistants construction reference data and calculators. |
| [Construction prompts](https://github.com/constructelligence-lab/construction-prompts) | 28 prompts for ChatGPT, Claude and Gemini, from bid go/no-go to notice letters. |
| [Open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools) | Open source software for BIM, CAD, scheduling and site work, verified against the GitHub API. |
| [Revit MCP server](https://github.com/constructelligence-lab/revit-mcp) | Connect Autodesk Revit to Claude, Cursor and any MCP client: read the model, render photoreal pictures with Blender, export PDF/IFC/glTF. Read-only until you allow writes. |
| [bim2data](https://github.com/constructelligence-lab/bim2data) | Convert IFC, DXF and DWG to Excel, CSV, JSON, SQLite and GLB, with quantity take-off, cost estimates, data-quality and IDS checks, model diff and an MCP server. MIT. |

<!-- end:family -->

## Related on constructelligence.co

- [open models, datasets and tools](https://constructelligence.co/open-source/)
- [construction intelligence, defined](https://constructelligence.co/guides/construction-intelligence/)

---

*Maintained by [Constructelligence](https://constructelligence.co) — building the AI infrastructure for
construction.*
