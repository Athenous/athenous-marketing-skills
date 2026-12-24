# First-use onboarding and measurement

## Product promise

The user should get a complete result from a Skill before being asked to create an Athenous account. The funnel is:

**Discover → Install/open → First useful result → Optional connect → First connected workflow → Repeat use → Paid conversion**

A download is not an installation. An installation is not a successful first run. An OAuth connection is not a completed workflow. Report each stage separately.

## First-use experience

### 1. Discover

The visitor arrives from GitHub, a search result, LinkedIn, a community post or an Athenous page.

- Explain the outcome in plain language.
- Show who the Skill is for and what input it needs.
- State clearly that no Athenous account is required for standalone use.
- Offer one-Skill, category-pack and all-50 downloads where those assets exist.
- Make the 50-Skill library the canonical collection page.

### 2. Install or open

Show only the installation steps relevant to the selected client. Do not promise automatic discovery where the client requires manual upload or copying.

Use client-specific setup pages for Claude and ChatGPT. Keep Cursor and other Agent Skills-compatible client instructions separate. Installation instructions should identify the exact supported package format and current provider UI.

### 3. First useful result

The user should be able to run the selected Skill with a brief, URL, export, file or pasted data.

- Provide a realistic example prompt.
- Explain the expected output.
- Make missing-data handling visible.
- Keep the full result available without registration.
- Do not silently send prompt content, uploaded files or client data to analytics.

### 4. Contextual optional connection

After the Skill returns its result, offer at most one relevant next step. Examples:

- Social planning → review connected social performance or prepare supported drafts.
- Paid-media analysis → compare recommendations with supported campaign data.
- Agency delivery → coordinate client workspaces and team review.
- Reporting → centralize available analytics and recurring reviews.

The CTA must be specific to the Skill and client. If the user has not connected Athenous, explain what connection adds and what remains manual. Never make connection a condition for receiving the Skill output.

### 5. First connected workflow

Use a read-first experience:

1. Explain which Athenous workspace will be accessed.
2. Ask the user to connect and authorize through the official client setup.
3. Discover the tools and schemas exposed in the current session.
4. Read only data the user is authorized to access.
5. Return a useful analysis with date range, sources and missing data.
6. If a supported write exists, show the exact proposed content and destination and obtain explicit approval.
7. Verify success from the tool response. A hosted social draft is a draft, not a scheduled or published post.

### 6. Repeat use and upgrade

Upgrade prompts should follow a demonstrated limit or recurring need—not a generic timer. Examples include additional team collaboration, more client workspaces, supported connected data, or higher plan limits. Show the applicable plan requirement only after verifying current product entitlements.

## Event taxonomy

Events should be emitted by the surface that can truthfully observe them. Do not fabricate downstream events from clicks.

| Event | Trigger | Required properties |
|---|---|---|
| `skills_catalogue_viewed` | Canonical library page loads | `page_id`, `source`, `campaign` |
| `skill_detail_viewed` | A Skill detail or anchor is opened | `skill_slug`, `page_id` |
| `skill_download_clicked` | Download link is clicked | `skill_slug` or `pack_id`, `client`, `placement` |
| `skill_download_completed` | Browser/server can confirm a completed file response | `skill_slug` or `pack_id`, `client` |
| `skill_install_confirmed` | User explicitly confirms installation in a supported onboarding UI | `skill_slug`, `client`, `confirmation_method` |
| `skill_first_run_confirmed` | Client integration or explicit user confirmation records a first run | `skill_slug`, `client`, `skill_version` |
| `mcp_connect_clicked` | User clicks the client-specific connect CTA | `skill_slug`, `client`, `placement` |
| `mcp_connection_success` | OAuth/client callback confirms connection | `client`, `connection_type` |
| `first_live_data_retrieved` | A successful authorized read returns data | `client`, `tool_category`, `workspace_count_bucket` |
| `first_draft_saved` | A supported draft write returns a confirmed success | `client`, `channel`, `skill_slug` |
| `signup_completed` | Account creation is confirmed | `source`, `campaign`, `content` |
| `workspace_created` | First workspace creation is confirmed | `source`, `plan` |
| `subscription_started` | Billing system confirms a paid subscription | `plan`, `billing_interval`, `source` |

### Events that must not be inferred

- A download click does not prove a download completed.
- A download does not prove installation.
- A page view does not prove a Skill was run.
- A CTA click does not prove OAuth started.
- An OAuth redirect does not prove connection success.
- A connection does not prove that a live data read succeeded.
- A draft request does not prove a draft was saved.
- A saved draft does not mean it was scheduled or published.

Where the AI client cannot expose installation or execution telemetry, use an optional explicit confirmation in the onboarding UI or mark the stage as **unobserved**. Do not add hidden telemetry to standalone Skill instructions.

## Attribution model

Use standard UTMs consistently:

- `utm_source`: github, linkedin, organic, website, community, producthunt
- `utm_medium`: readme, social, organic, referral, email
- `utm_campaign`: marketing_skills
- `utm_content`: exact Skill slug, pack slug or page placement
- `client`: claude, chatgpt, cursor, other (only when known)

Persist first-touch and last-touch attribution through account creation where consent and applicable law permit. Keep attribution fields separate from workspace content and credentials. Do not place email addresses, workspace IDs, account IDs, prompts, post text, exports, tokens or other personal/customer data in URLs or analytics properties.

Use consent-aware analytics and the site's published privacy controls. Apply retention limits and access controls. Product events should be aggregated for funnel reporting wherever possible.

## Dashboard and decision metrics

| Metric | Definition |
|---|---|
| Visitor-to-download rate | Unique visitors with completed download / unique library visitors |
| Download-to-install confirmation | Confirmed installs / completed downloads |
| First-run rate | Confirmed first runs / confirmed installs |
| Connect intent rate | Connect clicks / confirmed first runs |
| Connection success rate | Successful connections / connect starts |
| First-data rate | First successful reads / successful connections |
| First-workflow rate | Confirmed useful workflow completions / successful connections |
| Signup conversion | Confirmed signups attributed to Skills / unique Skill visitors |
| Paid conversion | Paid subscriptions attributed to Skills / attributed signups |
| 30-day repeat usage | Users with another successful workflow within 30 days / first-workflow users |

Segment by Skill, pack, client, audience (agency/freelancer/founder where voluntarily supplied), source and campaign. Do not optimize for GitHub stars as a substitute for activated users or paid conversion.

## Initial experiments

1. **Featured Skill vs. all-50 download:** test whether a focused first Skill produces more first-run confirmations than an all-in download.
2. **Standalone-first vs. connect-first CTA:** preserve free use in both variants; compare first useful result and successful connected workflow, not raw clicks.
3. **Agency pack vs. individual Skills:** compare agency-qualified signups and first connected workflows.
4. **Client-specific onboarding:** compare Claude and ChatGPT installation and first-run completion after real tests validate the instructions.

Run experiments with a defined audience, primary metric, guardrail and minimum observation window. Do not announce a winner from a handful of clicks.

## Implementation ownership

- **Marketing website:** page views, Skill detail views, download clicks/completions, CTA clicks, UTM capture and consent.
- **Athenous app/backend:** signup, workspace creation, OAuth success, successful authorized data reads, confirmed draft saves and subscription events.
- **AI clients:** installation and first-run confirmation only where the client exposes reliable telemetry or the user explicitly confirms it.
- **Reporting:** join attribution using a privacy-safe identifier under the applicable consent and retention policy.

The standalone Skill package must remain useful if analytics, Athenous, MCP or the website connection is unavailable.
