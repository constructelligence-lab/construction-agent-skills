# Installing the skills

Every skill is a folder with a `SKILL.md` in plain Markdown, so they work in any agent that can read a file.
Pick your tool.

## Claude Code

**As a plugin** (recommended: skills, slash commands and updates in one step):

```text
/plugin marketplace add constructelligence-lab/construction-agent-skills
/plugin install construction@construction-skills
```

**As plain skills**, for every project or one project, with `npx` (see [@constructelligence/skills](../npm)):

```bash
npx @constructelligence/skills install claude
npx @constructelligence/skills install claude-project
```

or with the shell script:

```bash
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- claude
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- claude-project
```

Install only some: add `--only rfi-drafting,daily-report-from-notes,punch-list-from-photos`. The skill finder
is always included.

The plugin adds these slash commands: `/construction` (find a skill), `/rfi`, `/daily-report`,
`/punch-list`, `/minutes`, `/bid-decision`, `/estimate-check`, `/pay-app`, `/notice`, `/jsa`, `/submittal`,
`/render` and `/weekly-report`. Each starts the matching skill with whatever you type after it.

## Claude apps (claude.ai, desktop and mobile)

Download a skill's zip from the [latest release](https://github.com/constructelligence-lab/construction-agent-skills/releases/latest),
or build them yourself with `python3 scripts/package_zips.py`. Then upload it where your Claude plan lets you
add skills (in Settings, under capabilities or skills). Upload `construction-skill-finder.zip` too, so
Claude can route requests between them.

## OpenAI Codex CLI

```bash
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- codex
```

This copies the skills to `~/.codex/skills` (or `$CODEX_HOME/skills`). If your Codex version does not load
skills from there, use the `agents-md` option below.

## Cursor, Gemini CLI, GitHub Copilot and other agents that read AGENTS.md

From the root of your project:

```bash
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- agents-md
```

This copies the skills to `./construction-skills/` and adds an index block to `./AGENTS.md` that tells the
agent which skill to read for which task. Running it again updates the block in place.

- **Gemini CLI** reads `GEMINI.md` by default: add the line `@AGENTS.md` to it, or set `context.fileName` to
  include `AGENTS.md` in your settings.
- **Cursor** and **GitHub Copilot** read `AGENTS.md` in the repository root.

## ChatGPT, Gemini and other chat apps

Create a project, custom GPT or Gem and upload the `SKILL.md` files you want (and their `templates/` and
`references/` files) as knowledge. Add this to its instructions:

> When a request matches one of the uploaded construction skills, follow that skill's SKILL.md: ask for
> the inputs it lists, follow its steps, and respect its guardrails. If unsure, use
> construction-skill-finder first.

Scripts in `scripts/` folders need an environment that can run Python, such as ChatGPT's data analysis
tool.

## Any other agent

Point it at a skill folder, or paste the `SKILL.md`. The format is plain Markdown with YAML front-matter,
following the open Agent Skills layout, so nothing here is tied to one vendor.
