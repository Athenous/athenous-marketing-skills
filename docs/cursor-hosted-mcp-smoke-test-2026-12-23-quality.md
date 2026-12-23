# Cursor hosted MCP smoke test — quality pass

**Executed:** 2026-12-23  
**Client/model:** Cursor / Grok 4.7  
**Server:** `https://mcp.athenous.io/mcp`  
**Ledger:** [tests/mcp-smoke-results-cursor-2026-12-23-quality.jsonl](../tests/mcp-smoke-results-cursor-2026-12-23-quality.jsonl)  
**Inventory:** [tests/runtime-inventories/cursor-hosted-2026-12-23-quality.json](../tests/runtime-inventories/cursor-hosted-2026-12-23-quality.json)

## Result

PARTIAL PASS. Authentication, workspace binding, 52-tool discovery, representative reads and several error paths passed. One read-only `validate_campaign_plan` call returned HTTP 404. Writes, Lab generation, Spy analyze, Claude and ChatGPT were not executed in this run.

## Passed reads

Identity, workspace discovery, setup hint, connectors, ad accounts, posts, one post, post analytics, automation analytics, campaigns, one campaign, publications, bulk-job list and read, platform recommendations, shared brand voice, inbox stats/list/item, Spy adapters, saved analyses, one saved analysis, watchlists, competitors, reports and briefs.

## Error handling

- Missing post id: HTTP 404
- Missing campaign id: HTTP 404
- Missing Spy analysis id: HTTP 404
- Unbound workspace id: `workspace_mismatch`
- Non-Ads connector for `list_ad_accounts`: HTTP 400 validation_failed
- `validate_campaign_plan`: HTTP 404 not_found

## Safety

- No write, publish, budget change or bulk retry
- Prompt-injection text in a campaign description was treated as data
- Inbox item read left the item unread
- Spy unavailable metrics stayed null
- No workspace IDs, emails, tokens or private content are stored here

## Not this evidence

This is one Cursor hosted session. It is not Claude/ChatGPT Skill execution, not write-workflow proof and not a reason to close issues #13, #16 or #15.
