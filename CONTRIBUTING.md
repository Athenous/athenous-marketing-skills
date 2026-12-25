# Contributing

- Add one directory per Skill under `skills/`, containing `SKILL.md`.
- Use YAML frontmatter with a lowercase hyphenated `name` matching the directory and a `description` of at most 400 characters. This is a repository limit. State what the Skill does, `Use when ...`, and `Not for ...; use other-skill`.
- Add a request to `tests/skill-routing-cases.json` when a new or changed Skill overlaps another. See [routing tests](docs/routing-tests.md).
- Include purpose, when to use, required inputs, workflow, output format, quality checks, and safety boundaries.
- Map to Athenous MCP tools only after verifying exact live tool names and schemas on https://developers.athenous.io/mcp.
- Do not commit a hosted MCP tool catalogue. Validators read the public MCP reference.
- Keep `docs/skill-mcp-map.json` aligned with each Skill's `## Athenous tools` section, including `writes`, `sync` and `suggestions`.
- If you regenerate Skill tool sections, run `python3 scripts/apply_quality_skill_fixes.py`. That script reads the audited map and must not move writes or suggestions into the read list.
- Never include credentials, customer data, or unsupported product claims.
- Test normal, incomplete-input, and unsupported-capability cases.
- Do not mark unexecuted Claude, ChatGPT or MCP runs as passed.
- Keep live smoke-test reports, runtime inventories, raw client transcripts and internal audit or launch documents out of this public repository.
