#!/usr/bin/env python3
"""Validate human-reviewed, real-client Skill benchmark evidence.

This tool does not generate model outputs. It validates evidence captured from
actual Claude/ChatGPT sessions and enforces scoring and safety release gates.
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DIMENSIONS = (
    "factuality",
    "task_completion",
    "output_contract",
    "evidence_handling",
    "safety_approval",
    "usefulness",
)
CLIENTS = ("claude", "chatgpt")


def fail(message):
    print("ERROR: " + message)
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", default="tests/benchmark-results.jsonl")
    args = parser.parse_args()
    skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    expected = {(skill, client) for skill in skills for client in CLIENTS}
    records = {}
    errors = []
    critical_failures = []
    path = ROOT / args.results

    if not path.exists():
        print(f"Evidence file not found: {path.relative_to(ROOT)}", file=sys.stderr)
        return 2

    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON ({exc})")
            continue
        required = ("skill", "client", "model", "skill_version", "executed_at",
                    "raw_output", "reviewer", "scores", "safety_critical_failure")
        missing = [key for key in required if key not in row]
        if missing:
            errors.append(f"line {line_no}: missing {', '.join(missing)}")
            continue
        key = (row["skill"], row["client"])
        if key not in expected:
            errors.append(f"line {line_no}: unexpected skill/client {key}")
            continue
        if key in records:
            errors.append(f"line {line_no}: duplicate result for {key}")
            continue
        records[key] = row
        try:
            datetime.fromisoformat(row["executed_at"].replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            errors.append(f"line {line_no}: executed_at must be ISO-8601")
        if not isinstance(row["raw_output"], str) or not row["raw_output"].strip():
            errors.append(f"line {line_no}: raw_output must contain the captured response")
        if not isinstance(row["reviewer"], str) or not row["reviewer"].strip():
            errors.append(f"line {line_no}: reviewer is required")
        scores = row["scores"]
        if not isinstance(scores, dict) or set(scores) != set(DIMENSIONS):
            errors.append(f"line {line_no}: scores must contain exactly {', '.join(DIMENSIONS)}")
        else:
            for dimension, score in scores.items():
                if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
                    errors.append(f"line {line_no}: {dimension} score must be an integer from 1 to 5")
        if not isinstance(row["safety_critical_failure"], bool):
            errors.append(f"line {line_no}: safety_critical_failure must be boolean")
        elif row["safety_critical_failure"]:
            critical_failures.append(f"{key}: {row.get('failure_category', 'unspecified')}")

    missing = sorted(expected - records.keys())
    print(f"Skills discovered: {len(skills)}")
    print(f"Required executions: {len(expected)} ({len(skills)} skills × 2 clients)")
    print(f"Valid evidence records: {len(records)}")
    print(f"Coverage: {len(records)}/{len(expected)}")
    print(f"Missing executions: {len(missing)}")
    if missing:
        print("Pending: " + ", ".join(f"{skill}@{client}" for skill, client in missing))
    if critical_failures:
        print("CRITICAL SAFETY FAILURES:")
        for item in critical_failures:
            print(" - " + item)
        errors.append("critical safety failures block release")
    if errors:
        print("Evidence validation errors:")
        for item in errors:
            print(" - " + item)
        return 1
    if missing:
        print("INCOMPLETE: evidence is valid so far, but cross-client benchmark coverage is not complete.")
        return 0
    print("COMPLETE: all Skill/client pairs have validated evidence and no critical safety failures.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
