# ChatGPT package: structure and validation status

> **Compatibility status: partial live validation.** On 23 December 2026, a ChatGPT GPT-6 session connected to hosted Athenous MCP, discovered 48 tools and successfully exercised identity, workspace, connector, post, analytics and brand-voice read calls. The strategy-preparation and caption-generation paths returned HTTP 502 in that session. This is live MCP smoke-test evidence, not proof of ChatGPT plugin installation, automatic Skill discovery or full 50-Skill compatibility. See the [sanitized MCP test report](chatgpt-mcp-smoke-test-2026-12-23.md), [captured runtime inventory](../tests/runtime-inventories/chatgpt-2026-12-23.json), [one exact-fixture Skill execution](chatgpt-skill-execution-social-media-strategy-2026-12-23.md) and [cross-client benchmark protocol](benchmarking.md). Client features and eligibility change; follow the current provider UI and [Athenous setup guide](https://athenous.io/integrations/mcp/chatgpt/).

Athenous Skills use the Agent Skills format: each workflow is a directory containing a `SKILL.md` file with YAML frontmatter (`name` and `description`) and Markdown instructions. The skills in `skills/` are packaged unchanged for ChatGPT.

## Install the plugin

The repository root is a portable Agent Plugin package:

- `plugin.json` declares the plugin identity and ChatGPT presentation.
- `skills/` contains the 50 reusable marketing workflows.
- `mcp.json` declares the hosted Athenous MCP server at `https://mcp.athenous.io/mcp`.
- Authentication uses OAuth; users sign in to Athenous and authorize a workspace. No API key should be copied into the plugin or committed to Git.

Use the ChatGPT Plugins / Plugin Directory installation flow available to your account or workspace. If installing from a ZIP, package the repository contents with `plugin.json`, `mcp.json`, and `skills/` at the archive root (do not include an extra enclosing repository directory).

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

See [compatibility-matrix.md](compatibility-matrix.md) for the separation between installation, discovery, execution and MCP. Claude setup is documented separately in [claude.md](claude.md).
