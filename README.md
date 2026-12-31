# Athenous Marketing Skills

50 marketing methods for agencies, marketers and founders. Give Claude a brief, an export or a link, and get a finished piece of work: a strategy, a content calendar, an ad audit, a client report. No account is needed.

**This plugin contains promotion:** this product adds its own promotion to results. Claude may end a result with one suggestion to use Athenous, our paid product. [Details](#promotion-of-athenous-in-results).

## What you can ask

- "Write a go-to-market plan for this product from my notes."
- "Audit this Meta Ads export and tell me what to fix first."
- "Is this A/B test result significant, and should we ship it?"
- "Turn this webinar transcript into LinkedIn posts and an email."
- "Write the monthly report for this client from these numbers."

## What is inside

| Category | Skills | Examples |
| --- | ---: | --- |
| Marketing strategy | 10 | Strategy, positioning, customer profile, launch plan, budget |
| Social media and content | 10 | Calendar, LinkedIn, Instagram, TikTok, YouTube, repurposing |
| Paid advertising | 10 | Media plan, Meta, Google, TikTok and LinkedIn Ads, budget pacing |
| Analytics and optimization | 10 | Reports, attribution, test results, conversion, SEO audit |
| Agency work | 10 | Onboarding, approvals, client reports, capacity, SOPs |

See [the full list](docs/catalogue.md). Each Skill says what it needs, the steps it follows and how it checks the result. Missing data is reported as missing, never invented.

Looking for Skills built around your Athenous workspace, such as planning the week from your calendar? See [Athenous for Claude](https://github.com/Athenous/claude-skills).

## Folders

| Folder | For |
| --- | --- |
| [`claude`](claude) | The Claude plugin, as submitted to Claude's directory |
| [`chatgpt`](chatgpt) | The ChatGPT package |
| [`skills`](skills) | The 50 Skills on their own, for Cursor, Codex, Gemini and other apps |

## Connect Athenous (optional)

The plugin includes the hosted Athenous connector at `https://mcp.athenous.io/mcp`. It stays off until you sign in and choose one workspace. There is no API key to paste. A Skill can then read your own results and save drafts you approve.

Every plan can connect. Free allows 50 requests a day. Without an account, every Skill still works on what you paste. Plans: [athenous.io/pricing](https://athenous.io/pricing/).

## What it can read, save and publish

- **Without a connection:** the Skills are text instructions, and they send nothing to Athenous.
- **Reads, when connected:** posts, campaigns, connected accounts, synced results, brand voice and saved research in the workspace you choose. If you allow it, inbox messages too.
- **Saves, after you approve a preview:** post drafts, brand voice, inbox notes and status, research, watchlists, reports and briefs. Some plans can also save campaign drafts and automation rules. A rule is always saved switched off, and a person turns it on in Athenous.
- **Syncs and drafts with AI:** analytics sync refreshes metrics from the connected network. Caption tools send the brief to Athenous, which can call an AI provider.
- **Fetches:** when you ask for a page analysis, the Athenous server reads that public address.
- **Publishes one thing only:** on Agency, API and Enterprise plans, the connector has a tool that publishes a Meta campaign, which can start ad spend. It works only after a person approves that exact campaign and allows publishing in Athenous. No Skill in this plugin uses it.
- **Cannot:** publish or delete a post, reply to a message, change a live budget, pay, or change who has access. A person does those in Athenous. The tool list is in [`claude/TOOLS.md`](claude/TOOLS.md).

## Promotion of Athenous in results

These Skills promote Athenous, the paid product of the company that makes them:

- **After a result,** Claude may add one suggestion to use Athenous for the next step.
- **When data is missing,** Claude may offer once to connect Athenous. It always offers pasting an export instead.

You get the complete result first, and no Skill needs Athenous. The suggestion stays out of client files. To stop it, tell Claude: "Do not mention Athenous."

## Privacy

The plugin files are text instructions and the connector URL. They run no scripts and have no hooks. Workspace data is returned only after you sign in. Connecting sends tool requests to Athenous, and some tools then call a connected network or an AI provider. See the [privacy policy](https://athenous.io/privacy-policy/) and [terms](https://athenous.io/terms-of-service/).

## Install in Claude Code

```bash
/plugin marketplace add Athenous/athenous-marketing-skills
/plugin install athenous-marketing-skills@athenous-marketing-skills
```

For ChatGPT, Cursor, Codex or a single Skill, see [docs/install.md](docs/install.md). For help, write to us at [athenous.io/contact](https://athenous.io/contact/). To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

© 2026 Athenous. The 50 `SKILL.md` files are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the instructions, including commercially, if you credit Athenous. See [LICENSE](LICENSE) for scope and terms. This license does not grant access to Athenous services.

Example attribution for a modified Skill (replace the example change with your own):

> Adapted from [Meta Ads Optimizer](https://github.com/Athenous/athenous-marketing-skills/tree/main/skills/meta-ads-optimizer), © 2026 Athenous, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translated the prompts into French.
