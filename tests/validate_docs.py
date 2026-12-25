#!/usr/bin/env python3
"""Validate required documentation, internal links and stale capability claims."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "docs/compatibility-matrix.md",
    "docs/mcp-capability-matrix.md",
    "docs/benchmarking.md",
    "docs/claude.md",
    "docs/chatgpt.md",
    "docs/hosted-mcp-capabilities.md",
    "docs/skill-mcp-map.json",
    "docs/troubleshooting.md",
)
INTERNAL_PUBLIC_PATHS = (
    "docs/semantic-audit.md",
    "docs/release-readiness.md",
    "docs/security-review.md",
    "docs/attribution-event-contract.md",
    "docs/activation-launch-playbook.md",
    "docs/connection-and-conversion.md",
    "docs/benchmark-evidence.md",
    "docs/hosted-mcp-smoke-test.md",
    "docs/hosted-mcp-tools.json",
    "docs/release-1.0.md",
    "docs/chatgpt-mcp-smoke-test-2026-12-23.md",
    "docs/chatgpt-skill-execution-social-media-strategy-2026-12-23.md",
    "docs/cursor-hosted-mcp-smoke-test-2026-12-23.md",
    "docs/cursor-hosted-mcp-smoke-test-2026-12-23-quality.md",
    "tests/runtime-inventories",
)
INTERNAL_PUBLIC_GLOBS = (
    "docs/*smoke-test*.md",
    "docs/*skill-execution*.md",
    "tests/*.jsonl",
    "tests/runtime-inventories/*",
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
    for rel in INTERNAL_PUBLIC_PATHS:
        if (ROOT / rel).exists():
            errors.append(f"{rel}: internal evidence must not be published in this public repository")
    for pattern in INTERNAL_PUBLIC_GLOBS:
        for path in ROOT.glob(pattern):
            errors.append(f"{path.relative_to(ROOT)}: internal evidence must not be published in this public repository")

    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for claim in STALE:
            if claim in text:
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
