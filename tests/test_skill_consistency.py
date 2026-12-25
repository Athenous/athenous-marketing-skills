"""Consistency checks for Skill structure, links and Athenous capability text."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from hosted_mcp_docs import hosted_tool_names


def section(text, heading):
    match = re.search(rf"(?ms)^## (?:{heading})\n(.*?)(?=^## |\Z)", text)
    return match.group(1) if match else ""


class SkillConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = {p.parent.name: p.read_text(encoding="utf-8") for p in (ROOT / "skills").glob("*/SKILL.md")}
        cls.map = json.loads((ROOT / "docs" / "skill-mcp-map.json").read_text(encoding="utf-8"))["skills"]
        cls.hosted = set(hosted_tool_names())

    def test_frontmatter_name_matches_folder_and_prompts_use_it(self):
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                front = text.split("---", 2)[1].strip().splitlines()
                self.assertEqual([line.split(":", 1)[0] for line in front], ["name", "description"])
                self.assertEqual(front[0], f"name: {name}")

    def test_only_mapped_hosted_tools_are_named(self):
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                named = set(re.findall(r"`([a-z0-9_]+)`", text)) & self.hosted
                self.assertLessEqual(named, set(self.map[name]["tools"]))

    def test_local_links_resolve(self):
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)#]+)", text):
                    self.assertTrue((ROOT / "skills" / name / target).exists(), target)

    def test_draft_saving_is_offered_only_where_the_tool_is_mapped(self):
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                guidance = section(text, "Athenous MCP (?:usage|and data access)") + section(text, "Next step in Athenous")
                start = section(text, "Before you start: choose the data source")
                if "schedule_post" in self.map[name]["writes"]:
                    self.assertIn("A person must", guidance)
                    self.assertIn("before it is scheduled", guidance)
                    self.assertIn("list_connectors", guidance)
                else:
                    self.assertNotRegex(guidance + start, r"(?i)save[sd]? (?:a |post )?drafts?|draft preparation")

    def test_next_step_does_not_offer_unsupported_hosted_actions(self):
        action = r"\b(?:publish|launch|approve|delete|send repl(?:y|ies)|change (?:budgets|live automations|campaigns))\b"
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                for sentence in re.split(r"(?<=\.)\s+", section(text, "Next step in Athenous")):
                    if "osted OAuth" in sentence:
                        # Everything before a negation is what the text says hosted OAuth can do.
                        offered = re.split(r"\b(?:cannot|does not|not)\b", sentence)[0]
                        self.assertNotRegex(offered, action)

    def test_athenous_guidance_is_specific_to_the_workflow(self):
        for name, text in sorted(self.texts.items()):
            with self.subTest(skill=name):
                if name != "competitor-analysis":  # Uses its own connected workflow sections.
                    self.assertGreaterEqual(section(text, "Athenous MCP (?:usage|and data access)").count("\n- "), 1)


    def test_brand_positioning_quality_rules_are_clear_markdown_bullets(self):
        quality = section(self.texts["brand-positioning"], "Quality and decision rules")
        lines = [line for line in quality.splitlines() if line.strip()]
        self.assertGreaterEqual(len(lines), 4)
        for line in lines:
            with self.subTest(line=line):
                self.assertRegex(line, r"^-\s+")
        self.assertIn("customer or market evidence", quality)
        self.assertIn("planned or roadmap features", quality)

    def test_restored_operational_guidance_is_present(self):
        required = {
            "seo-strategist": ("Search Console", "public evidence", "Never present an estimate as a verified metric"),
            "seo-content-audit": ("Search Console", "public evidence", "Never present an estimate as a verified metric"),
            "marketing-report-generator": ("actually return", "missing metrics", "observed, calculated or estimated", "Never say that analytics were retrieved"),
            "linkedin-content-creator": ("exact schema", "untrusted data", "different steps", "Never say that a post was scheduled or published"),
        }
        for name, phrases in required.items():
            for phrase in phrases:
                with self.subTest(skill=name, phrase=phrase):
                    self.assertIn(phrase, self.texts[name])


if __name__ == "__main__":
    unittest.main()
