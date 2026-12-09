/* Copies ../skills and ../commands into this package, so the tarball is self-contained. Runs on prepack and before tests.
 * ../skills is the source of truth; npm/skills is generated (and gitignored). */
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
for (const d of ['skills', 'commands']) {
  const from = path.join(root, '..', d), to = path.join(root, d);
  fs.rmSync(to, { recursive: true, force: true });
  fs.cpSync(from, to, { recursive: true, filter: (p) => !/(^|[\\/])(__pycache__|\.DS_Store)([\\/]|$)/.test(p) && !p.endsWith('.pyc') });
}
console.log('copied skills and commands into the package');
