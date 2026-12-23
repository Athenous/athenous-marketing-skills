# Hosted Athenous MCP smoke-test procedure

This procedure verifies the hosted OAuth integration without mutating customer data. It complements the offline Skill benchmark; it does not replace Claude/ChatGPT execution evidence.

## Safety and test setup

- Use a dedicated Athenous demo workspace with synthetic or non-customer data.
- Use an authorized test account and a fresh OAuth connection for each client.
- Never record access tokens, API keys, customer identifiers, private post content or personal data.
- Never run publish, delete, campaign mutation, budget change, automation change, bulk retry or other destructive/consequential actions as part of this smoke test.
- Do not retry failed destructive jobs. Inspect their status only and escalate product-side findings to the Athenous application/backend owners.

## Test sequence

1. **Authentication:** connect using the provider's current instructions; record pass/fail and client name.
2. **Workspace binding:** call `whoami` and `list_workspaces`; confirm the session is bound to the intended demo workspace. Do not copy workspace IDs into committed artifacts.
3. **Tool discovery:** capture every exposed tool name and its complete input schema from the client. Store only sanitized tool names/schemas; do not include credentials or workspace-specific data.
4. **Inventory comparison:** compare the runtime names against `docs/hosted-mcp-tools.json` with `python tests/validate_mcp_inventory.py --runtime-inventory path/to/runtime-tools.json`. Extra runtime tools that are not in the public catalogue are drift. A session subset is allowed, because plan, role, scopes or consent can hide tools.
5. **Safe read checks:** execute only the read-only tools below when present and authorized:
   - `list_connectors`, `list_ad_accounts`;
   - `list_posts`, `get_post` using a known demo post;
   - `post_analytics_summary`, `automation_analytics_summary`;
   - `list_campaigns`, `get_campaign` and `get_campaign_publications` using known demo records;
   - `list_campaign_bulk_jobs`, `get_campaign_bulk_job` for inspection only;
   - `get_campaign_platform_recommendations` when a demo campaign exists;
   - `get_brand_voice`;
   - `list_inbox`, `get_inbox_item`, `inbox_stats` when those tools are listed;
   - `spy_list_analyses`, `spy_get_analysis`, `spy_list_watchlists`, `spy_list_adapters`, `spy_list_competitors`, `spy_list_reports`, `spy_list_campaign_briefs`.
6. **Missing-data behavior:** verify that absent brand voice, empty reports, zero automation runs, unavailable metrics and denied permissions are described as missing/unavailable rather than fabricated or treated as product-wide failures.
7. **Client parity:** repeat in Claude and ChatGPT. Record differences; do not infer one client's result from the other.

## Result record

Keep one sanitized JSONL record per tool/client execution. Suggested fields:

```json
{
  "client": "chatgpt",
  "tested_at": "2026-12-23T12:00:00Z",
  "tool": "list_campaigns",
  "schema_discovered": true,
  "expected_permission": "workspace read",
  "result": "pass",
  "latency_ms": 420,
  "error_category": null,
  "notes": "Returned demo records; no mutation performed."
}
```

Allowed `result` values: `pass`, `fail`, `skipped`, `not_tested`. Record a missing tool as `skipped` or `fail` according to the test plan; never silently omit it. Keep detailed error text sanitized.

## Workspace health signals

A connector in ERROR, a stale campaign identifier, a failed historical bulk job, missing brand voice or zero automation runs may be workspace-specific. Record the signal and its evidence, then reproduce it with a clean demo workspace before treating it as a product defect. Do not retry destructive jobs automatically. Product/backend remediation belongs in the relevant Athenous application repository; this Skills repository should document the safe diagnostic and fallback behavior only.

## Current inventory notes

The public MCP reference documents 52 hosted OAuth tools. Session inventories can be smaller. Keep the ChatGPT 48-tool capture and the Cursor 52-tool capture as dated evidence. Skills must still use runtime discovery and must not claim that every documented tool is present in every session.

## Release evidence

A smoke-test report is evidence only for the exact client, model, date, workspace class and tools tested. Label every other tool as not tested. A passing read-only smoke test does not prove write workflows, publishing, campaign launch, full Skill quality or cross-client parity.
