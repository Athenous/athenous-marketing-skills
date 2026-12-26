# Install the Skills in each app

## ChatGPT plugin

The [`chatgpt` branch](https://github.com/Athenous/athenous-marketing-skills/tree/chatgpt) includes an Agent Plugin manifest, 50 Skill folders and an optional hosted Athenous MCP configuration intended for compatible ChatGPT environments. This confirms the files are packaged; it does **not** by itself verify installation, Skill discovery, OAuth connection or runtime execution in ChatGPT. See the [compatibility matrix](compatibility-matrix.md) for what has and has not been verified.

- [ChatGPT installation and connection guide](chatgpt.md)
- [Claude setup guide](claude-setup.md)
- [Compatibility matrix](compatibility-matrix.md)
- [Athenous ChatGPT setup](https://athenous.io/integrations/mcp/chatgpt/)
- Plugin manifest and MCP configuration: `plugin.json` and `mcp.json`, on the [`chatgpt` branch](https://github.com/Athenous/athenous-marketing-skills/tree/chatgpt)

Keep these stages separate: manual Skill installation, automatic Skill discovery, Skill execution, MCP connection, MCP tool discovery, and a successful end-to-end workflow. This repository does not claim automatic discovery or installation in ChatGPT or Claude.

ChatGPT/plugin availability depends on your ChatGPT plan and workspace settings. Athenous permissions and available actions depend on your Athenous plan, workspace role and connected accounts.

## Quick start

### Claude Code — plugin installation

From a Claude Code session:

```bash
/plugin marketplace add Athenous/athenous-marketing-skills
/plugin install athenous-marketing-skills@athenous-marketing-skills
```

The plugin includes the Athenous connection. It stays off until you sign in to Athenous: type `/mcp` in Claude Code. The Skills work without it.

If you prefer to copy files, download the repository from GitHub (Code, then Download ZIP) and copy the folders you want from `skills` into your project's `.claude/skills` folder.

That copy does not install `.mcp.json`. Register `https://mcp.athenous.io/mcp` in the client's MCP configuration before `/mcp` sign-in. See [docs/claude-setup.md](claude-setup.md).

### Cursor

Copy the folders you want from `skills` into your project's `.cursor/skills` folder, or into the Agent Skills location your Cursor version supports.

Copying Skill folders does not register Athenous MCP. Add `https://mcp.athenous.io/mcp` in Cursor's MCP settings before signing in.

### Codex and other Agent Skills-compatible clients

Copy the folders you want from `skills` into the `.agents/skills` folder your project or client supports.

Copy-only installs do not register Athenous. Add the hosted server `https://mcp.athenous.io/mcp` in that client's MCP configuration before sign-in.

Client support and discovery paths can change. Check your AI client's current Skills documentation if it does not automatically discover the files. The Skill content is plain Markdown and can also be opened and used manually.
