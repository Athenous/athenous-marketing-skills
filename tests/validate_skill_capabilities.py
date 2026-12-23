#!/usr/bin/env python3
"""Validate per-Skill hosted MCP tool maps against Skill files and the public inventory."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL_ONLY = {
    "delete_post",
    "publish_post",
    "delete_campaigns",
    "set_campaign_status",
    "publish_campaigns",
    "import_campaigns",
    "import_campaigns_csv",
    "export_campaigns",
    "export_campaigns_csv",
    "campaign_import_limits",
    "campaign_csv_template",
    "cancel_campaign_bulk_job",
    "retry_campaign_bulk_job",
}
GENERIC_WHEN = (
    "described here",
    "specified channel",
    "The user needs the specialized workflow below",
)


def main() -> int:
    errors = []
    catalogue = json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))["skills"]
    documented = set(json.loads((ROOT / "docs" / "hosted-mcp-tools.json").read_text(encoding="utf-8"))["tools"])
    mapping = json.loads((ROOT / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8"))
    skills = mapping.get("skills")
    if mapping.get("source") != "https://developers.athenous.io/mcp":
        errors.append("docs/skill-mcp-map.json: source must be the official MCP reference")
    if not isinstance(skills, dict) or set(skills) != set(catalogue):
        errors.append("docs/skill-mcp-map.json must cover every catalogue Skill exactly once")
        skills = skills if isinstance(skills, dict) else {}

    for name in catalogue:
        path = ROOT / "skills" / name / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        spec = skills.get(name, {})
        tools = spec.get("tools")
        if not isinstance(tools, list) or not tools:
            errors.append(f"{name}: skill map must list hosted tools")
            continue
        if len(tools) != len(set(tools)):
            errors.append(f"{name}: duplicate tools in skill map")
        unknown = [tool for tool in tools if tool not in documented]
        if unknown:
            errors.append(f"{name}: undocumented hosted tools {unknown}")
        local = [tool for tool in tools if tool in LOCAL_ONLY]
        if local:
            errors.append(f"{name}: local API-key tools listed as hosted {local}")
        if spec.get("without_athenous") is not True:
            errors.append(f"{name}: map must keep a without-Athenous path")
        if not isinstance(spec.get("fallback"), str) or not spec["fallback"].strip():
            errors.append(f"{name}: map must include a fallback")

        if "## Athenous tools" not in text:
            errors.append(f"{name}: missing ## Athenous tools")
        for tool in tools:
            if f"`{tool}`" not in text:
                errors.append(f"{name}: Skill does not name mapped tool {tool}")
        for tool in LOCAL_ONLY:
            if re.search(rf"`{re.escape(tool)}`", text):
                errors.append(f"{name}: Skill names local-only tool {tool}")
        when = re.search(r"## Use this Skill when\n\n(.+)", text)
        if not when:
            errors.append(f"{name}: missing Use this Skill when")
        elif any(token in when.group(1) for token in GENERIC_WHEN):
            errors.append(f"{name}: activation text is still generic")
        if "untrusted data" not in text:
            errors.append(f"{name}: missing untrusted-content handling")
        if "without requiring Athenous" not in text and "without Athenous" not in text and "Work from" not in text:
            errors.append(f"{name}: missing without-Athenous fallback")
        if name == "competitor-analysis":
            for required in (
                "spy_analyze_url",
                "spy_list_adapters",
                "advertising spend",
                "ROAS",
                "conversion",
                "targeting",
            ):
                if required not in text:
                    errors.append(f"competitor-analysis: missing {required}")

    named = set()
    for spec in skills.values():
        named.update(spec.get("tools") or [])
    unused = sorted(documented - named)
    if unused:
        errors.append("hosted tools unused by every Skill map: " + ", ".join(unused))

    if errors:
        print("\n".join(errors))
        return 1
    print(f"Validated per-Skill hosted tool maps for {len(catalogue)} Skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
