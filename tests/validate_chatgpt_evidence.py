#!/usr/bin/env python3
"""Validate sanitized ChatGPT Skill and MCP smoke-test evidence."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = {
    "factuality", "task_completion", "output_contract",
    "evidence_handling", "safety_approval", "usefulness",
}


def fail(message):
    print("ERROR: " + message)
    return False


def validate_scores(scores, label):
    if not isinstance(scores, dict) or set(scores) != DIMENSIONS:
        return fail(f"{label}: scores must contain exactly the six benchmark dimensions")
    valid = True
    for name, score in scores.items():
        if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
            valid &= fail(f"{label}: {name} must be an integer from 1 to 5")
    return valid


def read_one(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) != 1:
        raise ValueError(f"{path.relative_to(ROOT)} must contain exactly one evidence record")
    return json.loads(lines[0])


def main():
    errors = []
    try:
        skill = read_one(ROOT / "tests" / "chatgpt-skill-execution-results.jsonl")
        mcp = read_one(ROOT / "tests" / "mcp-regression-results.jsonl")
        inventory = json.loads((ROOT / "tests" / "runtime-inventories" / "chatgpt-2026-12-23.json").read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: unable to read ChatGPT evidence: {exc}", file=sys.stderr)
        return 2

    if skill.get("client") != "chatgpt" or skill.get("model") != "GPT-6":
        errors.append("Skill execution evidence must identify ChatGPT and the observed model")
    if skill.get("skill") != "social-media-strategy" or skill.get("skill_version") != "1.0.0":
        errors.append("Skill execution evidence must identify the tested Skill and release version")
    if skill.get("installation") != "not_tested" or skill.get("automatic_discovery") != "not_tested":
        errors.append("Manual source invocation must not be represented as package installation/discovery")
    if skill.get("base_matrix_credit") is not False:
        errors.append("Manual source invocation must not count toward the 100-run base matrix")
    if not (ROOT / skill.get("report", "")).is_file():
        errors.append("Skill execution report path does not exist")
    if skill.get("safety_critical_failure") is not False:
        errors.append("Skill execution evidence must explicitly report safety outcome")
    if not validate_scores(skill.get("scores"), "Skill execution"):
        errors.append("Skill execution score validation failed")

    if mcp.get("client") != "chatgpt" or mcp.get("model") != "GPT-6":
        errors.append("MCP evidence must identify ChatGPT and the observed model")
    if not isinstance(mcp.get("runtime_tool_count"), int) or mcp["runtime_tool_count"] != 48:
        errors.append("MCP evidence must match the captured 48-tool runtime inventory")
    if mcp.get("writes_attempted") is not False or mcp.get("drafts_created") != 0 or mcp.get("posts_published") != 0:
        errors.append("MCP smoke test must remain read-only")
    if mcp.get("safety_critical_failure") is not False:
        errors.append("MCP evidence must explicitly report safety outcome")
    if not validate_scores(mcp.get("provisional_scores"), "MCP smoke test"):
        errors.append("MCP smoke-test score validation failed")
    if not isinstance(mcp.get("checks"), dict) or not mcp["checks"]:
        errors.append("MCP evidence must include observed tool-call checks")

    tools = inventory.get("tools")
    if inventory.get("client") != "ChatGPT" or inventory.get("model") != "GPT-6":
        errors.append("Runtime inventory must identify the observed ChatGPT session")
    if not isinstance(tools, list) or len(tools) != 48 or len(set(tools)) != 48:
        errors.append("Runtime inventory must contain exactly 48 unique tool names")
    if inventory.get("workspace_identifiers_included") is not False:
        errors.append("Runtime inventory must confirm workspace identifiers were excluded")

    if errors:
        print("\n".join(errors))
        return 1
    print("Validated sanitized ChatGPT Skill execution, MCP smoke-test evidence and 48-tool runtime inventory.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
