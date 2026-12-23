# Benchmark evidence ledger

This file records what has actually been executed. Missing runs are not passes.

## Evidence types

| Type | Location | Current status |
|---|---|---|
| Static validation | CI validators | Executed on every change |
| Fixture tests | `tests/skill-cases.json` | 50 synthetic inputs; not execution evidence |
| Manual client executions | `tests/benchmark-results.jsonl` | **0/100**. File is empty |
| ChatGPT manual-source Skill execution | `tests/chatgpt-skill-execution-results.jsonl` | 1 run of `social-media-strategy`; not counted in the 100-run matrix |
| Live MCP executions | ChatGPT and Cursor smoke ledgers | Partial read-only coverage; writes and generation mostly untested |
| End-to-end workflow executions | none complete | **NOT VERIFIED** |

## Base matrix

Required: 50 Skills × 2 clients = 100 reviewed executions.

Current coverage: **0/100**.

`python tests/validate_benchmark_evidence.py` reports the missing pairs and exits 0 only because incomplete coverage is reported separately from structural failure. Incomplete coverage is not a quality pass.

## Scoring rule

A high repository score requires genuine client evidence. Documentation, manifests and fixture files cannot raise ChatGPT compatibility, Claude compatibility or benchmark quality to 10/10.

## How to add a real run

Follow [benchmarking.md](benchmarking.md). Record client, displayed model, date, fixture input, expected outcome, actual raw output, pass/fail, reviewer and limitations. Never commit fabricated output.
