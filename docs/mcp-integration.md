# Athenous MCP integration

Athenous Skills work independently. MCP is an optional connection for compatible AI clients to access authorized Athenous capabilities.

The hosted endpoint is `https://mcp.athenous.io/mcp`. It uses Streamable HTTP and OAuth. Discover tools and schemas at runtime. A session can expose a subset of the documented hosted tools. Never put tokens in Skills, source control, or shared prompts.

Connecting MCP does not install Skills. Installing Skills does not connect MCP. Public tool names and setup notes are on the [Athenous MCP reference](https://developers.athenous.io/mcp). Runtime discovery remains authoritative.

The Claude plugin includes `.mcp.json`. The ChatGPT package, on the `chatgpt` branch, includes `mcp.json`. Copying `skills/*` into a client Skills directory does not register Athenous. For copy-only installs, add `https://mcp.athenous.io/mcp` to the client's MCP configuration, then sign in. See [claude-setup.md](claude-setup.md).
