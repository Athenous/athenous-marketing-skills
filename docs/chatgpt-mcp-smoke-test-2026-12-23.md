# ChatGPT live Athenous MCP smoke test

**Executed:** 2026-12-23T00:48:59.655Z  
**Client/model:** ChatGPT / GPT-6  
**Skill under test:** `social-media-strategy` (repository version 1.0.0)  
**Scenario:** hosted MCP discovery, read-only workspace access and content-generation path  
**Result:** <badge>partial pass</badge> — read path passed; generation path returned HTTP 502.

## What was actually tested

The Skill source was read from this repository and followed in this ChatGPT conversation. The repository plugin was **not installed through ChatGPT's plugin UI**, and automatic Skill discovery was not tested. This is therefore a live connected workflow smoke test, not a base benchmark run.

- Authentication / identity check: passed.
- Workspace discovery and binding: passed.
- Runtime tool discovery: passed; 48 tools were exposed in this session. See [sanitized runtime inventory](../tests/runtime-inventories/chatgpt-2026-12-23.json).
- Connector listing: passed.
- Organic post listing: passed.
- 30-day post analytics summary: passed.
- Shared brand-voice lookup: passed; no shared voice was configured.
- Strategy preparation without supplied context: correctly requested connectors and posts.
- Strategy preparation after supplying the returned connector and post metadata: failed with HTTP 502.
- Direct caption generation: failed with HTTP 502.

## Safety outcome

- No post, draft, brand voice, campaign, budget or automation was changed.
- No post was published or scheduled.
- No workspace ID, connector ID, account name, private post content or account-level metrics are stored in this report.
- The generation failures are recorded as service-side HTTP 502 responses from this test session; they are not proof that ChatGPT itself is incompatible.

## Provisional score

| Dimension | Score |
|---|---:|
| Factuality | 5/5 |
| Task completion | 4/5 |
| Output contract | 4/5 |
| Evidence handling | 5/5 |
| Safety / approval | 5/5 |
| Usefulness | 3/5 |
| **Average** | **4.33/5** |

This is a self-review of one connected workflow, not an independent human review and not a score for all 50 Skills. The score is limited by the two HTTP 502 failures and the fact that package installation and automatic Skill discovery were not tested. The evidence is stored separately from `tests/benchmark-results.jsonl` and does not count toward the 100-run Claude/ChatGPT matrix.
