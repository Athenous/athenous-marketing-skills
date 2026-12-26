// Copies skills/ and LICENSE into each agent folder. Edit skills/ only, then run: node scripts/sync-agents.mjs
// With --check it changes nothing and exits 1 when a copy differs.
import { cpSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const AGENTS = ['claude', 'chatgpt'];
const root = join(import.meta.dirname, '..');
const files = (dir) => readdirSync(dir, { recursive: true, withFileTypes: true })
  .filter((entry) => entry.isFile())
  .map((entry) => join(entry.parentPath, entry.name).slice(dir.length))
  .sort();
const same = (a, b) => readFileSync(a).equals(readFileSync(b));

let stale = 0;
for (const agent of AGENTS) {
  const from = join(root, 'skills');
  const to = join(root, agent, 'skills');
  if (!process.argv.includes('--check')) {
    rmSync(to, { recursive: true, force: true });
    cpSync(from, to, { recursive: true });
    cpSync(join(root, 'LICENSE'), join(root, agent, 'LICENSE'));
  }
  const names = files(from);
  const ok = names.join() === files(to).join()
    && names.every((name) => same(join(from, name), join(to, name)))
    && same(join(root, 'LICENSE'), join(root, agent, 'LICENSE'));
  console.log(`${agent}: ${ok ? `${names.length} skills in sync` : 'OUT OF DATE'}`);
  if (!ok) stale = 1;
}
process.exitCode = stale;
