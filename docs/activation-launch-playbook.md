# Activation and launch playbook

## P0: connected onboarding

- Start from the [connection guide for Claude](https://athenous.io/integrations/mcp/claude/?utm_source=github&utm_medium=skill&utm_campaign=skills_launch&utm_content=activation-launch-playbook-claude) or [ChatGPT](https://athenous.io/integrations/mcp/chatgpt/?utm_source=github&utm_medium=skill&utm_campaign=skills_launch&utm_content=activation-launch-playbook-chatgpt). Check current plan and client eligibility before starting. Skills also work with manual exports.
- Use an authorized demo workspace, never a customer workspace for a public demo.
- Verify available tools and linked sources in the actual client. If a tool is absent or access is denied, explain the limitation and continue with a manual export.
- For social drafts, show exact proposed content and destination; request explicit approval before saving. Verify the tool result and the draft in the workspace. Do not imply publication.
- Release owner must test each supported plan and client end to end before advertising connected availability. Record results in the release checklist; this document does not establish eligibility or enforce it.

## P0: attribution

Use distinct links for each skill and client. Example:

`https://app.athenous.io/register?utm_source=github&utm_medium=skill&utm_campaign=skills_launch&utm_content=social-media-strategy`

Use a client-specific content suffix when distributing through a client guide. Preserve campaign parameters through registration where consent and applicable privacy rules permit. Test password and OAuth registration separately. Never put workspace identifiers, email addresses or tokens in campaign URLs.

Measure distinct events: guide visit, registration completed, authorized connection completed, and first successful supported tool call. Track first successful draft creation as a separate, workflow-specific event where draft creation is actually supported and applicable. Deduplicate by event ID; report by skill and client where attribution is available. A click or read is not activation. Define attribution window and consent policy before launch. Backend instrumentation and end-to-end verification are required; URL parameters alone do not prove attribution.

## P1: five demonstration workflows

Use real, consented demo data; label illustrative material. Record the client, skill version, date, and available tools. Do not show credentials or customer information.

| Workflow | Before | After | Evidence to capture |
|---|---|---|---|
| Social Media Strategy | Manually export social results and calendar | Identify gaps, propose posts, approve supported draft saves | Actual retrieval and saved draft |
| Content Calendar | Assemble dates and channels in a sheet | Produce a channel calendar from supplied inputs | Calendar output and assumptions |
| LinkedIn Content Creator | Collect brand context and draft manually | Produce reviewed channel-native copy | Brief and final copy |
| Meta Ads Optimizer | Inspect campaign exports manually | Prioritized recommendations from the same export | Evidence and limitations; no campaign changes |
| Marketing Audit | Assemble scattered marketing reports | Produce an evidence-based audit and action plan | Input inventory and prioritized findings |

These are recording plans, not completed videos or claims of live tool availability. Use the manual path when a connected operation is unavailable.

## P1: before and after

For each demo, show the same input and task in both paths. Compare handoff steps and outputs, not invented time savings. Explain that manual skills are free to use and connected capabilities depend on eligibility and actual tools.

## P1: distribution

Publish one workflow per week on LinkedIn. Include the problem, a real before/after, a short clip once recorded, and a skill-specific tracked link. Reuse the same evidence in the README and relevant directory submissions. Do not claim directory acceptance or publish client data without permission.

## Launch checklist

- [ ] Verify current plan eligibility and actual tool availability in each client.
- [ ] Test approved draft creation and unavailable-tool fallback.
- [ ] Verify registration attribution for password and OAuth flows with consent.
- [ ] Record and review the five demos; add real screenshots with descriptive alt text.
- [ ] Publish weekly posts and record results.
- [ ] Review first successful supported tool calls, draft creation where applicable, and registration conversion by skill, not just clicks.
