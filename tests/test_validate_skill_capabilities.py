"""Regression tests for the per-Skill capability validator."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "tests" / "validate_skill_capabilities.py"


class SkillCapabilityValidatorTests(unittest.TestCase):
    def test_current_repository_maps_validate(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR)],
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


if __name__ == "__main__":
    unittest.main()
