# Contributing

- Add one directory per Skill under `skills/`, containing `SKILL.md`.
- Use YAML frontmatter with a lowercase hyphenated `name` matching the directory and a concise `description`.
- Include purpose, when to use, required inputs, workflow, output format, quality checks, and safety boundaries.
- Map to Athenous MCP tools only after verifying exact live tool names and schemas.
- Keep `docs/skill-mcp-map.json` aligned with each Skill's `## Athenous tools` section, including `writes`, `sync` and `suggestions`.
- If you regenerate Skill tool sections, run `python3 scripts/apply_quality_skill_fixes.py`. That script reads the audited map and must not move writes or suggestions into the read list.
- Never include credentials, customer data, or unsupported product claims.
- Test normal, incomplete-input, and unsupported-capability cases.
- Do not mark unexecuted Claude, ChatGPT or MCP runs as passed.
- Keep live smoke-test reports, runtime inventories, raw client transcripts and internal audit or launch documents out of this public repository.
