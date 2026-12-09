#!/usr/bin/env node
'use strict';
const { install, listSkills, describe, UsageError } = require('../lib/install.js');
const pkg = require('../package.json');

const HELP = `construction-skills ${pkg.version}: install 46 construction agent skills for Claude Code, Codex, Cursor and other agents.

Usage:
  npx @constructelligence/skills install <target> [--only a,b,c] [--dry-run]
  npx @constructelligence/skills list [--json]

Targets:
  claude            ~/.claude/skills            Claude Code, every project
  claude-project    ./.claude/skills            Claude Code, this project only
  codex             ~/.codex/skills             OpenAI Codex CLI ($CODEX_HOME/skills)
  agents-md         ./construction-skills/ plus an index block in ./AGENTS.md (Cursor, Gemini CLI, Copilot and others)
  dir PATH          any folder

Options:
  --only a,b,c      install only these skills (folder names); the skill finder is always included
  --dry-run         show what would happen, change nothing
  -h, --help        this message
  -v, --version

Existing skills with the same name are replaced; nothing else in the target folder is touched.
Skills are CC BY 4.0 drafts a named person signs off. https://constructelligence.co`;

function main(argv) {
  const args = argv.slice();
  const cmd = args.shift();
  if (!cmd || cmd === '-h' || cmd === '--help' || cmd === 'help') { console.log(HELP); return 0; }
  if (cmd === '-v' || cmd === '--version') { console.log(pkg.version); return 0; }
  if (cmd === 'list') {
    const rows = listSkills().map((n) => describe(n));
    if (args.includes('--json')) console.log(JSON.stringify(rows, null, 2));
    else for (const r of rows) console.log(`${r.name.padEnd(42)} ${(r.section || '').slice(0, 38)}`);
    return 0;
  }
  if (cmd !== 'install') throw new UsageError(`unknown command: ${cmd} (try: install, list)`);
  const target = args.shift();
  if (!target || target.startsWith('-')) throw new UsageError('missing target: claude, claude-project, codex, agents-md or dir PATH');
  const opts = { target, only: [], dryRun: false, log: (m) => console.log(m) };
  if (target === 'dir') opts.arg = args.shift();
  while (args.length) {
    const a = args.shift();
    if (a === '--only') { const v = args.shift(); if (!v) throw new UsageError('--only needs a comma list'); opts.only = v.split(',').map((s) => s.trim()).filter(Boolean); }
    else if (a === '--dry-run') opts.dryRun = true;
    else throw new UsageError(`unknown option: ${a}`);
  }
  install(opts);
  return 0;
}

try { process.exitCode = main(process.argv.slice(2)); }
catch (e) { if (e instanceof UsageError) { console.error(e.message); process.exitCode = 2; } else { console.error(e && e.stack || e); process.exitCode = 1; } }
