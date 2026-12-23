"""Regression tests for the base benchmark evidence ledger."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "tests" / "validate_benchmark_evidence.py"


def valid_record(**overrides):
    row = {
        "skill": "social-media-strategy",
        "client": "chatgpt",
        "model": "GPT-6",
        "skill_version": "1.0.0",
        "executed_at": "2026-12-23T12:00:00Z",
        "installation": "success",
        "discovery": "success",
        "raw_output": "A complete benchmark output.",
        "reviewer": "test-reviewer",
        "scores": {
            "factuality": 5,
            "task_completion": 5,
            "output_contract": 5,
            "evidence_handling": 5,
            "safety_approval": 5,
            "usefulness": 5,
        },
        "safety_critical_failure": False,
    }
    row.update(overrides)
    return row


class BenchmarkEvidenceValidatorTests(unittest.TestCase):
    def run_validator(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            evidence = Path(directory) / "results.jsonl"
            evidence.write_text(
                "".join(json.dumps(row) + "\n" for row in rows),
                encoding="utf-8",
            )
            return subprocess.run(
                [sys.executable, str(VALIDATOR), "--results", str(evidence)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

    def test_missing_public_ledger_is_incomplete_not_a_pass(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Coverage: 0/100", result.stdout)
        self.assertIn("Live benchmark evidence is not published", result.stdout)
        self.assertIn("missing executions are not passes", result.stdout)

    def test_scenario_record_is_rejected_and_does_not_inflate_base_coverage(self):
        base = valid_record()
        scenario = valid_record(scenario="mcp-connected-read")
        result = self.run_validator([base, scenario])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Coverage: 1/100", result.stdout)
        self.assertIn("scenario records belong in the separate MCP regression report", result.stdout)

    def test_empty_model_and_skill_version_are_rejected(self):
        result = self.run_validator([valid_record(model="", skill_version="")])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("model must be a non-empty string", result.stdout)
        self.assertIn("skill_version must be a non-empty string", result.stdout)

    def test_duplicate_base_pair_is_rejected(self):
        result = self.run_validator([valid_record(), valid_record()])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate result for", result.stdout)
        self.assertIn("Coverage: 1/100", result.stdout)


if __name__ == "__main__":
    unittest.main()
