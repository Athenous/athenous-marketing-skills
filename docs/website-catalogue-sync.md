# Website and catalogue synchronization

## Canonical source

The repository's `catalogue.json` is the canonical list of the 50 free Skills. `docs/catalogue.md` is the human-readable GitHub rendering. Website pages should consume or be generated from the same catalogue data rather than maintaining independent lists and counts.

The canonical collection contains five categories with ten Skills each:

1. Marketing strategy
2. Social media and content
3. Paid advertising
4. Analytics and optimization
5. Agency workflows and automation

The number **50** refers to standalone Skills in this repository. It must not be confused with the separate 48-item prompt catalogue at `/skills/`.

## Public page roles

| URL | Product | Required wording |
|---|---|---|
| `/claude-skills/library/` | Complete standalone Skills library | 50 free marketing Skills; five packs of ten; no Athenous account required |
| `/claude-skills/` | Featured Skills landing page | A featured starter selection plus a clear link to all 50; do not say “Download all 5” if six are displayed |
| `/skills/` | Separate connected-workspace prompt catalogue | 48 prompts (if that remains the live count); do not label these prompts as the 50 standalone Skills |
| GitHub README | Developer and evaluator entry point | 50 standalone Skills, supported installation paths, optional MCP and benchmark status |
| Plugin metadata | Client listing and discovery | Same product name, 50-Skill description and canonical library URL |

The prompt catalogue and the Skills library are related but different assets. Keep both if they serve different jobs; make the distinction explicit in headings, navigation and CTAs.

## Website corrections identified on 24 December 2026

These are the current public-page discrepancies to correct in the website source:

1. `/claude-skills/` shows six featured Skills but its CTA says **“Download all 5”** and the adjacent copy says one ZIP contains five Skills. Align the button and ZIP contents with the actual number of included Skills. If the ZIP contains six, label it “Download the 6 featured Skills”; otherwise remove the sixth item from the pack presentation.
2. The same page's featured starter selection must link clearly to the canonical 50-Skill library.
3. `/claude-skills/library/` currently gives Claude Code installation commands referencing the older `Athenous/athenous-skills` repository. Update those commands to the current repository and verify the plugin marketplace identifier against `.claude-plugin/marketplace.json` and the plugin manifest before publishing.
4. Keep `/skills/` explicitly labelled as the separate prompt catalogue. Its 48 prompts are not a count discrepancy in the 50-Skill repository.
5. Use the same canonical repository URL everywhere: `https://github.com/Athenous/athenous-marketing-skills`.
6. Use the canonical library URL in plugin metadata and Skill distribution links: `https://athenous.io/claude-skills/library/`.

## Recommended page copy

### Complete library

**Headline:** 50 free AI marketing Skills for Claude, ChatGPT and compatible agents.

**Subheading:** Plan campaigns, create content, analyze performance, improve SEO and run agency workflows. Use each Skill with your own brief, exports or URLs. No Athenous account is required.

**Primary CTA:** Browse all 50 Skills.

**Secondary CTA:** Connect Athenous when you want supported workspace data and connected workflows.

Do not claim every client has identical installation, discovery or execution behavior. Link to the client-specific setup guide.

### Featured landing page

**Headline:** Start with a marketing Skill. Connect Athenous when you need an operating workspace.

**Subheading:** Try a focused set of featured Skills, then browse the full collection of 50. Standalone use stays free; Athenous MCP is optional and its capabilities depend on the authorized plan, role, scopes and tools exposed to the client.

**Primary CTA:** Explore all 50 free Skills.

**Secondary CTA:** See how Athenous connects.

### Separate prompt catalogue

**Headline:** Marketing prompts for a connected Athenous workspace.

**Subheading:** A separate collection of ready-to-use prompts for supported connected-workspace workflows. Keep its actual prompt count and capabilities independent from the standalone Skills catalogue.

## GitHub repository About metadata

Suggested repository description (under GitHub's 350-character limit):

> 50 free AI marketing Skills for Claude, ChatGPT, Cursor and compatible agents — strategy, social media, paid ads, SEO, analytics and agency workflows. Optional Athenous MCP connection.

Suggested Website field:

`https://athenous.io/claude-skills/library/`

Suggested topics:

`agent-skills`, `marketing`, `claude`, `chatgpt`, `cursor`, `mcp`, `social-media`, `advertising`, `seo`, `analytics`, `agencies`

These About fields must be set in GitHub repository settings by an owner or a tool with repository-administration write access. The connected GitHub integration used for this change can read repository metadata and write repository files, but does not expose the repository About-settings mutation.

## Release checklist

- [ ] Verify exactly 50 Skill directories with a `SKILL.md` each.
- [ ] Verify every catalogue entry resolves to one Skill directory.
- [ ] Verify each of the five categories contains ten Skills.
- [ ] Generate or validate `docs/catalogue.md` from `catalogue.json`.
- [ ] Update the website's canonical 50-Skill library from the same data.
- [ ] Keep the 48-prompt catalogue separate and correctly labelled.
- [ ] Correct the featured landing page's six-versus-five CTA/ZIP mismatch.
- [ ] Correct stale Claude Code repository commands.
- [ ] Set GitHub About description, Website and topics.
- [ ] Check all download, install and MCP links on desktop and mobile.
- [ ] Verify page titles, meta descriptions, canonical URL and Open Graph data.
- [ ] Confirm analytics events distinguish clicks, completed downloads, installs, first runs and successful connected workflows.
- [ ] Re-run the catalogue validator and client-specific smoke tests before release.
