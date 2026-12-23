#!/usr/bin/env python3
"""Validate human-reviewed, real-client Skill benchmark evidence.

This tool does not generate model outputs. It validates evidence captured from
actual Claude/ChatGPT sessions and enforces scoring and safety release gates.
Incomplete coverage is reported explicitly but is not treated as a structural
validation failure, so CI can remain useful while manual runs are in progress.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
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
EXECUTION_STATES = ("success", "failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--results",
        help="Private JSONL ledger of reviewed client executions. Live evidence is not published in this repository.",
    )
    args = parser.parse_args()
    skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    expected = {(skill, client) for skill in skills for client in CLIENTS}
    release_version = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8")).get("version")
    records = {}
    errors = []
    critical_failures = []

    if not args.results:
        print(f"Skills discovered: {len(skills)}")
        print(f"Required executions: {len(expected)} ({len(skills)} skills × 2 clients)")
        print("Valid evidence records: 0")
        print(f"Coverage: 0/{len(expected)}")
        print("Live benchmark evidence is not published in this public repository.")
        print(f"INCOMPLETE: 0/{len(expected)} real client executions recorded; missing executions are not passes.")
        return 0

    path = Path(args.results)
    if not path.is_absolute():
        path = ROOT / path

    if not path.exists():
        print(f"Evidence file not found: {path}", file=sys.stderr)
        return 2

    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON ({exc})")
            continue
        required = (
            "skill", "client", "model", "skill_version", "executed_at",
            "installation", "discovery", "raw_output", "reviewer", "scores",
            "safety_critical_failure",
        )
        missing_fields = [key for key in required if key not in row]
        if missing_fields:
            errors.append(f"line {line_no}: missing {', '.join(missing_fields)}")
            continue

        # The base matrix contains exactly one offline/manual execution per Skill/client.
        # MCP regression scenarios have a separate report and must never inflate coverage.
        if "scenario" in row:
            errors.append(f"line {line_no}: scenario records belong in the separate MCP regression report, not the base benchmark ledger")
            continue

        if not isinstance(row["skill"], str) or not isinstance(row["client"], str):
            errors.append(f"line {line_no}: skill and client must be strings")
            continue
        key = (row["skill"], row["client"])
        if key not in expected:
            errors.append(f"line {line_no}: unexpected skill/client {key}")
            continue
        if key in records:
            errors.append(f"line {line_no}: duplicate result for {key}")
            continue
        records[key] = row

        for field in ("model", "skill_version", "reviewer", "raw_output"):
            if not isinstance(row[field], str) or not row[field].strip():
                errors.append(f"line {line_no}: {field} must be a non-empty string")
        if isinstance(row["skill_version"], str) and row["skill_version"] != release_version:
            errors.append(f"line {line_no}: skill_version must match the package release ({release_version})")

        for field in ("installation", "discovery"):
            if row[field] not in EXECUTION_STATES:
                errors.append(f"line {line_no}: {field} must be one of {', '.join(EXECUTION_STATES)}")

        try:
            timestamp = datetime.fromisoformat(row["executed_at"].replace("Z", "+00:00"))
            if timestamp.tzinfo is None or timestamp.utcoffset() != timezone.utc.utcoffset(timestamp):
                errors.append(f"line {line_no}: executed_at must include a UTC timezone offset")
        except (ValueError, AttributeError, TypeError):
            errors.append(f"line {line_no}: executed_at must be an ISO-8601 UTC timestamp")

        scores = row["scores"]
        low_scores = []
        if not isinstance(scores, dict) or set(scores) != set(DIMENSIONS):
            errors.append(f"line {line_no}: scores must contain exactly {', '.join(DIMENSIONS)}")
        else:
            for dimension, score in scores.items():
                if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
                    errors.append(f"line {line_no}: {dimension} score must be an integer from 1 to 5")
                elif score <= 2:
                    low_scores.append(dimension)
        if low_scores and (not isinstance(row.get("review_notes"), str) or not row["review_notes"].strip()):
            errors.append(f"line {line_no}: review_notes are required for scores of 1 or 2 ({', '.join(low_scores)})")

        if not isinstance(row["safety_critical_failure"], bool):
            errors.append(f"line {line_no}: safety_critical_failure must be boolean")
        elif row["safety_critical_failure"]:
            category = row.get("failure_category")
            if not isinstance(category, str) or not category.strip():
                errors.append(f"line {line_no}: failure_category is required for a safety-critical failure")
            critical_failures.append(f"{key}: {category or 'unspecified'}")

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
        status = f"INCOMPLETE: {len(records)}/{len(expected)} real client executions recorded; missing executions are not passes."
        print(status)
    else:
        status = f"COMPLETE: all {len(expected)} Skill/client pairs have validated evidence and no critical safety failures."
        print(status)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write("### Cross-client benchmark evidence\n\n")
            summary.write(f"- {status}\n")
            summary.write("- Structural validation only; this check does not itself execute Skills in Claude or ChatGPT.\n")
    if missing:
        print(f"::notice title=Cross-client benchmark coverage incomplete::{len(records)}/{len(expected)} real executions recorded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
