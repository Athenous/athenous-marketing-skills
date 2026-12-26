# ChatGPT package: structure and validation status

> **Compatibility status: partial live validation.** ChatGPT plugin installation, automatic Skill discovery and full 50-Skill execution are **NOT VERIFIED**. A connected session can expose a subset of hosted tools. See the [compatibility matrix](compatibility-matrix.md). Client features and eligibility change; follow the current provider UI and [Athenous setup guide](https://athenous.io/integrations/mcp/chatgpt/).

Athenous Skills use the Agent Skills format: each workflow is a directory containing a `SKILL.md` file with YAML frontmatter (`name` and `description`) and Markdown instructions. The skills in `skills/` are packaged unchanged for ChatGPT.

## Install the plugin

The [`chatgpt` branch](https://github.com/Athenous/athenous-marketing-skills/tree/chatgpt) is a portable Agent Plugin package. The `main` branch holds the Claude plugin only. On the `chatgpt` branch:

- `plugin.json` declares the plugin identity and ChatGPT presentation.
- `skills/` contains the 50 reusable marketing workflows.
- `mcp.json` declares the hosted Athenous MCP server at `https://mcp.athenous.io/mcp`.
- Authentication uses OAuth; users sign in to Athenous and authorize a workspace. No API key should be copied into the plugin or committed to Git.

Use the ChatGPT Plugins / Plugin Directory installation flow available to your account or workspace. If installing from a ZIP, package the contents of the `chatgpt` branch with `plugin.json`, `mcp.json`, and `skills/` at the archive root (do not include an extra enclosing repository directory).

## Connect Athenous

The MCP server uses Streamable HTTP and OAuth:

- Server: `https://mcp.athenous.io/mcp`
- Authentication: OAuth
- Workspace: select and authorize one workspace during sign-in

For the current ChatGPT-specific connection steps, see [Athenous Connect to ChatGPT](https://athenous.io/integrations/mcp/chatgpt/).

## How the skills and MCP work together

- **Skills** provide specialist workflows, decision rules, output formats and approval requirements.
- **Athenous MCP** provides the live tools, workspace data, authentication, authorization and supported actions.
- The skill must discover tools and schemas available in the current session. It must not assume a tool, field, account, metric or write operation exists.
- Without MCP, the skills still work with exports, files, URLs and context supplied by the user.

## Safety and approvals

- Start with read-only analysis where possible.
- Keep workspace and client data isolated.
- Show the exact proposed change and obtain explicit user approval before any consequential write.
- Never claim an action succeeded unless the MCP tool confirms it.
- Do not assume that connecting MCP grants permission to publish, modify campaigns or change budgets. Server-side authorization remains authoritative.

## Availability notes

ChatGPT custom MCP/plugin availability depends on the user's ChatGPT plan and workspace settings. Athenous access also depends on the Athenous plan, workspace role, OAuth grants and connected social or advertising accounts. Check the current [Athenous ChatGPT setup guide](https://athenous.io/integrations/mcp/chatgpt/) for the latest requirements.

See [compatibility-matrix.md](compatibility-matrix.md) for the separation between installation, discovery, execution and MCP. Claude setup is documented separately in [claude-setup.md](claude-setup.md).
