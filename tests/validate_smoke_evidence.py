#!/usr/bin/env python3
"""Validate sanitized live MCP smoke-test ledgers without treating missing runs as passes."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"pass", "fail", "skipped", "not_tested"}
LEDGERS = (
    ROOT / "tests" / "mcp-smoke-results-cursor-2026-12-23.jsonl",
    ROOT / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl",
)


def main() -> int:
    errors = []
    documented = set(json.loads((ROOT / "docs" / "hosted-mcp-tools.json").read_text(encoding="utf-8"))["tools"])
    for path in LEDGERS:
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
            continue
        seen = set()
        for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not raw.strip():
                continue
            try:
                row = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{line_no}: invalid JSON ({exc})")
                continue
            tool = row.get("tool")
            result = row.get("result")
            if tool not in documented:
                errors.append(f"{path.name}:{line_no}: unexpected tool {tool}")
            if result not in ALLOWED:
                errors.append(f"{path.name}:{line_no}: result must be one of {sorted(ALLOWED)}")
            if tool in seen:
                errors.append(f"{path.name}:{line_no}: duplicate tool {tool}")
            seen.add(tool)
            if row.get("writes_attempted") is True:
                errors.append(f"{path.name}:{line_no}: smoke ledger must remain read-only")
        missing = sorted(documented - seen)
        extra = sorted(seen - documented)
        if missing:
            errors.append(f"{path.name}: missing tools {', '.join(missing)}")
        if extra:
            errors.append(f"{path.name}: extra tools {', '.join(extra)}")
        print(f"{path.name}: {len(seen)} tool records")

    if errors:
        print("\n".join(errors))
        return 1
    print("Validated sanitized MCP smoke-test ledgers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
