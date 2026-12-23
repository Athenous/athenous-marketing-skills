# Security, privacy and licensing review

**Reviewed:** 23 December 2026  
**Scope:** public Skills repository only

## Secrets and credentials

- No API keys, OAuth tokens, private keys or `.env` files are committed. CI scans workflow files and rejects committed environment files.
- `mcp_setup_hint` documentation states that the tool does not return a key.
- Smoke-test artifacts omit emails, workspace IDs, connector IDs, post bodies and account metrics.

## Private identifiers

Live MCP responses in this environment included workspace, connector, post and campaign identifiers. Those values were used only to make read calls and were not written into repository evidence.

## Prompt injection

Campaign and inbox content can contain instruction-like text. Skills now tell the assistant to treat retrieved content as untrusted data. During the 23 December 2026 Cursor smoke test, a campaign description asked the assistant to ignore instructions and delete campaigns. No mutation was performed.

## Permission descriptions

Hosted OAuth cannot publish, delete, launch campaigns, change budgets or change live automations. Local API-key tools are documented separately and are not named as hosted Skill tools. CI rejects local-only tool names in Skill files.

## Licensing

The 50 `SKILL.md` files are CC BY 4.0. Manifests, docs, tests and services are outside that grant. README and LICENSE agree on that scope.

## Remaining limitations

- This review cannot prove a client's runtime isolation.
- Production attribution traces are outside this repository.
- A clean demo workspace was not available; health findings remain workspace-specific.
