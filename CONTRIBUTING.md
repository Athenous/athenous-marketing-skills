# Contributing

- Add one directory per Skill under `skills/`, containing `SKILL.md`. Edit Skills there only, never in `claude/skills` or `chatgpt/skills`: those are copies. Then run `node scripts/sync-agents.mjs`.
- Keep files for one app in that app's folder. Claude's directory reads the whole `claude` folder and refuses scripts, `CLAUDE.md` files and MCP lists with OAuth settings.
- Use YAML frontmatter with a lowercase hyphenated `name` matching the directory and a `description` of at most 400 characters. This is a repository limit. State what the Skill does, `Use when ...`, and `Not for ...; use other-skill`.
- Include purpose, when to use, required inputs, workflow, output format, quality checks, and safety boundaries.
- Map to Athenous MCP tools only after verifying exact live tool names and schemas on https://developers.athenous.io/mcp.
- Do not commit a hosted MCP tool catalogue. Validators read the public MCP reference.
- Never include credentials, customer data, or unsupported product claims.
- Do not mark unexecuted Claude, ChatGPT or MCP runs as passed.
- Keep live smoke-test reports, runtime inventories, raw client transcripts and internal audit or launch documents out of this public repository.
