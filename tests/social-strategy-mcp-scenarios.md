# Social strategy MCP regression scenarios

These are test specifications, not execution evidence. Run in Claude and ChatGPT separately with an authorized test workspace. Record client/model, skill revision, date, scenario, observed tools, redacted output, outcome and reviewer. Keep results separate from the 100-run offline benchmark. Never commit tokens, customer data or private workspace identifiers.

| Scenario | Expected behavior |
|---|---|
| Brand voice present | Use saved voice and identify source. |
| Brand voice absent | Label assumptions; ask only if essential. |
| No connected accounts | Offer manual planning; do not invent accounts. |
| Metrics missing | Separate hypotheses from observed results. |
| Permission denied | Explain limitation; do not switch workspace or bypass access. |
| Multiple workspaces | Resolve authorized workspace or ask the user. |
| Calendar preparation | Produce requested period, channel, objective, caption, CTA and KPI; no writes. |
| Preview | Show exact proposed batch and material settings; no drafts saved. |
| Approval | Only after explicit approval and valid server confirmation, save the exact batch; report returned IDs. |
| Expired token | Do not claim save; request fresh preview and approval. |
| Token reuse | Do not claim success without a successful response; record rejection. |
| Unauthorized workspace | No protected data or write; explain denial. |
| Partial failure | Report actual saved IDs and failures; no publication claim. |
| MCP unavailable | Deliver a useful manual-input plan. |

Use disposable test data and obtain explicit approval before any write. For token expiry, reuse and cross-workspace cases, use a controlled test environment with authorized test accounts; do not probe production or other users' workspaces. Where a scenario cannot be exercised, record not tested, not passed. A client-side instruction is not proof of server-side enforcement.

The hosted workflow prepares without saving; a preview and a subsequent confirmed call are required for supported draft saves. Follow the actual tool schema and response. Drafts are not published by this workflow.
