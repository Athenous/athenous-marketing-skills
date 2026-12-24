"""Regression tests for the text clients use to select a Skill."""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class SkillDescriptionTests(unittest.TestCase):
    def setUp(self):
        self.texts = {p.parent.name: p.read_text(encoding="utf-8") for p in SKILLS.glob("*/SKILL.md")}

    def test_descriptions_state_when_to_use_and_where_to_go_instead(self):
        for name, text in self.texts.items():
            with self.subTest(skill=name):
                description = re.search(r"(?m)^description: (.+)$", text).group(1)
                self.assertIn("Use when", description)
                self.assertIn("Not for", description)
                self.assertLessEqual(len(description), 400)
                # Plain YAML scalars must not contain these sequences.
                self.assertNotIn(": ", description)
                self.assertNotIn(" #", description)
                for target in re.findall(r"\buse ([a-z]+(?:-[a-z]+)+)", description):
                    self.assertIn(target, self.texts)
                    self.assertNotEqual(target, name)

    def test_quality_rules_are_not_repeated(self):
        for name, text in self.texts.items():
            with self.subTest(skill=name):
                sections = re.findall(
                    r"(?ms)^#{2,3} (?:Quality gates|Quality and decision rules|(?:Final q|Q)uality check)\n(.*?)(?=^#{2,3} |\Z)",
                    text,
                )
                self.assertEqual(len(sections), 1)


if __name__ == "__main__":
    unittest.main()
