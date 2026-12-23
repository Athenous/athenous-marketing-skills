# Skills-to-Athenous attribution event contract

**Status:** repository-side event contract proposal. This document does not claim that the Athenous application/backend currently emits or persists these events.

## Event names and definitions

| Event | Authoritative trigger | Must not be inferred from |
|---|---|---|
| `skill_setup_guide_viewed` | A setup-guide page view after applicable consent | A link appearing in a Skill or a raw click without a page view |
| `registration_completed` | Registration successfully persisted | Registration form opened or submitted with validation errors |
| `mcp_oauth_authorization_completed` | OAuth callback succeeds and the connection is persisted | OAuth button click, consent screen opened or OAuth start |
| `mcp_first_tool_call_succeeded` | First supported MCP tool call returns a success response for the connected user | OAuth completion, tool discovery, a failed call or an unavailable tool |
| `mcp_draft_saved` | A supported draft-creation tool returns a confirmed created-draft result | Draft preview, proposed text, a failed call or a post later approved/published |
| `skill_workflow_repeated` | A later successful Skill workflow is observed under the product's approved measurement definition | Page refreshes or repeated clicks |

A connection and activation are distinct. A draft save is a separate workflow event and must never be treated as a publish event.

## Common event envelope

Every event should carry only the fields needed for attribution and deduplication:

```json
{
  "event_id": "uuid",
  "event_name": "mcp_first_tool_call_succeeded",
  "occurred_at": "2026-12-23T12:00:00Z",
  "source": "server",
  "skill_slug": "social-media-strategy",
  "client": "chatgpt",
  "acquisition_source": "github",
  "campaign": "skills_launch",
  "content": "social-media-strategy",
  "attribution_status": "attributed"
}
```

This is a schema example, not real event data. Do not include names, email addresses, raw prompts, post content, workspace IDs, account IDs, OAuth state values, access tokens, API keys or other secrets.

## Attribution continuity

1. Capture first-touch and last-touch campaign fields on the setup-guide visit only where consent and applicable law permit.
2. Persist an opaque, signed, short-lived attribution reference server-side. Do not put user or workspace identifiers in URLs.
3. Carry only that opaque reference through registration and the OAuth start/callback using server-controlled state. Validate state, expiry and integrity at the callback.
4. Emit `registration_completed` only after account creation succeeds.
5. Emit `mcp_oauth_authorization_completed` only after the OAuth callback and connection persistence succeed.
6. Emit `mcp_first_tool_call_succeeded` from the server after the first supported tool call returns success. Deduplicate by stable event ID.
7. Emit `mcp_draft_saved` only after a supported draft operation returns a confirmed created-draft result.
8. If consent is denied, attribution expires or the chain cannot be joined, use `unknown`, `consent_denied` or `expired`; do not infer attribution.

## Reporting requirements

- Report setup-guide views, completed registrations, completed OAuth connections, first successful tool calls and confirmed draft saves as separate funnel stages.
- Break down by Skill, AI client and acquisition source only where data volume and consent permit.
- Deduplicate by `event_id`; use server-side success events as the source of truth for OAuth, tool calls and draft creation.
- Show unknown/unattributed events rather than forcing them into a campaign.
- Do not claim conversion uplift without a pre-defined experiment, sufficient sample and measured results.
- Apply retention, access-control and deletion policies approved by the Athenous privacy owner.

## Implementation ownership and acceptance

The GitHub Skills repository can define event names, semantics and privacy-safe examples. The registration flow, OAuth callback, MCP server, event storage, dashboards and end-to-end attribution tests must be implemented in the Athenous application/backend repositories. Keep this issue open until those product-side changes are deployed and an end-to-end test proves attribution continuity.
