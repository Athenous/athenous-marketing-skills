#!/usr/bin/env python3
"""Validate per-Skill hosted MCP tool maps against Skill files and the public inventory."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from hosted_mcp_docs import hosted_tool_names  # noqa: E402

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
READ_PREFIX = "Read or discovery tools this Skill may use when they are listed:"
SYNC_PREFIX = "Sync tools, only when listed and the session has write grant:"
SUGGESTION_PREFIX = "Suggestion tools, only when listed:"
WRITE_PREFIX = "Writes, only when listed and after explicit approval plus the tool confirmation flow:"
NO_WRITE = "This Skill has no hosted write requirement."


def unique(items):
    seen = []
    for item in items:
        if item not in seen:
            seen.append(item)
    return seen


def named_tools(line: str) -> list[str]:
    return re.findall(r"`([^`]+)`", line)


def tools_section(text: str) -> str | None:
    match = re.search(r"## Athenous tools\n(.*?)(?=\n## |\Z)", text, flags=re.S)
    return match.group(1) if match else None


def section_line(section: str, prefix: str) -> str | None:
    for line in section.splitlines():
        if line.startswith(prefix):
            return line
    return None


def category_list(spec: dict, key: str) -> list[str] | None:
    value = spec.get(key)
    if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
        return None
    return unique(value)


def main() -> int:
    errors = []
    catalogue = json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))["skills"]
    documented = set(hosted_tool_names())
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

        writes = category_list(spec, "writes")
        sync = category_list(spec, "sync")
        suggestions = category_list(spec, "suggestions")
        if writes is None:
            errors.append(f"{name}: map must list writes as tool names")
            writes = []
        if sync is None:
            errors.append(f"{name}: map must list sync as tool names")
            sync = []
        if suggestions is None:
            errors.append(f"{name}: map must list suggestions as tool names")
            suggestions = []

        reserved = writes + sync + suggestions
        missing_from_tools = [tool for tool in reserved if tool not in tools]
        if missing_from_tools:
            errors.append(f"{name}: category tools missing from tools list {missing_from_tools}")
        if len(reserved) != len(set(reserved)):
            errors.append(f"{name}: writes, sync and suggestions must be disjoint")
        reads = [tool for tool in tools if tool not in set(reserved)]

        section = tools_section(text)
        if section is None:
            errors.append(f"{name}: missing ## Athenous tools")
        else:
            read_line = section_line(section, READ_PREFIX)
            if read_line is None:
                errors.append(f"{name}: Skill tool section must declare read or discovery tools")
            elif named_tools(read_line) != reads:
                errors.append(f"{name}: Skill read tools do not match the map")

            sync_line = section_line(section, SYNC_PREFIX)
            if sync:
                if sync_line is None:
                    errors.append(f"{name}: Skill tool section must declare sync tools")
                elif named_tools(sync_line) != sync:
                    errors.append(f"{name}: Skill sync tools do not match the map")
            elif sync_line is not None:
                errors.append(f"{name}: Skill declares sync tools that the map does not list")

            suggestion_line = section_line(section, SUGGESTION_PREFIX)
            if suggestions:
                if suggestion_line is None:
                    errors.append(f"{name}: Skill tool section must declare suggestion tools")
                elif named_tools(suggestion_line) != suggestions:
                    errors.append(f"{name}: Skill suggestion tools do not match the map")
            elif suggestion_line is not None:
                errors.append(f"{name}: Skill declares suggestion tools that the map does not list")

            write_line = section_line(section, WRITE_PREFIX)
            if writes:
                if write_line is None:
                    errors.append(f"{name}: Skill tool section must declare write tools")
                elif named_tools(write_line) != writes:
                    errors.append(f"{name}: Skill write tools do not match the map")
                if NO_WRITE in section:
                    errors.append(f"{name}: Skill claims no hosted writes while the map lists writes")
            else:
                if write_line is not None:
                    errors.append(f"{name}: Skill declares write tools that the map does not list")
                if NO_WRITE not in section:
                    errors.append(f"{name}: Skill must state that it has no hosted write requirement")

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
