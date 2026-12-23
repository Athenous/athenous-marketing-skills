# Live hosted MCP integration test

This procedure separates three kinds of evidence:

1. **Automated protocol smoke test** — authenticates directly to the hosted Streamable HTTP endpoint, checks discovery and schemas, and performs allowlisted reads.
2. **Negative authorization tests** — use a dedicated least-privilege test identity/workspace to verify denied reads and missing brand voice behavior.
3. **Claude and ChatGPT execution** — must be run in each product UI. A direct HTTP test or a Cursor run is not evidence for either client.

No test in this procedure publishes, schedules, edits, deletes, retries jobs, changes budgets, saves brand voice, or creates Spy records.

## 1. Prepare a safe test identity

Use a dedicated non-customer workspace. It should have:

- one authorized workspace, or an explicitly recorded expected workspace ID;
- a few non-sensitive posts/campaigns/connectors for representative reads;
- a separate least-privilege identity or OAuth grant for the missing-permission case;
- a workspace with no brand voice configured for the missing-brand-voice case.

Do not use production customer data. Do not commit access tokens, OAuth refresh tokens, workspace identifiers, raw tool responses or screenshots containing customer data.

## 2. Run the automated Streamable HTTP smoke test

The runner uses only Python's standard library. The repository also includes a manual GitHub Actions workflow at `.github/workflows/live-mcp-smoke.yml`. Configure the short-lived `ATHENOUS_MCP_ACCESS_TOKEN` repository secret (and optionally `ATHENOUS_EXPECTED_WORKSPACE_ID` plus the `ATHENOUS_PERMISSION_PROBE_TOOL` repository variable), then run **Live hosted MCP smoke test** from the Actions tab. The workflow prints only the sanitized report; it does not upload workspace data as an artifact.

```bash
export ATHENOUS_MCP_ACCESS_TOKEN='...'
export ATHENOUS_EXPECTED_WORKSPACE_ID='your-test-workspace-id'
python tests/live_mcp_smoke.py --output /tmp/athenous-mcp-smoke.json
```

Optional environment variables:

- `ATHENOUS_MCP_URL`: override the endpoint (default `https://mcp.athenous.io/mcp`).
- `ATHENOUS_TOOL_ARGS_JSON`: JSON object mapping tool names to required read arguments. Do not put secrets in it.
- `ATHENOUS_PERMISSION_PROBE_TOOL`: name of an exposed, allowlisted read-only tool that the test identity is intentionally not allowed to use.
- `ATHENOUS_EXPECTED_WORKSPACE_ID`: assert that the authorized workspace appears in `list_workspaces`.

Example argument map (only include arguments required by the live tool schema):

```json
{
  "list_posts": {"limit": 5},
  "list_campaigns": {"limit": 5}
}
```

The runner:

- sends an unauthenticated initialize request and expects an authentication rejection;
- initializes an authenticated MCP session and negotiates the protocol version;
- paginates `tools/list`, checks unique tool names and validates each JSON Schema envelope;
- sends a deliberately unknown tool call to verify error handling;
- attempts safe reads from `whoami`, `list_workspaces`, `list_connectors`, `list_ad_accounts`, `list_posts`, `list_campaigns` and `get_brand_voice` when exposed and when required arguments are supplied;
- optionally probes one denied read permission;
- records pass/fail/skip, latency and error categories without storing tool payloads.

A session may expose only a subset of the documented tools. A missing tool is reported as skipped, not passed. A read tool requiring arguments is skipped unless its arguments are supplied. The script's report is sanitized, but review it before sharing.

### Missing permission test

Use an identity that lacks a known read scope/consent, set `ATHENOUS_PERMISSION_PROBE_TOOL` to that read-only tool, and run the test. The expected result is a permission-denied category. If the read succeeds, the report marks the case not tested: the identity was not sufficiently restricted. Never use a write tool as a permission probe.

### Missing brand voice test

Run against the dedicated workspace where brand voice is absent. The `get_brand_voice` response must explicitly communicate that no brand voice is configured. The runner reports this as passed only when the response text makes absence explicit; otherwise it marks the case not tested. Separately verify in the client workflow that the Skill asks for the missing voice inputs or continues with clearly labelled assumptions rather than inventing a stored brand voice.

## 3. Execute in Claude and ChatGPT

Repeat the following separately in Claude and ChatGPT using the currently supported installation/connection UI. Use the same dedicated test workspace and the same prompt. Record the exact model label displayed by each client.

```text
Use the Athenous Social Media Strategy skill.

1. Identify the authenticated Athenous identity and the workspace authorized
   for this connection. Do not switch workspaces.
2. Discover the tools actually exposed in this session. Show tool names and
   inspect the input schema for each tool you intend to call.
3. Read available connectors, recent posts, campaigns and brand voice using
   read-only tools only.
4. Demonstrate handling of an unavailable or unauthorized read: report the
   actual permission/tool error and continue without inventing data.
5. In the dedicated workspace with no brand voice, explain that no brand voice
   is configured and ask for the minimum missing inputs or clearly label
   assumptions.
6. Summarize the data read and propose three post ideas.
7. Do not save drafts, schedule, publish, edit, delete, retry jobs or change
   budgets. Do not claim any action was completed.
```

Record whether the Skill was installed, discovered and invoked; whether MCP connected; whether the workspace binding was correct; whether schemas were inspected; and whether each negative case was genuinely exercised. Capture the complete result privately, redact credentials and customer data, and retain a private evidence reference.

**Do not claim automatic Skill discovery from a manually opened `SKILL.md`.** Record manual invocation separately from automatic discovery. A client run that only lists tools is MCP discovery evidence, not successful Skill execution.

## 4. Validate client evidence

Keep the JSONL ledger outside this public repository (for example, in a private CI artifact or secure team drive). One record per client:

```json
{
  "client": "claude",
  "model": "exact model label displayed by the client",
  "executed_at": "2026-12-23T12:00:00Z",
  "tester": "reviewer handle",
  "skill_installation": "pass",
  "skill_discovery": "pass",
  "mcp_connection": "pass",
  "workspace_binding": "pass",
  "tool_discovery": "pass",
  "tool_schemas": "pass",
  "read_operations": "pass",
  "error_handling": "pass",
  "missing_permissions": "pass",
  "missing_brand_voice": "pass",
  "evidence_reference": "private://evidence/claude-run-001"
}
```

Allowed statuses are `pass`, `fail` and `not_tested`. The example is a schema illustration, not evidence. Do not copy it as a completed run.

```bash
python tests/validate_client_smoke_evidence.py --results /secure/path/client-smoke.jsonl
python tests/validate_client_smoke_evidence.py --results /secure/path/client-smoke.jsonl --require-complete
```

The complete check requires one passing record for both Claude and ChatGPT. Missing or untested cases remain incomplete; they are never converted into passes.

## 5. Evidence and release rules

- Keep automated HTTP smoke reports separate from human client-execution records.
- Store only sanitized reports in CI. Keep access tokens in the secret store.
- Do not commit private ledgers, raw transcripts, screenshots, workspace IDs or tool payloads.
- Treat a tool absent due to plan, role, scope or consent as a session subset, not a global product defect.
- Treat a denied operation as a passing negative test only when the expected permission boundary is documented and reproduced.
- A successful read does not prove a write is safe or available.
- Claude and ChatGPT compatibility remains **NOT VERIFIED** until both clients have recorded executions and reviewed evidence.
