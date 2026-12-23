# Athenous MCP capability matrix

**Source of truth:** [Athenous MCP reference](https://developers.athenous.io/mcp). Reviewed 23 December 2026. Runtime discovery, workspace binding, scopes, role and plan remain authoritative.

This repository documents Skills and their safe use; it does not grant Athenous access. A Skill must discover the tools and schemas exposed in the current client session and must fall back to user-provided exports when needed.

## Hosted OAuth server

The hosted server at `https://mcp.athenous.io/mcp` uses OAuth. It does not accept API keys.

| Capability | Hosted OAuth behavior | Guardrail |
|---|---|---|
| Identity and workspace | `whoami`, `list_workspaces` | Use only the workspace bound to the connection. |
| Connected sources | `list_connectors`, `list_ad_accounts` | Never expose tokens or assume an account is linked. |
| Organic posts | `list_posts`, `get_post` | Read only. |
| Draft creation | `schedule_post` | Creates a draft. A person approves it in Athenous; the tool does not publish. |
| Post analytics | `sync_post_analytics`, `post_analytics_summary` | Sync/read metrics only. |
| Automation analytics | `automation_analytics_summary` | Read-only summary. |
| Campaigns | `list_campaigns`, `get_campaign`, `get_campaign_publications` | Read-only campaign inspection. |
| Campaign bulk jobs | `list_campaign_bulk_jobs`, `get_campaign_bulk_job` | Read-only; does not publish, retry or spend. |
| Campaign plan validation | `validate_campaign_plan` | Read-only publishability check. Does not create a job, a provider object or spend. |
| Campaign analytics | `sync_campaign_analytics` | Pulls supported metrics. |
| Platform recommendations | `get_campaign_platform_recommendations` | Read-only; live recommendations are documented for Meta, Google Ads, YouTube and OpenAI Ads. Other networks may return `live: false`. |
| Brand voice | `get_brand_voice`, `save_brand_voice` | Save is a confirmed metadata write and subject to permission/plan limits. |
| Captions and social strategy | `generate_captions`, `prepare_social_strategy` | Caption generation does not create a post; confirmed social-strategy batches may save drafts. No publishing. |
| Optional Lab generation | `generate_seo_metadata`, `generate_content_calendar`, `generate_marketing_copy` | Suggestions only. Requires generation consent. Does not crawl, rank, save, schedule or publish. |
| Inbox | `list_inbox`, `get_inbox_item`, `inbox_stats`, `update_post_draft`, `update_inbox_item`, `save_inbox_note` | Reads need inbox consent. Draft and inbox writes need confirmation. Hosted OAuth does not reply, publish or delete. |
| Athenous Spy | `spy_list_analyses`, `spy_get_analysis`, `spy_analyze_url`, `spy_analyze_landing_page`, `spy_save_analysis`, `spy_list_watchlists`, `spy_get_watchlist_activity`, `spy_create_watchlist`, `spy_list_competitors`, `spy_get_competitor`, `spy_analyze_ad`, `spy_analyze_creative`, `spy_analyze_social_post`, `spy_compare_competitors`, `spy_list_adapters`, `spy_compare_analyses`, `spy_list_reports`, `spy_create_report`, `spy_list_campaign_briefs`, `spy_generate_campaign_brief` | Public-URL analysis, saved-capture review and confirmed saves/reports/briefs, subject to availability and permissions. Saved competitor names are not a market ranking. Do not invent unavailable ad-library metrics. |
| Setup | `mcp_setup_hint` | Setup guidance; does not return credentials. |

### Hosted OAuth operations that are not available

A connected hosted assistant cannot:

- approve or publish an organic post;
- delete an organic post;
- launch or publish an ad campaign;
- delete campaigns;
- change campaign status or budgets;
- import or export campaigns;
- cancel or retry campaign bulk jobs;
- change a live automation.

Do not write Skill copy that implies hosted OAuth can perform these operations. Campaign plans and optimizations must be presented as recommendations for a person to implement in Athenous or the relevant platform.

## Local API-key server

The local server is a separate deployment and authentication mode. It uses an API key and the key's scopes. The public reference lists local-only tools including:

- `delete_post`, `publish_post`;
- `delete_campaigns`, `set_campaign_status`, `publish_campaigns`;
- `import_campaigns`, `import_campaigns_csv`, `export_campaigns`, `export_campaigns_csv`;
- `campaign_import_limits`, `campaign_csv_template`;
- `cancel_campaign_bulk_job`, `retry_campaign_bulk_job`.

Never describe these as available through the hosted OAuth connection. A local API-key tool is not available merely because a Skill mentions it; verify the active server, exact schema, API-key scope and user confirmation.

## Runtime inventory

The public reference and `hosted-mcp-tools.json` document the 52-tool hosted OAuth catalogue. A live session can expose a subset:

- A 23 December 2026 ChatGPT GPT-6 session exposed 48 tools. That capture is preserved in [the ChatGPT runtime inventory](../tests/runtime-inventories/chatgpt-2026-12-23.json). It included inbox and extra Spy tools, and it did not include `validate_campaign_plan` or the three optional Lab generation tools.
- A later 23 December 2026 Cursor hosted OAuth session exposed all 52 documented tools. That capture is preserved in [the Cursor runtime inventory](../tests/runtime-inventories/cursor-hosted-2026-12-23.json).
- A second Cursor hosted session the same day again exposed the 52 documented tools. See [the quality-pass inventory](../tests/runtime-inventories/cursor-hosted-2026-12-23-quality.json) and [smoke-test report](cursor-hosted-mcp-smoke-test-2026-12-23-quality.md).

These are session observations, not a guarantee that every client, account, plan or consent grant receives the same tools. Skills must discover the tools listed in the current session.

## Rules for every Skill

1. Work with user-provided data without MCP.
2. Discover runtime tools, schemas, scopes and bound workspace before using connected data.
3. Distinguish hosted OAuth from the local API-key server.
4. Never infer plan eligibility from a generic Skill file; ask the user to check current account requirements.
5. Present consequential writes for explicit approval; verify tool results before claiming success.
6. Treat a missing tool, denied permission or missing metric as unavailable—not as a zero or a successful action.
