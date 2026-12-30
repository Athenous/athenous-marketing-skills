// Copies skills/ and LICENSE into each agent folder. Edit skills/ only, then run: node scripts/sync-agents.mjs
// With --check it changes nothing and exits 1 when a copy differs.
// The Claude copy has no web address and no code block: Claude's directory refuses a text update of a skill that has them.
import { cpSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { pathToFileURL } from 'node:url';

export const claudeText = (text) => text
  .replaceAll(' See the [Athenous MCP documentation](https://developers.athenous.io/mcp).', '')
  .replaceAll('using the setup instructions for your AI client: https://developers.athenous.io/mcp.', 'with the connector that comes with this plugin.')
  .replace(/using the setup guide for the user's AI client \(\[Claude\]\(\S+\) or \[ChatGPT\]\(\S+?\)\)/g, 'with the connector that comes with this plugin')
  .replace(/^```\w*\n([\s\S]*?)\n```$/gm, (_, prompt) => prompt.split('\n').map((line) => `> ${line}`.trimEnd()).join('\n>\n').replace(/(\n>)+\n>\n(?=> )/g, '\n>\n'));
export const forAgent = (agent, text) => (agent === 'claude' ? claudeText(text) : text);

const AGENTS = ['claude', 'chatgpt'];
const root = join(import.meta.dirname, '..');
const files = (dir) => readdirSync(dir, { recursive: true, withFileTypes: true })
  .filter((entry) => entry.isFile())
  .map((entry) => join(entry.parentPath, entry.name).slice(dir.length))
  .sort();
const same = (a, b) => readFileSync(a).equals(readFileSync(b));

function sync() {
  let stale = 0;
  for (const agent of AGENTS) {
    const from = join(root, 'skills');
    const to = join(root, agent, 'skills');
    if (!process.argv.includes('--check')) {
      rmSync(to, { recursive: true, force: true });
      for (const name of files(from)) {
        mkdirSync(dirname(join(to, name)), { recursive: true });
        writeFileSync(join(to, name), forAgent(agent, readFileSync(join(from, name), 'utf8')));
      }
      cpSync(join(root, 'LICENSE'), join(root, agent, 'LICENSE'));
    }
    const names = files(from);
    const ok = names.join() === files(to).join()
      && names.every((name) => forAgent(agent, readFileSync(join(from, name), 'utf8')) === readFileSync(join(to, name), 'utf8'))
      && same(join(root, 'LICENSE'), join(root, agent, 'LICENSE'));
    console.log(`${agent}: ${ok ? `${names.length} skills in sync` : 'OUT OF DATE'}`);
    if (!ok) stale = 1;
  }
  process.exitCode = stale;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) sync();
