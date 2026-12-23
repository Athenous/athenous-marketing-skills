#!/usr/bin/env python3
"""Validate sanitized live MCP smoke-test ledgers without treating missing runs as passes."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"pass", "fail", "skipped", "not_tested"}
LEDGERS = (
    ROOT / "tests" / "mcp-smoke-results-cursor-2026-12-23.jsonl",
    ROOT / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl",
)
ISO_TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")
READ_ONLY_FORBIDDEN_PASS = {
    "schedule_post",
    "save_brand_voice",
    "update_post_draft",
    "update_inbox_item",
    "save_inbox_note",
    "prepare_social_strategy",
    "sync_post_analytics",
    "sync_campaign_analytics",
    "generate_captions",
    "generate_seo_metadata",
    "generate_content_calendar",
    "generate_marketing_copy",
    "spy_analyze_url",
    "spy_analyze_landing_page",
    "spy_analyze_ad",
    "spy_analyze_creative",
    "spy_analyze_social_post",
    "spy_save_analysis",
    "spy_create_watchlist",
    "spy_create_report",
    "spy_generate_campaign_brief",
}


def require_string(row: dict, key: str) -> str | None:
    value = row.get(key)
    if not isinstance(value, str) or not value.strip():
        return None
    return value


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
            if not isinstance(row, dict):
                errors.append(f"{path.name}:{line_no}: record must be a JSON object")
                continue
            tool = require_string(row, "tool")
            result = row.get("result")
            client = require_string(row, "client")
            tested_at = require_string(row, "tested_at")
            if tool is None:
                errors.append(f"{path.name}:{line_no}: tool must be a non-empty string")
            elif tool not in documented:
                errors.append(f"{path.name}:{line_no}: unexpected tool {tool}")
            if result not in ALLOWED:
                errors.append(f"{path.name}:{line_no}: result must be one of {sorted(ALLOWED)}")
            if client is None:
                errors.append(f"{path.name}:{line_no}: client must be a non-empty string")
            if tested_at is None or not ISO_TIMESTAMP.match(tested_at):
                errors.append(f"{path.name}:{line_no}: tested_at must be an ISO-8601 UTC timestamp")
            if not isinstance(row.get("schema_discovered"), bool):
                errors.append(f"{path.name}:{line_no}: schema_discovered must be a boolean")
            if "writes_attempted" not in row or not isinstance(row.get("writes_attempted"), bool):
                errors.append(f"{path.name}:{line_no}: writes_attempted must be an explicit boolean")
            elif row.get("writes_attempted") is True:
                errors.append(f"{path.name}:{line_no}: smoke ledger must remain read-only")
            if result == "pass" and row.get("writes_attempted") is not False:
                errors.append(f"{path.name}:{line_no}: a pass requires writes_attempted false")
            if result == "pass" and tool in READ_ONLY_FORBIDDEN_PASS:
                errors.append(f"{path.name}:{line_no}: read-only smoke ledger cannot record a pass for {tool}")
            if tool:
                if tool in seen:
                    errors.append(f"{path.name}:{line_no}: duplicate tool {tool}")
                seen.add(tool)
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
