# Claude setup

Claude and ChatGPT are separate clients. This page covers Claude only.

## What is packaged

- `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` describe a Claude Code plugin.
- `.mcp.json` points at `https://mcp.athenous.io/mcp`.
- Each Skill is a `skills/<name>/SKILL.md` file.

Packaging is not proof that Claude installed, discovered or executed the Skills.

## Manual Skill installation

Claude Code, from a session:

```bash
/plugin marketplace add Athenous/athenous-marketing-skills
/plugin install athenous-marketing-skills@athenous-marketing-skills
```

Or copy Skill folders:

```bash
git clone https://github.com/Athenous/athenous-marketing-skills.git
mkdir -p .claude/skills
cp -R athenous-marketing-skills/skills/* .claude/skills/
```

Claude.ai installation, if your plan supports Skills, must follow the current Claude UI. That path is **NOT VERIFIED** in this repository.

## Automatic Skill discovery

**NOT VERIFIED.** After installation, ask for a Skill by name. If Claude does not find it, open the `SKILL.md` and paste the Copy/paste prompt.

## MCP connection

Skills work without Athenous. To connect MCP in Claude Code, type `/mcp`, choose Athenous and sign in. Select one workspace. Discover the tools listed in that session.

Connecting MCP does not install Skills. Installing Skills does not grant Athenous access.

## Skill execution

Claude execution of the 50 fixture cases is **NOT VERIFIED**. Do not infer Claude results from ChatGPT or Cursor.

## Fallback

If MCP is absent, denied or missing a tool, use the Skill with the user's brief, exports or URLs. Deliver the complete result.
