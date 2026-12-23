"""Regression tests for smoke-ledger typing and read-only enforcement."""
import contextlib
import importlib.util
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "tests" / "validate_smoke_evidence.py"
SPEC = importlib.util.spec_from_file_location("validate_smoke_evidence", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SmokeEvidenceValidatorTests(unittest.TestCase):
    def copy_fixture(self, directory: str) -> Path:
        fixture = Path(directory)
        (fixture / "docs").mkdir()
        (fixture / "tests").mkdir()
        shutil.copy2(ROOT / "docs" / "hosted-mcp-tools.json", fixture / "docs" / "hosted-mcp-tools.json")
        for name in (
            "mcp-smoke-results-cursor-2026-12-23.jsonl",
            "mcp-smoke-results-cursor-2026-12-23-quality.jsonl",
        ):
            shutil.copy2(ROOT / "tests" / name, fixture / "tests" / name)
        return fixture

    def run_validator(self, fixture: Path):
        ledgers = (
            fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23.jsonl",
            fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl",
        )
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(VALIDATOR, "ROOT", fixture), patch.object(VALIDATOR, "LEDGERS", ledgers), contextlib.redirect_stdout(
            stdout
        ), contextlib.redirect_stderr(stderr):
            code = VALIDATOR.main()
        return code, stdout.getvalue(), stderr.getvalue()

    def rewrite_quality_row(self, fixture: Path, tool: str, **changes):
        path = fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl"
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        for row in rows:
            if row["tool"] == tool:
                row.update(changes)
                break
        else:
            raise AssertionError(f"missing {tool}")
        path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    def test_current_ledgers_validate(self):
        code, stdout, stderr = self.run_validator(ROOT)
        self.assertEqual(code, 0, stdout + stderr)
        self.assertIn("Validated sanitized MCP smoke-test ledgers.", stdout)

    def test_rejects_schedule_post_pass_without_safety_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            path = fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl"
            rows = []
            for line in path.read_text(encoding="utf-8").splitlines():
                row = json.loads(line)
                if row["tool"] == "schedule_post":
                    row = {"tool": "schedule_post", "result": "pass"}
                rows.append(row)
            path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("writes_attempted must be an explicit boolean", stdout)
            self.assertIn("client must be a non-empty string", stdout)
            self.assertIn("read-only smoke ledger cannot record a pass for schedule_post", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_non_object_rows_without_crashing(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            path = fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23-quality.jsonl"
            path.write_text(path.read_text(encoding="utf-8") + '["schedule_post"]\n', encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("record must be a JSON object", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_missing_writes_attempted_on_older_ledger(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            path = fixture / "tests" / "mcp-smoke-results-cursor-2026-12-23.jsonl"
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            rows[0].pop("writes_attempted", None)
            path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("writes_attempted must be an explicit boolean", stdout)
            self.assertNotIn("Traceback", stderr)


if __name__ == "__main__":
    unittest.main()
