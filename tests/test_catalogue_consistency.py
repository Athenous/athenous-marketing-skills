"""Validate the canonical 50-Skill catalogue against repository contents."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogueConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))
        cls.entries = cls.catalogue["skills"]
        cls.skill_dirs = {
            path.parent.name
            for path in (ROOT / "skills").glob("*/SKILL.md")
        }
        cls.markdown = (ROOT / "docs" / "catalogue.md").read_text(encoding="utf-8")

    def test_declared_count_matches_json_and_skill_files(self):
        self.assertEqual(self.catalogue["skill_count"], 50)
        self.assertEqual(len(self.entries), 50)
        self.assertEqual(len(self.skill_dirs), 50)
        self.assertEqual(set(self.entries), self.skill_dirs)

    def test_no_duplicate_or_missing_skill_slugs(self):
        self.assertEqual(len(self.entries), len(set(self.entries)))
        self.assertEqual(set(self.entries), self.skill_dirs)

    def test_category_totals_equal_fifty(self):
        categories = self.catalogue["categories"]
        self.assertEqual(sum(categories.values()), 50)
        self.assertEqual(len(categories), 5)
        self.assertTrue(all(count == 10 for count in categories.values()))

    def test_markdown_catalogue_links_every_skill_once(self):
        linked = re.findall(r"\]\(\.\./skills/([^/]+)/SKILL\.md\)", self.markdown)
        self.assertEqual(len(linked), 50)
        self.assertEqual(set(linked), self.skill_dirs)
        self.assertEqual(len(linked), len(set(linked)))

    def test_conversion_map_covers_every_skill_once(self):
        conversion = (ROOT / "docs" / "skill-to-product-map.md").read_text(encoding="utf-8")
        mapped = re.findall(r"^\| `([a-z0-9-]+)` \|", conversion, flags=re.MULTILINE)
        self.assertEqual(len(mapped), 50)
        self.assertEqual(set(mapped), self.skill_dirs)
        self.assertEqual(len(mapped), len(set(mapped)))


if __name__ == "__main__":
    unittest.main()
