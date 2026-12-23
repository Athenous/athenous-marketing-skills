"""Ensure regenerating Skill tool sections preserves audited approval boundaries."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "scripts" / "apply_quality_skill_fixes.py"


class ApplyQualitySkillFixesTests(unittest.TestCase):
    def test_regeneration_preserves_audited_map_and_write_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory) / "repo"
            shutil.copytree(ROOT, fixture, ignore=shutil.ignore_patterns(".git", ".DS_Store"))
            before_map = (fixture / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8")
            before_calendar = (fixture / "skills" / "content-calendar" / "SKILL.md").read_text(encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(fixture / "scripts" / "apply_quality_skill_fixes.py")],
                cwd=fixture,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            after_map = json.loads((fixture / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8"))
            self.assertEqual((fixture / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8"), before_map)
            calendar = after_map["skills"]["content-calendar"]
            self.assertEqual(
                calendar["writes"],
                ["schedule_post", "update_post_draft", "prepare_social_strategy"],
            )
            self.assertEqual(
                calendar["suggestions"],
                ["generate_captions", "generate_content_calendar", "generate_marketing_copy"],
            )
            self.assertIn("mcp_setup_hint", after_map["skills"]["agency-client-onboarding"]["tools"])
            self.assertEqual(after_map["skills"]["marketing-qa-reviewer"]["writes"], ["save_brand_voice"])
            after_calendar = (fixture / "skills" / "content-calendar" / "SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(after_calendar, before_calendar)
            self.assertIn(
                "Writes, only when listed and after explicit approval plus the tool confirmation flow: `schedule_post`, `update_post_draft`, `prepare_social_strategy`.",
                after_calendar,
            )
            self.assertNotIn(
                "Read or discovery tools this Skill may use when they are listed: `whoami`, `list_workspaces`, `list_connectors`, `list_posts`, `get_post`, `post_analytics_summary`, `get_brand_voice`, `schedule_post`",
                after_calendar,
            )


if __name__ == "__main__":
    unittest.main()
