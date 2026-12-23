# Troubleshooting

## The Skill is not found

1. Confirm the folder name matches the frontmatter `name`.
2. Confirm the client is looking at the Skills directory you installed into.
3. If automatic discovery fails, open `SKILL.md` and use the Copy/paste prompt.
4. Automatic discovery in Claude.ai and ChatGPT is **NOT VERIFIED** by this repository.

## Athenous tools are missing

Discover the tools listed in the current session. A documented tool can be absent because of plan, role, scopes or consent. Continue with exports or public URLs. Do not invent a tool or a successful read.

If `/mcp` has no Athenous server, the Skills were probably copied without the plugin manifests. Copying `skills/*` does not register `https://mcp.athenous.io/mcp`. Add that server to the client's MCP configuration, then sign in. See [claude.md](claude.md).

## The assistant offers to publish or change a budget

Hosted OAuth cannot publish posts, launch campaigns or change budgets. Ask for a recommendation or a draft preview. A person completes publish, approval and budget changes in Athenous.

## A write did not return an identifier

Treat the write as unconfirmed. Do not claim a draft, save or brand-voice change succeeded without the tool response.

## Spy metrics are missing

Spend, ROAS, revenue, conversion rate, targeting and complete ad-library inventory are unavailable. Keep those fields unavailable. Do not estimate them from a public page.

## Workspace errors

A connector `ERROR`, missing brand voice or a historical failed bulk job can be workspace-specific. Record the limitation. Do not retry destructive jobs. Reconnect or repair the connector in Athenous.

## Attribution did not appear

A setup-guide click is not a registration, connection or first tool call. Unknown attribution stays unknown. See [attribution-event-contract.md](attribution-event-contract.md).
