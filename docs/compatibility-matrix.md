# ChatGPT, Claude and other-client compatibility matrix

This matrix separates packaging, installation, discovery, execution and MCP. A later stage is not implied by an earlier one.

| Stage | What it means | Current evidence |
|---|---|---|
| Manual Skill installation | A person copies `skills/<name>/` into the client's Skills directory or opens `SKILL.md` | Documented for Claude Code, Cursor, Codex and manual use. **NOT VERIFIED** as a completed install in Claude.ai or ChatGPT from this repository. |
| Automatic Skill discovery | The client finds installed Skills without the user naming the file | **NOT VERIFIED** in Claude or ChatGPT. Package manifests are not discovery evidence. |
| Skill execution | The client follows a Skill and returns the output contract | Claude and ChatGPT Skill execution: **NOT VERIFIED**. |
| MCP connection | The client signs in to `https://mcp.athenous.io/mcp` | Claude MCP connection: **NOT VERIFIED**. ChatGPT connection depends on the current client and plan. |
| MCP tool discovery | The session lists hosted tools | A live session can expose a subset of the documented hosted tools. Claude tool discovery: **NOT VERIFIED**. |
| Successful end-to-end workflows | Skill + optional MCP + approval + confirmed result | **NOT VERIFIED** as a complete Claude or ChatGPT Skill workflow with confirmed writes. |

## Client notes

### Claude

- Claude Code plugin install is documented in [claude-setup.md](claude-setup.md) and the README.
- Claude.ai Skills support, automatic discovery and hosted MCP execution are **NOT VERIFIED** here.
- Do not treat Claude Code packaging as proof of Claude.ai behavior.

### ChatGPT

- The `chatgpt` branch is packaged as an Agent Plugin with `plugin.json`, `mcp.json` and `skills/`.
- ChatGPT plugin installation and automatic Skill discovery are **NOT VERIFIED**.
- Connecting MCP does not install Skills. Installing Skills does not connect MCP.

### Cursor and other Agent Skills clients

- Cursor can load copied Skill folders and can connect hosted MCP.
- A Cursor hosted session is MCP evidence only. It is not Claude or ChatGPT Skill-execution evidence.

## Required external tests

1. Install the package in Claude and ChatGPT using each product's current UI.
2. Record whether the client discovers the Skills automatically.
3. Run the 50 fixture cases in each client and store reviewed raw output.
4. Repeat connected workflows only in an authorized demo workspace.
5. Keep missing runs as **NOT VERIFIED**, never as passes.
