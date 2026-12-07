# Changelog

## 2.0.0 — 2026-12-07

The skills are now written for agents rather than generated from prompts, and there are 15 more of them.

**New skills (15)**

- *Start here:* `construction-skill-finder` — describe the task, and it picks and starts the right skill.
- *Quality, documents and closeout (new section):* `submittal-review`, `spec-to-submittal-register`,
  `drawing-revision-check`, `inspection-and-test-plan`, `closeout-and-om-checklist`.
- *Site:* `punch-list-from-photos`, `meeting-minutes-and-action-log`.
- *Scheduling:* `delay-time-impact-narrative`.
- *Safety:* `method-statement-draft`.
- *Estimating:* `value-engineering-options`.
- *Commercial:* `pay-application-check` (with a script), `subcontract-scope-gap-check`,
  `subcontractor-prequalification`, `cost-to-complete-forecast`.

**Every skill, rewritten**

- Hand-written descriptions with the words people actually use, so agents pick the right skill. On the
  lexical trigger check, the share of test queries that rank the expected skill first went from 88%
  (old descriptions, 28 skills) to 99% (new descriptions, 43 skills).
- Inputs are plain questions instead of `{{placeholders}}`, and the agent asks only for what is missing.
- Instructions are steps for the agent, not a prompt to paste.
- Every skill has a synthetic worked example showing the shape of a good answer.

**Deeper skills**

- `bid-go-no-go`: scorecard template, factor guide, weighted scoring script with must-pass factors.
- `unit-rate-sanity-check`: script that finds arithmetic errors, duplicates, unit mix-ups and outlier rates;
  common-omissions reference.
- `photorealistic-exterior-render`: prompt template with per-tool syntax, camera and light guide, material
  vocabulary.
- `daily-report-from-notes`: report template, and what makes a daily report useful as evidence.
- `rfi-drafting`: RFI form, register layout, follow-up timeline and when an RFI also needs a notice.
- `pay-application-check`: script that recomputes a schedule of values, retention and the claimed total.

**Easier to use**

- 12 slash commands in the Claude Code plugin: `/construction`, `/rfi`, `/daily-report`, `/punch-list`,
  `/minutes`, `/bid-decision`, `/estimate-check`, `/pay-app`, `/notice`, `/jsa`, `/submittal`, `/render`.
- One-line installer for Claude Code, Codex, any folder, or an `AGENTS.md` index for Cursor, Gemini CLI and
  Copilot. Install guide for every tool in `docs/install.md`.
- One zip per skill on each GitHub release, for the Claude apps.

**Quality checks in CI**

- Validator: hand-written descriptions, plain-English inputs, a worked example per skill, no broken links,
  scripts that compile, finder table in sync.
- Trigger check (`scripts/check_triggers.py`) against 86 queries in `evals/triggers.jsonl`.
- Bundled scripts run on their sample files; installer and zip build tested.
- Fixed: the README index had drifted from the files, which had been failing CI since 1 December.

## 1.0.0 — 2026-09-24

First release: 28 skills across 11 sections, generated from the construction prompts library.
