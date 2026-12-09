'use strict';
/* Install the construction agent skills. A Node port of scripts/install.sh, with the same targets, the same options and the
 * same rules: existing skills with the same name are replaced; nothing else in the target folder is touched. */
const fs = require('fs');
const os = require('os');
const path = require('path');

const FINDER = 'construction-skill-finder';
const BEGIN = '<!-- begin:construction-skills -->';
const END = '<!-- end:construction-skills -->';

/** Where the skills inside this package live. Override for tests. */
const skillsRoot = () => process.env.CONSTRUCTION_SKILLS_SRC || path.join(__dirname, '..', 'skills');

function targetDir(target, arg, cwd, env) {
  switch (target) {
    case 'claude': return path.join(os.homedir(), '.claude', 'skills');
    case 'claude-project': return path.join(cwd, '.claude', 'skills');
    case 'codex': return path.join(env.CODEX_HOME || path.join(os.homedir(), '.codex'), 'skills');
    case 'agents-md': return path.join(cwd, 'construction-skills');
    case 'dir': if (!arg) throw new UsageError('usage: install dir PATH'); return path.resolve(cwd, arg);
    default: throw new UsageError(`unknown target: ${target} (try: claude, claude-project, codex, agents-md, dir PATH)`);
  }
}
class UsageError extends Error {}

function listSkills(root = skillsRoot()) {
  return fs.readdirSync(root, { withFileTypes: true }).filter((d) => d.isDirectory() && fs.existsSync(path.join(root, d.name, 'SKILL.md'))).map((d) => d.name).sort();
}

/** Front matter of a skill: name, description, section, tags. */
function describe(name, root = skillsRoot()) {
  const text = fs.readFileSync(path.join(root, name, 'SKILL.md'), 'utf8');
  const m = text.match(/^---\n([\s\S]*?)\n---/);
  const out = { name };
  if (m) for (const line of m[1].split('\n')) { const i = line.indexOf(':'); if (i > 0) out[line.slice(0, i).trim()] = line.slice(i + 1).trim(); }
  return out;
}

/** The index block for AGENTS.md: one line per skill, with the first 160 characters of its description. */
function agentsBlock(names, dest) {
  let block = `${BEGIN}
## Construction skills

When a task matches one of these, read that skill's SKILL.md and follow it. Each one says what to ask
for, the steps, what good output looks like and its guardrails. If unsure which applies, read
construction-skills/${FINDER}/SKILL.md first.
`;
  for (const n of names) {
    const desc = (fs.readFileSync(path.join(dest, n, 'SKILL.md'), 'utf8').split('\n').find((l) => l.startsWith('description: ')) || '').slice('description: '.length).slice(0, 160);
    block += `\n- \`construction-skills/${n}/SKILL.md\` — ${desc}...`;
  }
  return block + `\n${END}`;
}

/**
 * options: { target, arg, only: string[], dryRun, cwd, env, log }
 * Returns { dest, skills, agentsFile? }.
 */
function install(options) {
  const cwd = options.cwd || process.cwd(), env = options.env || process.env, log = options.log || (() => {});
  const dest = targetDir(options.target, options.arg, cwd, env);
  const root = skillsRoot();
  const only = options.only && options.only.length ? options.only : null;
  if (only) {
    const have = new Set(listSkills(root));
    const unknown = only.filter((n) => !have.has(n));
    if (unknown.length) throw new UsageError(`unknown skill${unknown.length > 1 ? 's' : ''}: ${unknown.join(', ')} (run: list)`);
  }
  const names = listSkills(root).filter((n) => !only || n === FINDER || only.includes(n));
  if (!names.length) throw new UsageError('no skills matched --only');
  log(`installing ${names.length} skills into ${dest}`);
  if (options.dryRun) { for (const n of names) log(`  ${n}`); return { dest, skills: names }; }
  fs.mkdirSync(dest, { recursive: true });
  for (const n of names) {
    fs.rmSync(path.join(dest, n), { recursive: true, force: true });
    fs.cpSync(path.join(root, n), path.join(dest, n), { recursive: true });
  }
  const result = { dest, skills: names };
  if (options.target === 'agents-md') {
    const file = path.join(cwd, 'AGENTS.md');
    const block = agentsBlock(names, dest);
    if (fs.existsSync(file) && fs.readFileSync(file, 'utf8').includes(BEGIN)) {
      const text = fs.readFileSync(file, 'utf8');
      const [head, rest] = [text.slice(0, text.indexOf(BEGIN)), text.slice(text.indexOf(BEGIN) + BEGIN.length)];
      const tail = rest.slice(rest.indexOf(END) + END.length);
      fs.writeFileSync(file, head + block + tail);
    } else fs.appendFileSync(file, `\n${block}\n`);
    result.agentsFile = file;
    log(`updated ${file} (Gemini CLI: add '@AGENTS.md' to GEMINI.md, or set context.fileName to AGENTS.md)`);
  }
  log('done. Try: "I need to write an RFI about a slab level that doesn\'t match the drawings"');
  return result;
}

module.exports = { install, listSkills, describe, agentsBlock, targetDir, UsageError, FINDER, BEGIN, END };
