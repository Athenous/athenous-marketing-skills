# Athenous MCP integration

Athenous Skills work independently. MCP is an optional connection for compatible AI clients to access authorized Athenous capabilities.

The hosted endpoint is `https://mcp.athenous.io/mcp`. It uses Streamable HTTP and OAuth. Discover tools and schemas at runtime. A session can expose a subset of the 52 documented hosted tools. Never put tokens in Skills, source control, or shared prompts.

Per-Skill tool maps are in [skill-mcp-map.json](skill-mcp-map.json) and [mcp-capability-matrix.md](mcp-capability-matrix.md). Connecting MCP does not install Skills. Installing Skills does not connect MCP.

Plugin packages include `.mcp.json` or `mcp.json`. Copying `skills/*` into a client Skills directory does not register Athenous. For copy-only installs, add `https://mcp.athenous.io/mcp` to the client's MCP configuration, then sign in. See [claude.md](claude.md).
