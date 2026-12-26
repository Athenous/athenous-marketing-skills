# Claude setup

Claude and ChatGPT are separate clients. This page covers Claude only.

## What is packaged

- The [`claude`](../claude) folder is the plugin: `claude/.claude-plugin/plugin.json` describes it, and `.claude-plugin/marketplace.json` at the root makes it installable.
- `claude/.mcp.json` points at `https://mcp.athenous.io/mcp`.
- Each Skill is a `skills/<name>/SKILL.md` file.

Packaging is not proof that Claude installed, discovered or executed the Skills.

## Manual Skill installation

Claude Code, from a session:

```bash
/plugin marketplace add Athenous/athenous-marketing-skills
/plugin install athenous-marketing-skills@athenous-marketing-skills
```

Or copy Skill folders: download the repository from GitHub (Code, then Download ZIP) and copy the folders you want from `skills` into your project's `.claude/skills` folder.

Copying `skills/*` installs the Skill files only. It does not copy `claude/.mcp.json`, so Athenous is not registered for that install path.

Claude.ai installation, if your plan supports Skills, must follow the current Claude UI. That path is **NOT VERIFIED** in this repository.

## Automatic Skill discovery

**NOT VERIFIED.** After installation, ask for a Skill by name. If Claude does not find it, open the `SKILL.md` and paste the Copy/paste prompt.

Claude Code gives the listing of all installed Skills 1% of the model's context window. With all 50 Skills on a model with a smaller context window, it can drop the descriptions of the Skills you use least. Install only the Skills you need, or raise `skillListingBudgetFraction` (for example, `0.02`) as described in the [Claude Code Skills documentation](https://code.claude.com/docs/en/skills). You can still invoke any Skill by name.

## MCP connection

Skills work without Athenous. Plugin installation includes `.mcp.json`, which points at `https://mcp.athenous.io/mcp`. After a plugin install, type `/mcp`, choose Athenous and sign in. Select one workspace. Discover the tools listed in that session.

If you copied Skill folders instead of installing the plugin, register the hosted server before sign-in. Add this to the Claude Code MCP configuration for the project or user, then type `/mcp` and sign in:

```json
{
  "mcpServers": {
    "athenous": {
      "type": "http",
      "url": "https://mcp.athenous.io/mcp"
    }
  }
}
```

`/mcp` has no Athenous server to select until that registration exists. Connecting MCP does not install Skills. Installing Skills does not grant Athenous access.

## Skill execution

Claude execution of the 50 fixture cases is **NOT VERIFIED**. Do not infer Claude results from ChatGPT or Cursor.

## Fallback

If MCP is absent, denied or missing a tool, use the Skill with the user's brief, exports or URLs. Deliver the complete result.
