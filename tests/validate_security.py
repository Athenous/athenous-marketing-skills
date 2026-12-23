#!/usr/bin/env python3
"""Scan the public Skills repository for secrets, private identifiers and license drift."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIR_NAMES = {".git"}
SECRET_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"sk_live_[A-Za-z0-9]+"),
    re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(r"ATHENOUS_API_KEY\s*=\s*\S+"),
)
EMAIL = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
UUID = re.compile(
    r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}\b"
)
ALLOWED_EMAILS = {"contact@athenous.io"}
SCAN_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".yml", ".yaml", ".txt"}
SCAN_NAMES = {"LICENSE", "plugin.json", "mcp.json", ".mcp.json"}
EVIDENCE_GLOBS = (
    "tests/*.jsonl",
    "tests/runtime-inventories/*.json",
    "docs/*smoke-test*.md",
    "docs/cursor-hosted-mcp-smoke-test-*.md",
    "docs/*skill-execution*.md",
)


def is_env_file(path: Path) -> bool:
    return path.name == ".env" or path.name.startswith(".env.")


def should_scan(path: Path) -> bool:
    return path.suffix.lower() in SCAN_SUFFIXES or path.name in SCAN_NAMES or is_env_file(path)


def iter_files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        if path.name == ".DS_Store":
            continue
        yield path


def main() -> int:
    errors = []
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if "CC BY 4.0" not in license_text or "skills/*/SKILL.md" not in license_text:
        errors.append("LICENSE: expected CC BY 4.0 scope for Skill files")

    for path in iter_files():
        rel = path.relative_to(ROOT)
        if is_env_file(path):
            errors.append(f"{rel}: committed environment files are not allowed")
        if not should_scan(path):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"{rel}: possible secret material")
        if path.suffix == ".md" and path.parent.name in {"skills"} or path.match("skills/*/SKILL.md"):
            if "CC BY 4.0" in text and "LICENSE" not in text:
                pass

    for pattern in EVIDENCE_GLOBS:
        for path in ROOT.glob(pattern):
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(ROOT)
            for email in EMAIL.findall(text):
                if email.lower() not in ALLOWED_EMAILS:
                    errors.append(f"{rel}: evidence contains an email address")
            if UUID.search(text):
                errors.append(f"{rel}: evidence contains a UUID")

    skill_files = list((ROOT / "skills").glob("*/SKILL.md"))
    if len(skill_files) != 50:
        errors.append("expected 50 Skill files for license coverage")

    if errors:
        print("\n".join(errors))
        return 1
    print("Validated security, privacy and license checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
