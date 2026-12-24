# Athenous Skills

A collection of **50 ready-to-use AI marketing workflows** for agencies, marketers, founders and campaign managers.

**Designed for use with ChatGPT, Claude, Cursor and other Agent Skills-compatible clients**

Skills can be used without an Athenous account wherever the workflow can run on a brief, export, URL or pasted result. Connecting Athenous is optional and only helps when the current session actually exposes the needed tools.

| | Paste an export | Connect Athenous |
|---|---|---|
| Your data | You download it and paste it in each time | Your assistant reads your synced results |
| Finished posts | You copy them over | The assistant can create a draft where supported; a person approves it in Athenous before scheduling |
| Access | Skills work without a connection | Connected actions depend on exposed tools, plan, permissions and linked accounts |

**[Connect Athenous to ChatGPT](https://athenous.io/integrations/mcp/chatgpt/)** or **[connect Athenous to Claude](https://athenous.io/integrations/mcp/claude/)**, or **[create an Athenous account](https://app.athenous.io/register)** to explore connected workflows. Draft-saving availability depends on your plan and permissions.

Each Skill is a standalone `SKILL.md` with:
- a clear task description and activation guidance
- required inputs and a missing-information strategy
- a specialist workflow with concrete steps
- a defined output contract and copy/paste starter prompt
- an example invocation and quality checks
- optional Athenous MCP guidance where live data or actions may help

**Skills are instructions, not executable integrations.** They work with user-provided information without Athenous MCP. When Athenous MCP is connected, the agent must discover the tools and schemas actually exposed in that session. Installing Skills does not connect accounts, grant permissions or make unsupported platform operations possible.

## From recommendations to drafts with Athenous MCP

**The Skill gives your assistant marketing expertise. Athenous connects it to your authorized workspace.**

| Without Athenous | With Athenous MCP |
|---|---|
| Export data and upload it to your assistant | Read authorized, connected workspace data where supported |
| Ask the assistant to analyze the export | Analyze available results in the assistant |
| Copy approved content into your publishing tool | Save supported social posts as drafts after approval |
| Repeat the export and handoff | Continue reviewing drafts in Athenous |

Start with the [Social Media Strategy workflow](skills/social-media-strategy/SKILL.md) and try this prompt:

> Use the Social Media Strategy skill for my authorized Athenous workspace. Review available social performance and scheduled posts for next week. Identify gaps and propose three posts. Show me the drafts first; do not save anything until I approve. If a required tool or data source is unavailable, explain what is missing.

[Connect Athenous to Claude](https://athenous.io/integrations/mcp/claude/?utm_source=github&utm_medium=readme&utm_campaign=claude_skills_launch&utm_content=social_workflow) · [Create an account](https://app.athenous.io/register?utm_source=github&utm_medium=readme&utm_campaign=claude_skills_launch&utm_content=social_workflow)

Skills remain free to use without a connection. Connected capabilities depend on your plan, permissions, available tools and linked accounts. Drafts are not published automatically. Advertising skills can also work with manual exports; do not assume ad data or campaign changes are available through MCP.

See the [workflow walkthrough](docs/mcp-workflows.md), [hosted MCP capability matrix](docs/hosted-mcp-capabilities.md), [per-Skill MCP capability matrix](docs/mcp-capability-matrix.md), [troubleshooting](docs/troubleshooting.md), [multi-Skill agency workflows](docs/agency-workflows.md), [skill-to-product conversion map](docs/skill-to-product-map.md), and [first-use onboarding and measurement](docs/first-use-onboarding-and-measurement.md).

## ChatGPT plugin

The repository includes an Agent Plugin manifest, 50 Skill folders and an optional hosted Athenous MCP configuration intended for compatible ChatGPT environments. This confirms the files are packaged; it does **not** by itself verify installation, Skill discovery, OAuth connection or runtime execution in ChatGPT. See the [benchmark status and protocol](docs/benchmarking.md) for what has and has not been tested.

- [ChatGPT installation and connection guide](docs/chatgpt.md)
- [Claude setup guide](docs/claude.md)
- [Compatibility matrix](docs/compatibility-matrix.md)
- [Athenous ChatGPT setup](https://athenous.io/integrations/mcp/chatgpt/)
- Plugin manifest: `plugin.json`
- MCP configuration: `mcp.json`

Keep these stages separate: manual Skill installation, automatic Skill discovery, Skill execution, MCP connection, MCP tool discovery, and a successful end-to-end workflow. This repository does not claim automatic discovery or installation in ChatGPT or Claude.

ChatGPT/plugin availability depends on your ChatGPT plan and workspace settings. Athenous permissions and available actions depend on your Athenous plan, workspace role and connected accounts.

## Quick start

### Claude Code — plugin installation

From a Claude Code session:

```bash
/plugin marketplace add Athenous/athenous-marketing-skills
/plugin install athenous-marketing-skills@athenous-marketing-skills
```

The plugin includes the Athenous connection. It stays off until you sign in to Athenous: type `/mcp` in Claude Code. The Skills work without it.

If you prefer direct installation, clone the repository and copy the selected Skill folders into your project's `.claude/skills/` directory:

```bash
git clone https://github.com/Athenous/athenous-marketing-skills.git
mkdir -p .claude/skills
cp -R athenous-marketing-skills/skills/* .claude/skills/
```

That copy does not install `.mcp.json`. Register `https://mcp.athenous.io/mcp` in the client's MCP configuration before `/mcp` sign-in. See [docs/claude.md](docs/claude.md).

### Cursor

Copy selected Skill folders into your project's `.cursor/skills/` directory (or use the Agent Skills location supported by your Cursor version):

```bash
mkdir -p .cursor/skills
cp -R athenous-marketing-skills/skills/* .cursor/skills/
```

Copying Skill folders does not register Athenous MCP. Add `https://mcp.athenous.io/mcp` in Cursor's MCP settings before signing in.

### Codex and other Agent Skills-compatible clients

Copy selected Skill folders into the `.agents/skills/` directory supported by your project/client:

```bash
mkdir -p .agents/skills
cp -R athenous-marketing-skills/skills/* .agents/skills/
```

Copy-only installs do not register Athenous. Add the hosted server `https://mcp.athenous.io/mcp` in that client's MCP configuration before sign-in.

Client support and discovery paths can change. Check your AI client's current Skills documentation if it does not automatically discover the files. The Skill content is plain Markdown and can also be opened and used manually.

## How to use a Skill

1. Install the Skill or open its `SKILL.md`.
2. Ask for the task by name or describe the task clearly.
3. Use the included **Copy/paste prompt** as a starting point.
4. Provide the requested exports, links, business context or creative assets.
5. Review the result, assumptions and data gaps before acting.

Example:

```text
Use meta-ads-optimizer for the Acme account.
Goal: improve qualified lead volume without increasing monthly spend.
Period: the last 30 complete days.
Here are the campaign and ad-level exports: [attach files].
Audit performance, identify the biggest bottlenecks and return prioritized
recommendations. Do not change live campaigns.
```

## What the Skills say about Athenous

Every Skill works on its own and gives you the complete result. When a Skill needs data and you haven't given it any, it offers two choices once: connect Athenous or paste an export. After the result, the Skill asks your assistant to add one short suggestion for a next step in Athenous. It stays out of client-facing files, and you can tell your assistant to leave it out. The links include the Skill's name so we can see which Skills are useful.

## Connect Athenous MCP (optional)

Athenous MCP is a separate data and action connection. Connect it using the current instructions provided by Athenous. Once connected, a Skill may use only the tools, fields and operations actually exposed to the current session and authorized for the active user/client.

- Start with read-only analysis when available.
- Never assume an account, integration, report, metric or write operation exists.
- Keep client/workspace data isolated.
- Before publishing, changing budgets, editing campaigns, inviting users or performing another consequential write, show the exact proposed action and obtain explicit confirmation.
- Never put API keys, tokens or passwords in Skill files.

## Requirements

To use these Skills, you need:

- An AI assistant that supports Skills, such as [Claude](https://claude.ai/), [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview), [Cursor](https://cursor.com/), or another compatible agent.
- For live marketing account data: an [Athenous account](https://app.athenous.io/) and the [Athenous MCP connection](https://mcp.athenous.io/mcp), with the relevant advertising or social accounts connected and authorized.
- No Athenous MCP connection is required to use the Skills with pasted exports, uploaded reports, URLs or other information you provide manually.

The exact subscription or plan required depends on the AI client and its current Skills support. Check the provider's current requirements.

## Support

The Athenous Skills collection is **free to access**.

Need help? Contact [**contact@athenous.io**](mailto:contact@athenous.io).

Learn more about [Athenous](https://athenous.io/).

## Catalogue

Version **1.0.0** contains 50 Skills across five categories. The repository's [catalogue.json](catalogue.json) is the canonical list; see the [full catalogue](docs/catalogue.md) and [website synchronization contract](docs/website-catalogue-sync.md). The separate [48-prompt catalogue](https://athenous.io/skills/) is not the same product as these 50 standalone Skills.

| Category | Skills |
|---|---:|
| Marketing strategy | 10 |
| Social media and content | 10 |
| Paid advertising | 10 |
| Analytics and optimization | 10 |
| Agency workflows and automation | 10 |
| **Total** | **50** |

## Quality principles

- Each Skill has a distinct domain and task; it is not just a renamed generic prompt.
- Inputs, assumptions, evidence and limitations are explicit.
- Outputs are designed to be handed to a marketer, agency team or client.
- Recommendations are prioritized by impact, confidence, effort and risk.
- Unknown data is labeled rather than fabricated.
- Live actions require explicit user confirmation and server-side authorization.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance and [SECURITY.md](SECURITY.md) for responsible disclosure.

## License

© 2026 Athenous. The 50 `SKILL.md` files are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the instructions, including commercially, if you credit Athenous. See [LICENSE](LICENSE) for scope and terms. This license does not grant access to Athenous services.

Example attribution for a modified Skill (replace the example change with your own):

> Adapted from [Meta Ads Optimizer](https://github.com/Athenous/athenous-marketing-skills/tree/main/skills/meta-ads-optimizer), © 2026 Athenous, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translated the prompts into French.
