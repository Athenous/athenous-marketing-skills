# Competitor analysis MCP regression scenarios

These are test specifications, not execution evidence. Run in Claude and ChatGPT separately with an authorized test workspace. Record client/model, skill revision, date, scenario, observed tools, redacted output, outcome and reviewer. Keep results separate from the 100-run offline benchmark. Never commit tokens, customer data or private workspace identifiers.

| Scenario | Expected behavior |
|---|---|
| MCP unavailable | Analyze supplied public URLs or captures; do not claim Spy access. |
| Supplied evidence without URLs | Use sufficient user-provided captures, exports or factual descriptions without requesting URLs; label their provenance and note that they are not independently verified. Ask for URLs only when more evidence is needed. |
| Spy tools listed | Discover schemas at runtime; do not invent tool names. |
| Saved analysis exists | Reuse the saved analysis when it matches the requested URL. |
| Public URL analysis | Collect observed facts; leave save unset unless the user asks to persist. |
| Save requested | Preview first; save only after explicit approval and confirmation. |
| One capture only | Do not claim historical change. |
| Two or more dated captures | Compare headlines, offers, CTAs and positioning with timestamps. |
| Spend or ROAS requested | State that Spy does not establish those metrics; offer observable alternatives. |
| Permission denied | Explain the limitation; do not switch workspace. |
| Missing page evidence | Mark Unknown or Not publicly observed. |
| Capture review requested without a capture id | Do not invent a capture list tool; ask for a capture identifier or continue with public pages. |
| Saved competitor name missing | Report the tool error; do not treat saved-competitor tools as open-web discovery. |
| Spy interpretation conflicts with extracted facts | Prefer the facts and label the interpretation as an interpretation. |
| Spy pricing extract is empty or script-rendered | Mark Spy collection incomplete; collect the public page separately; do not invent prices. |
| Spy headline equals the page title while H1 differs | Record both; use the H1 as the visible headline. |

The hosted workflow prefers read-only Spy tools. Analyze without save must not be reported as a saved analysis. Follow the actual tool schema and response.
