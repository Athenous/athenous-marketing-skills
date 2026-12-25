#!/usr/bin/env python3
"""Compare a sanitized runtime MCP tool inventory with the public hosted list."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from hosted_mcp_docs import MCP_DOCS, hosted_tool_names  # noqa: E402


def names_from(value, label):
    if isinstance(value, dict):
        value = value.get("tools")
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        raise ValueError(f"{label} must be a JSON array of non-empty tool-name strings")
    if len(value) != len(set(value)):
        raise ValueError(f"{label} contains duplicate tool names")
    return set(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime-inventory", help="Optional sanitized JSON array (or object with a tools array) exported from a live client session")
    args = parser.parse_args()

    try:
        documented = set(hosted_tool_names())
        print(f"Documented hosted tools: {len(documented)}")
        print(f"Source: {MCP_DOCS}")

        if not args.runtime_inventory:
            print("Runtime comparison: not supplied (documentation structure only; no live claim made).")
            return 0

        runtime_data = json.loads(Path(args.runtime_inventory).read_text(encoding="utf-8"))
        runtime = names_from(runtime_data, "runtime inventory")
        missing_from_docs = sorted(runtime - documented)
        missing_from_runtime = sorted(documented - runtime)
        print(f"Runtime tools: {len(runtime)}")
        print(f"Only in runtime: {', '.join(missing_from_docs) if missing_from_docs else 'none'}")
        print(f"Only in docs: {', '.join(missing_from_runtime) if missing_from_runtime else 'none'}")
        if missing_from_docs:
            print("INVENTORY DRIFT: runtime exposed undocumented tools. Reconcile with the MCP/backend owners before changing Skill capability claims.")
            return 1
        if missing_from_runtime:
            print("SESSION SUBSET: documented tools absent from this session. Plan, role, scopes or consent can hide tools. Runtime discovery remains authoritative.")
            return 0
        print("Inventory matches.")
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
