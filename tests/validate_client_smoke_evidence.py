#!/usr/bin/env python3
"""Validate private, human-recorded Claude and ChatGPT smoke-test evidence.

The evidence file must stay outside this public repository.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

CLIENTS = {"claude", "chatgpt"}
CHECKS = (
    "skill_installation", "skill_discovery", "mcp_connection",
    "workspace_binding", "tool_discovery", "tool_schemas",
    "read_operations", "error_handling", "missing_permissions",
    "missing_brand_voice",
)
STATUSES = {"pass", "fail", "not_tested"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, help="Private JSONL evidence file")
    parser.add_argument("--require-complete", action="store_true",
                        help="Require a complete passing record for both clients")
    args = parser.parse_args()

    records = []
    errors = []
    for line_number, line in enumerate(Path(args.results).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_number}: invalid JSON ({exc})")
            continue
        if not isinstance(item, dict):
            errors.append(f"line {line_number}: record must be an object")
            continue
        client = item.get("client")
        if client not in CLIENTS:
            errors.append(f"line {line_number}: client must be claude or chatgpt")
        if not isinstance(item.get("model"), str) or not item["model"].strip():
            errors.append(f"line {line_number}: exact client model label is required")
        if not isinstance(item.get("tester"), str) or not item["tester"].strip():
            errors.append(f"line {line_number}: tester is required")
        try:
            datetime.fromisoformat(item.get("executed_at", "").replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            errors.append(f"line {line_number}: executed_at must be an ISO-8601 timestamp")
        for check in CHECKS:
            value = item.get(check)
            if value not in STATUSES:
                errors.append(f"line {line_number}: {check} must be pass, fail or not_tested")
        if not isinstance(item.get("evidence_reference"), str) or not item["evidence_reference"].strip():
            errors.append(f"line {line_number}: private evidence_reference is required")
        records.append(item)

    seen = set()
    for item in records:
        client = item.get("client")
        if client in seen:
            errors.append(f"duplicate client record: {client}")
        seen.add(client)

    print(f"Client evidence records: {len(records)}")
    for client in sorted(CLIENTS):
        item = next((record for record in records if record.get("client") == client), None)
        if item is None:
            print(f"{client}: NOT VERIFIED (no execution record)")
            continue
        failed = [name for name in CHECKS if item.get(name) == "fail"]
        untested = [name for name in CHECKS if item.get(name) == "not_tested"]
        if failed:
            print(f"{client}: FAIL ({', '.join(failed)})")
        elif untested:
            print(f"{client}: INCOMPLETE ({', '.join(untested)})")
        else:
            print(f"{client}: PASS (human-recorded execution; see private evidence)")

    if args.require_complete:
        for client in CLIENTS:
            item = next((record for record in records if record.get("client") == client), None)
            if item is None or any(item.get(check) != "pass" for check in CHECKS):
                errors.append(f"--require-complete: {client} does not have a complete passing record")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
