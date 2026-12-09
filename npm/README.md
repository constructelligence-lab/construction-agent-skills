# @constructelligence/skills

**Install 46 construction agent skills in one line**, for Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot and any agent that reads `SKILL.md` or `AGENTS.md`.

```bash
npx @constructelligence/skills install claude
```

The skills cover the paperwork and judgement calls of a construction job: RFIs, submittals, pay applications, daily reports, punch lists, delay and time-impact narratives, method statements, safety inspections, bid go/no-go, estimate checks, change-order pricing, subcontractor prequalification, closeout and warranty claims, and more. Each is a plain Markdown `SKILL.md` that says what to ask for, the steps, what good output looks like and its guardrails. This package is the [construction-agent-skills](https://github.com/constructelligence-lab/construction-agent-skills) repository, installed by `npx` instead of a shell script.

## Install

| You use | Run | It copies the skills to |
| --- | --- | --- |
| Claude Code, every project | `npx @constructelligence/skills install claude` | `~/.claude/skills` |
| Claude Code, this project | `npx @constructelligence/skills install claude-project` | `./.claude/skills` |
| OpenAI Codex CLI | `npx @constructelligence/skills install codex` | `~/.codex/skills` (or `$CODEX_HOME/skills`) |
| Cursor, Gemini CLI, Copilot | `npx @constructelligence/skills install agents-md` | `./construction-skills/`, plus an index block in `./AGENTS.md` |
| Anywhere else | `npx @constructelligence/skills install dir PATH` | the folder you name |

Options:

- `--only rfi-drafting,daily-report-from-notes` installs just those (the skill finder is always included).
- `--dry-run` shows what would happen and changes nothing.
- `npx @constructelligence/skills list` shows the skills (`--json` for scripts).

Existing skills with the same name are replaced. Nothing else in the target folder is touched. Running `agents-md` again updates its block in `AGENTS.md` in place and leaves the rest of the file alone.

Claude Code users can also install the repository as a plugin, which adds slash commands (`/rfi`, `/daily-report`, `/pay-app` and others) and updates: see the [install guide](https://github.com/constructelligence-lab/construction-agent-skills/blob/main/docs/install.md).

## Then just ask

> *I need to write an RFI about a slab level that doesn't match the drawings.*

The agent finds the matching skill, asks only for what is missing, and produces a draft.

## What the skills are, and are not

- **Drafts a named person signs off.** They do not replace a contract review, an engineer's calculation or a competent person's judgement. Each skill's guardrails say so.
- **Every skill ships a worked example** with synthetic figures. Treat any number in an example as an illustration.
- **Triggering is checked.** On the repository's trigger check, the expected skill ranked first for 100% of 92 test queries. That is a lexical check on the descriptions, not a measure of how a model behaves on your task.

## Is this the same as the shell installer?

Yes, and a test proves it: the package's tests run the repository's `scripts/install.sh` and this installer on the same skills and require identical folders and an identical `AGENTS.md` block. Use whichever you prefer.

## Licence

The skills are **[CC BY 4.0](LICENSE)**: use, adapt and share them, including commercially, with credit to Constructelligence. The small installer (`bin/`, `lib/`) is [MIT](LICENSE-MIT). Made by [Constructelligence](https://constructelligence.co). Issues and corrections are welcome on [GitHub](https://github.com/constructelligence-lab/construction-agent-skills/issues).
