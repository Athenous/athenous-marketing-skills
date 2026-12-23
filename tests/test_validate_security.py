"""Regression tests for secret and privacy scanning gaps."""
import contextlib
import importlib.util
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "tests" / "validate_security.py"
SPEC = importlib.util.spec_from_file_location("validate_security", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SecurityValidatorTests(unittest.TestCase):
    def copy_fixture(self, directory: str) -> Path:
        fixture = Path(directory) / "repo"
        shutil.copytree(ROOT, fixture, ignore=shutil.ignore_patterns(".git", ".DS_Store"))
        return fixture

    def run_validator(self, fixture: Path):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(VALIDATOR, "ROOT", fixture), contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(
            stderr
        ):
            code = VALIDATOR.main()
        return code, stdout.getvalue(), stderr.getvalue()

    def test_current_repository_passes(self):
        code, stdout, stderr = self.run_validator(ROOT)
        self.assertEqual(code, 0, stdout + stderr)
        self.assertIn("Validated security, privacy and license checks.", stdout)

    def test_scans_github_workflow_files(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            workflow = fixture / ".github" / "workflows" / "validate-skills.yml"
            token = "ghp_" + ("a" * 24)
            workflow.write_text(workflow.read_text(encoding="utf-8") + f"\ntoken: {token}\n", encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn(".github/workflows/validate-skills.yml: possible secret material", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_committed_environment_files(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            assignment = "ATHENOUS_API_KEY" + "=live-secret-value\n"
            (fixture / ".env").write_text(assignment, encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn(".env: committed environment files are not allowed", stdout)
            self.assertIn(".env: possible secret material", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_scans_skill_execution_reports(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            report = fixture / "docs" / "chatgpt-skill-execution-social-media-strategy-2026-12-23.md"
            report.write_text(
                report.read_text(encoding="utf-8") + "\nReviewer: person@example.com\n",
                encoding="utf-8",
            )
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn(
                "docs/chatgpt-skill-execution-social-media-strategy-2026-12-23.md: evidence contains an email address",
                stdout,
            )
            self.assertNotIn("Traceback", stderr)


if __name__ == "__main__":
    unittest.main()
