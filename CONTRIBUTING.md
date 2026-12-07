# Contributing to construction-agent-skills

Thanks for looking. This repository is a set of agent skills for construction. The best contributions come
from people who do the work: a site manager's phrasing of a request, an estimator's list of what gets
missed, a quantity surveyor's correction to an example.

## Ways to help

- **Request a skill.** Use the [request-a-skill form](https://github.com/constructelligence-lab/construction-agent-skills/issues/new?template=skill_request.md):
  say the task, what you start with and what you want at the end.
- **Report a miss.** If a skill did not load when it should have, or its output was wrong, use the
  [skill feedback form](https://github.com/constructelligence-lab/construction-agent-skills/issues/new?template=skill_feedback.md).
- **Add trigger queries.** Add lines to `evals/triggers.jsonl` in the words you would actually type. This
  is the easiest useful pull request.
- **Improve an example or a reference.** Fix a figure, add a trap that catches people out, name a regional
  term.
- **Add a skill.** See below.

## Adding a skill

1. Create `skills/<name>/SKILL.md`, with `name` matching the folder. Copy the shape of an existing skill:
   front-matter, **Inputs to collect** (plain questions), **Instructions** (steps for the agent), **What
   good output looks like**, **Follow-ups**, a link to the worked example, and **Guardrails**.
2. Write the `description` by hand: what it does, then "Use when ..." with the words and abbreviations
   people actually use. It is the only text an agent sees before choosing a skill.
3. Add a synthetic worked example in `skills/<name>/examples/`. Say at the top that it is synthetic.
4. Add templates, references or a standard-library script if they make the output better. Scripts must
   run on a sample file you include, and never call the network.
5. Add at least two queries to `evals/triggers.jsonl`.
6. Run:

   ```bash
   python3 scripts/build_index.py      # index, README tables, finder table, badge
   python3 scripts/make_graphics.py    # diagrams
   python3 scripts/validate.py         # structure, links, examples, scripts
   python3 scripts/check_triggers.py   # descriptions carry the trigger words
   ```

## House rules

- **Honest over impressive.** If something is untested, approximate or a judgement call, say so.
- **Never invent the numbers that matter.** Skills leave blanks for rates, loads, code requirements, clause
  numbers and dates rather than filling them.
- **No confidential material.** Examples are synthetic. Redact project names, client names, prices and
  contracts.
- **Sources.** Where a figure, rule or claim comes from somewhere, link it.
- **Licence.** By contributing you agree your work is released under this repository's licence (see `LICENSE`).

Questions are welcome as issues. See also the [code of conduct](CODE_OF_CONDUCT.md).
