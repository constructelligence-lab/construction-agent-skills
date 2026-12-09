/* The npm installer against the shell installer it ports: same targets, same result, on the same skills. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { mkdtempSync, readFileSync, readdirSync, existsSync, writeFileSync, mkdirSync, rmSync, statSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const require = createRequire(import.meta.url);
const here = dirname(fileURLToPath(import.meta.url));
const pkgRoot = join(here, '..');
const repoRoot = join(pkgRoot, '..');
const { install, listSkills, describe, BEGIN, END, FINDER } = require('../lib/install.js');
const tmp = () => mkdtempSync(join(tmpdir(), 'skills-test-'));
const tree = (d, base = d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? tree(join(d, e.name), base) : [join(d, e.name).slice(base.length) + ':' + statSync(join(d, e.name)).size]).sort();
const cli = (args, opts = {}) => spawnSync(process.execPath, [join(pkgRoot, 'bin', 'construction-skills.js'), ...args], { encoding: 'utf8', ...opts });

test('the package carries every skill the repository has, and the same files', () => {
  const repo = readdirSync(join(repoRoot, 'skills')).sort();
  assert.deepEqual(listSkills(), repo);
  assert.equal(repo.length, 46);
  assert.deepEqual(tree(join(pkgRoot, 'skills')), tree(join(repoRoot, 'skills')).filter((x) => !x.includes('__pycache__')));
});

test('install dir: identical to the shell installer, file for file', () => {
  const a = tmp(), b = tmp();
  assert.equal(install({ target: 'dir', arg: a }).skills.length, 46);
  const sh = spawnSync('bash', [join(repoRoot, 'scripts', 'install.sh'), 'dir', b], { encoding: 'utf8' });
  assert.equal(sh.status, 0, sh.stderr);
  assert.deepEqual(tree(a), tree(b));
});

test('--only installs the named skills and always the finder; unknown names are refused', () => {
  const d = tmp();
  const r = install({ target: 'dir', arg: d, only: ['rfi-drafting', 'punch-list-from-photos'] });
  assert.deepEqual(readdirSync(d).sort(), [FINDER, 'punch-list-from-photos', 'rfi-drafting']);
  assert.equal(r.skills.length, 3);
  assert.throws(() => install({ target: 'dir', arg: tmp(), only: ['no-such-skill'] }), /unknown skill: no-such-skill/);
});

test('--dry-run changes nothing', () => {
  const d = join(tmp(), 'never');
  install({ target: 'dir', arg: d, dryRun: true });
  assert.equal(existsSync(d), false);
});

test('only skills of the same name are replaced; other files in the folder are left alone', () => {
  const d = tmp();
  mkdirSync(join(d, 'rfi-drafting')); writeFileSync(join(d, 'rfi-drafting', 'stale.txt'), 'old');
  writeFileSync(join(d, 'my-own-skill.md'), 'mine');
  install({ target: 'dir', arg: d, only: ['rfi-drafting'] });
  assert.equal(existsSync(join(d, 'rfi-drafting', 'stale.txt')), false, 'a same-named skill is replaced');
  assert.equal(readFileSync(join(d, 'my-own-skill.md'), 'utf8'), 'mine', 'other files survive');
});

test('claude-project and agents-md land where they say; agents-md writes and then updates AGENTS.md in place', () => {
  const cwd = tmp();
  const r = install({ target: 'claude-project', cwd, only: ['rfi-drafting'] });
  assert.equal(r.dest, join(cwd, '.claude', 'skills'));
  assert.ok(existsSync(join(cwd, '.claude', 'skills', 'rfi-drafting', 'SKILL.md')));

  const proj = tmp();
  writeFileSync(join(proj, 'AGENTS.md'), '# My project\n\nKeep this.\n');
  install({ target: 'agents-md', cwd: proj, only: ['rfi-drafting'] });
  let md = readFileSync(join(proj, 'AGENTS.md'), 'utf8');
  assert.ok(md.startsWith('# My project\n\nKeep this.\n'));
  assert.equal(md.split(BEGIN).length - 1, 1);
  assert.match(md, /construction-skills\/rfi-drafting\/SKILL\.md` — /);
  assert.ok(existsSync(join(proj, 'construction-skills', 'rfi-drafting', 'SKILL.md')));
  install({ target: 'agents-md', cwd: proj, only: ['rfi-drafting', 'daily-report-from-notes'] });
  md = readFileSync(join(proj, 'AGENTS.md'), 'utf8');
  assert.equal(md.split(BEGIN).length - 1, 1, 'run twice: still one block');
  assert.equal(md.split(END).length - 1, 1);
  assert.match(md, /daily-report-from-notes/);
  assert.ok(md.startsWith('# My project\n\nKeep this.\n'));
});

test('agents-md block matches the shell installer line for line', () => {
  const a = tmp(), b = tmp();
  install({ target: 'agents-md', cwd: a, only: ['rfi-drafting'] });
  const sh = spawnSync('bash', [join(repoRoot, 'scripts', 'install.sh'), 'agents-md', '--only', 'rfi-drafting'], { encoding: 'utf8', cwd: b });
  assert.equal(sh.status, 0, sh.stderr);
  assert.equal(readFileSync(join(a, 'AGENTS.md'), 'utf8'), readFileSync(join(b, 'AGENTS.md'), 'utf8'));
});

test('codex honours CODEX_HOME', () => {
  const home = tmp();
  const r = install({ target: 'codex', env: { CODEX_HOME: home }, only: ['rfi-drafting'] });
  assert.equal(r.dest, join(home, 'skills'));
  assert.ok(existsSync(join(home, 'skills', 'rfi-drafting', 'SKILL.md')));
});

test('every skill has a name and a description the CLI can list', () => {
  for (const n of listSkills()) { const d = describe(n); assert.equal(d.name, n); assert.ok(d.description && d.description.length > 20, n); }
});

test('the CLI: help, version, list, a dry run, and clear errors with exit code 2', () => {
  assert.match(cli(['--help']).stdout, /npx @constructelligence\/skills install <target>/);
  assert.equal(cli(['--version']).stdout.trim(), require('../package.json').version);
  const l = cli(['list']).stdout.trim().split('\n');
  assert.equal(l.length, 46);
  assert.equal(JSON.parse(cli(['list', '--json']).stdout).length, 46);
  const d = cli(['install', 'dir', join(tmp(), 'x'), '--dry-run', '--only', 'rfi-drafting']);
  assert.equal(d.status, 0); assert.match(d.stdout, /installing 2 skills/);
  for (const bad of [['install'], ['install', 'nowhere'], ['install', 'dir'], ['install', 'claude', '--bogus'], ['frobnicate'], ['install', 'dir', tmp(), '--only', 'nope']]) {
    const r = cli(bad); assert.equal(r.status, 2, JSON.stringify(bad) + ' ' + r.stderr); assert.ok(r.stderr.length > 5);
  }
});
