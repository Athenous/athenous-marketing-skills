#!/usr/bin/env python3
"""Validate required documentation, internal links and stale capability claims."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "docs/semantic-audit.md",
    "docs/compatibility-matrix.md",
    "docs/mcp-capability-matrix.md",
    "docs/benchmarking.md",
    "docs/benchmark-evidence.md",
    "docs/security-review.md",
    "docs/release-readiness.md",
    "docs/claude.md",
    "docs/chatgpt.md",
    "docs/hosted-mcp-capabilities.md",
    "docs/skill-mcp-map.json",
    "docs/attribution-event-contract.md",
    "docs/troubleshooting.md",
)
STALE = (
    "the current skills do not name them",
    "Skills do not name Spy",
    "36-tool",
    "currently listed in the public MCP reference, and capture real per-tool",
)


def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing {rel}")

    attribution = (ROOT / "docs" / "attribution-event-contract.md").read_text(encoding="utf-8")
    if "the current skills do not name them" in attribution:
        errors.append("attribution contract still claims Skills do not name Spy tools")
    if "competitor-analysis" not in attribution or "spy_" not in attribution:
        errors.append("attribution contract must acknowledge named Spy tools and provenance limits")

    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for claim in STALE:
            if claim in text and path.name not in {"semantic-audit.md", "release-readiness.md"}:
                # Historical issue quotes may appear in audit/readiness docs.
                if "docs/" in str(rel) or path.name == "README.md":
                    errors.append(f"{rel}: stale claim {claim!r}")
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            href = match.group(1)
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (path.parent / href.split("#", 1)[0]).resolve()
            if not target.exists():
                errors.append(f"{rel}: missing link {href}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for required in (
        "docs/claude.md",
        "docs/chatgpt.md",
        "docs/compatibility-matrix.md",
        "without a connection",
    ):
        if required not in readme and required.replace("docs/", "") not in readme:
            if required not in readme:
                errors.append(f"README.md: missing {required}")

    compatibility = (ROOT / "docs" / "compatibility-matrix.md").read_text(encoding="utf-8")
    for phrase in (
        "Manual Skill installation",
        "Automatic Skill discovery",
        "Skill execution",
        "MCP connection",
        "MCP tool discovery",
        "NOT VERIFIED",
    ):
        if phrase not in compatibility:
            errors.append(f"compatibility matrix missing {phrase}")

    if errors:
        print("\n".join(errors))
        return 1
    print("Validated required documentation, links and stale-claim checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
