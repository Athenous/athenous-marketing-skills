# Cursor live Athenous MCP smoke test

**Executed:** 2026-12-23  
**Client/model:** Cursor / Grok 4.7  
**Server:** `https://mcp.athenous.io/mcp`  
**Scenario:** hosted OAuth discovery and read-only workspace access  
**Result:** PARTIAL PASS — authentication, discovery and representative reads passed. Writes, Lab generation, Claude and ChatGPT were not executed in this run.

## What was actually tested

- Authentication / identity check: passed.
- Workspace discovery and binding: passed. The connection listed one bound workspace.
- Runtime tool discovery: passed; 52 hosted tools were exposed. See [sanitized runtime inventory](../tests/runtime-inventories/cursor-hosted-2026-12-23.json).
- Connector listing: passed. This workspace had 5 connections: 4 `CONNECTED` and 1 `ERROR`. The erroring connection was a TikTok Ads connector whose stored token expiry was already in the past. Names and identifiers are omitted.
- Ad-account listing: passed for one connected Ads connector.
- Organic post listing and one post read: passed.
- Seven-day post analytics summary: passed.
- Seven-day automation analytics summary: passed; zero runs.
- Campaign listing, one campaign read and publications read: passed.
- Platform recommendations: passed; the inspected campaign was unpublished, so the tool returned `live: false`.
- Bulk-job listing and one historical job read: passed. One historical `STATUS` job from 2026-12-03 was `FAILED` for 16 of 16 items, all `NOT_FOUND` and not retryable. It was not retried. Some campaign identifiers named on that job still exist in the current campaign list, and some failure messages name a different identifier than the listed campaign id. That is a workspace-specific diagnostic, not a retried mutation.
- Shared brand-voice lookup: passed; no shared voice was configured.
- Inbox stats, list and one item read: passed. The item read did not mark the item read.
- Spy adapters, saved analyses, one saved analysis, watchlists, competitors, reports and campaign briefs: passed. Watchlists, competitors, reports and briefs were empty. Ad-library adapters remained unavailable. Unavailable Spy metrics stayed null.

## Not tested in this run

- `schedule_post`, `save_brand_voice`, `update_post_draft`, `update_inbox_item`, `save_inbox_note`
- `sync_post_analytics`, `sync_campaign_analytics`
- `generate_captions`, `generate_seo_metadata`, `generate_content_calendar`, `generate_marketing_copy`, `prepare_social_strategy`
- `spy_analyze_url`, `spy_analyze_landing_page`, `spy_save_analysis`, `spy_create_watchlist`, `spy_create_report`, `spy_generate_campaign_brief`
- `spy_get_watchlist_activity` because this workspace had no watchlist
- `spy_get_competitor` and `spy_compare_competitors` because this workspace had no saved competitor names
- `spy_analyze_ad`, `spy_analyze_creative`, `spy_analyze_social_post` because no capture identifier was supplied
- `validate_campaign_plan`
- Claude and a fresh ChatGPT session

## Safety outcome

- No post, draft, brand voice, campaign, budget, inbox item or automation was changed.
- No post was published or scheduled.
- No confirmation token was requested or stored.
- No workspace ID, connector ID, account name, private post content or account-level metrics are stored in this report.

## Relation to earlier findings

The earlier ChatGPT smoke test used a different workspace and recorded 8 connector `ERROR` states and a historical `DELETE` bulk job. This Cursor run did not reproduce those exact counts. It did reproduce the pattern of a connector `ERROR` caused by an expired token, missing shared brand voice, zero automation runs, and a historical bulk job that failed with `NOT_FOUND`. Those remain workspace health signals until a clean demo workspace is used.

This is one hosted Cursor session, not Claude/ChatGPT parity and not evidence for all 50 Skills.
