"""Regression tests for the per-Skill capability validator."""
import contextlib
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "tests" / "validate_skill_capabilities.py"
SPEC = importlib.util.spec_from_file_location("validate_skill_capabilities", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SkillCapabilityValidatorTests(unittest.TestCase):
    def copy_fixture(self, directory: str) -> Path:
        fixture = Path(directory)
        shutil.copytree(ROOT / "skills", fixture / "skills")
        (fixture / "docs").mkdir()
        shutil.copy2(ROOT / "catalogue.json", fixture / "catalogue.json")
        shutil.copy2(ROOT / "docs" / "hosted-mcp-tools.json", fixture / "docs" / "hosted-mcp-tools.json")
        shutil.copy2(ROOT / "docs" / "skill-mcp-map.json", fixture / "docs" / "skill-mcp-map.json")
        return fixture

    def run_validator(self, fixture: Path):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(VALIDATOR, "ROOT", fixture), contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(
            stderr
        ):
            code = VALIDATOR.main()
        return code, stdout.getvalue(), stderr.getvalue()

    def test_current_repository_maps_validate(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR_PATH)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Validated per-Skill hosted tool maps", result.stdout)

    def test_map_covers_catalogue_and_inventory(self):
        catalogue = json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))["skills"]
        mapping = json.loads((ROOT / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8"))["skills"]
        documented = set(json.loads((ROOT / "docs" / "hosted-mcp-tools.json").read_text(encoding="utf-8"))["tools"])
        self.assertEqual(set(mapping), set(catalogue))
        named = {tool for spec in mapping.values() for tool in spec["tools"]}
        self.assertTrue(named <= documented)
        self.assertEqual(documented - named, set())

    def test_rejects_local_only_tools(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            mapping_path = fixture / "docs" / "skill-mcp-map.json"
            mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
            mapping["skills"]["content-calendar"]["tools"].append("delete_post")
            mapping_path.write_text(json.dumps(mapping), encoding="utf-8")
            skill = fixture / "skills" / "content-calendar" / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8") + "\n`delete_post`\n", encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("content-calendar: local API-key tools listed as hosted ['delete_post']", stdout)
            self.assertIn("content-calendar: Skill names local-only tool delete_post", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_unknown_tools(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            mapping_path = fixture / "docs" / "skill-mcp-map.json"
            mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
            mapping["skills"]["seo-strategist"]["tools"].append("invented_hosted_tool")
            mapping_path.write_text(json.dumps(mapping), encoding="utf-8")
            skill = fixture / "skills" / "seo-strategist" / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8") + "\n`invented_hosted_tool`\n", encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("seo-strategist: undocumented hosted tools ['invented_hosted_tool']", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_generic_activation_text(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            skill = fixture / "skills" / "marketing-brief" / "SKILL.md"
            text = skill.read_text(encoding="utf-8")
            skill.write_text(
                text.replace(
                    "Use when writing a marketing brief that a team can execute without inventing missing business facts.",
                    "The user needs the specialized workflow below.",
                ),
                encoding="utf-8",
            )
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("marketing-brief: activation text is still generic", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_missing_tool_sections(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            skill = fixture / "skills" / "kpi-framework" / "SKILL.md"
            text = skill.read_text(encoding="utf-8").replace("## Athenous tools", "## Hosted helpers")
            skill.write_text(text, encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("kpi-framework: missing ## Athenous tools", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_write_category_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            mapping_path = fixture / "docs" / "skill-mcp-map.json"
            mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
            mapping["skills"]["content-calendar"]["writes"] = []
            mapping_path.write_text(json.dumps(mapping), encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("content-calendar: Skill read tools do not match the map", stdout)
            self.assertIn("content-calendar: Skill declares write tools that the map does not list", stdout)
            self.assertNotIn("Traceback", stderr)

    def test_rejects_prepare_social_strategy_moved_into_reads(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = self.copy_fixture(directory)
            skill = fixture / "skills" / "content-calendar" / "SKILL.md"
            text = skill.read_text(encoding="utf-8")
            text = text.replace(
                "Read or discovery tools this Skill may use when they are listed: `whoami`, `list_workspaces`, `list_connectors`, `list_posts`, `get_post`, `post_analytics_summary`, `get_brand_voice`.",
                "Read or discovery tools this Skill may use when they are listed: `whoami`, `list_workspaces`, `list_connectors`, `list_posts`, `get_post`, `post_analytics_summary`, `get_brand_voice`, `prepare_social_strategy`.",
            )
            text = text.replace(
                "Writes, only when listed and after explicit approval plus the tool confirmation flow: `schedule_post`, `update_post_draft`, `prepare_social_strategy`.",
                "Writes, only when listed and after explicit approval plus the tool confirmation flow: `schedule_post`, `update_post_draft`.",
            )
            skill.write_text(text, encoding="utf-8")
            code, stdout, stderr = self.run_validator(fixture)
            self.assertEqual(code, 1)
            self.assertIn("content-calendar: Skill read tools do not match the map", stdout)
            self.assertIn("content-calendar: Skill write tools do not match the map", stdout)
            self.assertNotIn("Traceback", stderr)


if __name__ == "__main__":
    unittest.main()
