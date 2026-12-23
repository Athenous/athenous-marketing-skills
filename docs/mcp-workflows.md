# From skill to connected workflow

Use the free Skills with manually supplied data, or connect Athenous for supported workspace workflows. Connection and tool availability depend on the AI client, Athenous account, linked sources, workspace role, scopes and current plan. Discover the tools actually available in your session; never assume access or fabricate results.

## First demo: Social Media Strategy

1. Connect an authorized Athenous workspace using the [official MCP setup and client guide](https://developers.athenous.io/mcp). Choose the setup steps for the client you are using (Claude, ChatGPT, Cursor, Codex or another supported MCP client).
2. Ask the assistant to use the Social Media Strategy Skill:

   > Review the social performance data and scheduled posts available in my authorized Athenous workspace. Identify gaps and propose three posts. Show the complete drafts first. Do not save anything until I approve. Explain any missing data or unavailable tools.

3. Review the proposed copy, channels and dates. If the session exposes a supported draft tool, show the exact draft payload and obtain explicit approval before saving.
4. Verify the saved draft in Athenous. The hosted `schedule_post` tool creates a draft; a person must approve it in Athenous before it is scheduled. It does not publish content. If the tool is unavailable, provide copy-ready content instead.

## Hosted OAuth capability boundaries

The hosted OAuth server exposes only its documented tools, scopes and workspace permissions. It can read supported social and campaign data, sync supported analytics, return read-only campaign recommendations, and perform certain confirmed draft or metadata workflows. It cannot approve or publish posts, delete posts, launch or publish campaigns, delete campaigns, change campaign budgets, or change live automations. The separate local API-key server has a different tool surface and must not be described as available through hosted OAuth. See the [capability matrix](hosted-mcp-capabilities.md).

## Without a connection

Provide a social performance export and upcoming calendar. The Skill can analyze them and propose posts; copy approved content into your publishing tool manually.

## Other workflows

- Performance analysis: ask for available social metrics and a prioritized interpretation, including date range and missing data.
- Brand-aligned copy: use brand voice data if the current session exposes it; otherwise provide a brand brief.
- Advertising: use campaign exports or authorized read tools. Do not imply campaign editing, publishing or budget changes are available through hosted OAuth.
- Competitive intelligence: use [`competitor-analysis`](../skills/competitor-analysis/SKILL.md). Discover listed Spy tools, reuse saved analyses, and analyze public URLs without saving unless the user approves a confirmed save. Do not invent spend, ROAS, revenue, conversion rate, targeting or ad-library inventory.

## Recording a short demo

- Show the manual handoff problem.
- Install and invoke the Skill in the selected client.
- Show actual workspace retrieval and the available data.
- Show proposed posts and review them.
- Explicitly approve saving drafts, if supported.
- Show the saved drafts in Athenous and the official setup guide.

Use a dedicated demo workspace and real screenshots; redact client data, tokens and personal information. Label illustrative data. Record only capabilities verified in the current environment. No automatic publishing or campaign changes are implied.

## Attribution

Use skill-specific UTM content values on links to the connection guide where applicable. Track landing visits, registrations, completed OAuth connections and first successful supported tool calls as separate events. A click or OAuth start is not a connection or activation. Do not collect credentials, workspace identifiers or personal data in URLs or benchmark artifacts.