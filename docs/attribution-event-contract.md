# Skills-to-Athenous attribution event contract

**Status:** repository-side contract, mapped onto the Athenous product store. Product-side capture lives in the Athenous application and is deployed. Automated product tests cover registration, OAuth success and failure, first task, first draft save and return. This repository does not emit those events. Keep [issue #15](https://github.com/Athenous/athenous-marketing-skills/issues/15) open until a consented skill-originated user is traced end to end in production. `skill_value_delivered` remains unmeasured because Skill runtime is outside Athenous.

## Event names and definitions

The product store keeps its existing event names. The issue names map as follows.

| Issue / contract name | Product event | Authoritative trigger | Must not be inferred from |
|---|---|---|---|
| `skill_setup_guide_viewed` / `skill_discovered` | `skill_landing_view` | A consented flagship skill page view | A link appearing in a Skill or a raw click without a page view |
| `skill_value_delivered` | not recorded | The skill runtime is outside Athenous | A ZIP click or a documentation visit |
| `mcp_connection_started` | `mcp_connection_started` | A signed-in user reached the MCP consent screen | An OAuth button click alone |
| `registration_completed` / `user_registered` | `registration_completed` | Registration successfully persisted | Registration form opened or submitted with validation errors |
| `mcp_oauth_authorization_completed` / `mcp_connection_succeeded` | `mcp_connection_completed` | Authorization code exchanged and tokens issued | OAuth button click, consent screen opened, OAuth start, or a failed callback |
| `mcp_first_tool_call_succeeded` | `first_task_completed` | First MCP `/v1` response 200–299 other than `GET /v1/me` (current product proxy; not proof of a skill workflow) | OAuth completion, tool discovery, a failed call or an unavailable tool |
| `mcp_draft_saved` / `mcp_first_draft_saved` | `first_draft_saved` | First MCP `POST /v1/posts` with 200–299 after the draft is committed | Draft preview, proposed text, a failed call or a post later approved/published |
| `skill_workflow_repeated` / `skill_user_returned` | `skill_user_returned` | A later successful MCP task at least 24 hours after the first task and on a later UTC date | Page refreshes, same-day repeats, or repeated clicks |

A connection and activation are distinct. A draft save is a separate workflow event and must never be treated as a publish event. Failures are stored as `mcp_connection_failed` and `mcp_tool_call_failed` and are never counted as conversions.

## Common event envelope

Every stored event carries only the fields needed for attribution and deduplication:

```json
{
  "event_id": "uuid",
  "event_name": "first_task_completed",
  "occurred_at": "2026-12-23T12:00:00Z",
  "source": "server",
  "skill_slug": "seo_strategist",
  "client": "chatgpt",
  "acquisition_source": "claude",
  "campaign": "claude_skills_launch",
  "content": "seo_strategist",
  "attribution_status": "attributed"
}
```

This is a schema example, not real event data. Do not include names, email addresses, raw prompts, post content, OAuth state values, access tokens, API keys or other secrets. The current Claude Skills links use `utm_source=claude`, `utm_medium=skill`, `utm_campaign=claude_skills_launch`, and `utm_content=<skill_slug>`.

## Attribution continuity

1. Capture first-touch and last-touch campaign fields on the setup-guide visit only where consent and applicable law permit. First touch is never overwritten.
2. Persist an opaque visitor id server-side after consent. Do not put user or workspace identifiers in URLs.
3. Carry that visitor through registration using the consented attribution cookie. Missing attribution must not block registration or OAuth.
4. Emit `registration_completed` only after account creation succeeds.
5. Emit `mcp_connection_completed` only after the authorization-code exchange and token issue succeed.
6. The current product proxy emits `first_task_completed` after a successful MCP `/v1` request other than `GET /v1/me`. This is not proof of skill execution, a particular tool invocation, or first value: workspace discovery and other reads may qualify. Only report skill-specific activation when the originating skill and qualifying workflow are independently evidenced. Deduplicate by stable event key.
7. Emit `first_draft_saved` only after `POST /v1/posts` confirms a persisted draft.
8. If consent is denied, attribution expires or the chain cannot be joined, leave the event unattributed. Do not infer attribution.

## Workspace and tool evidence

A hosted OAuth grant is bound to one workspace. Attribute activity only to the workspace bound to that grant; do not infer activity across other workspaces or treat a user-level connection as proof of workspace-wide adoption. Keep workspace identifiers out of URLs and public analytics payloads.

`competitor-analysis` and other mapped Skills now name hosted Spy tools such as `spy_analyze_url` and `spy_list_analyses`. Naming a tool is not evidence that a Skill used it. Availability, discovery, or an unrelated Spy call is not Skill activation. Attribute a Spy call to a Skill only with explicit workflow provenance. Keep generic MCP activity separate from verified skill-driven activity; report unknown provenance as unknown.

## Reporting requirements

- Report setup-guide views, completed registrations, completed OAuth connections, first successful tool calls, confirmed draft saves and returning users as separate funnel stages.
- Break down by Skill, AI client and acquisition source only where data volume and consent permit.
- Deduplicate by event key. Use server-side success events as the source of truth for OAuth, tool calls and draft creation.
- Show unknown/unattributed events rather than forcing them into a campaign.
- Distinguish raw connection counts from unique users.
- Do not claim conversion uplift without a pre-defined experiment, sufficient sample and measured results.
- Apply retention, access-control and deletion policies approved by the Athenous privacy owner. Anonymous skill views expire after 90 days. Account deletion removes that user's attribution rows. The admin report is restricted to allowlisted administrators.

## Implementation ownership and acceptance

The GitHub Skills repository defines event names, semantics and privacy-safe examples. The registration flow, OAuth callback, MCP `/v1` request log, event storage, dashboards and attribution tests belong in the Athenous application. Product-side capture is deployed. Keep this issue open until a production end-to-end trace of a real skill-originated user exists.
