"""Regression tests for malformed documented MCP inventory payloads."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "tests" / "validate_mcp_inventory.py"
SPEC = importlib.util.spec_from_file_location("validate_mcp_inventory", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class McpInventoryValidatorTests(unittest.TestCase):
    def run_with_documented_payload(self, payload):
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "hosted-mcp-tools.json"
            inventory.write_text(json.dumps(payload), encoding="utf-8")
            stdout = io.StringIO()
            stderr = io.StringIO()
            with patch.object(VALIDATOR, "DOCUMENTED", inventory), patch(
                "sys.argv", ["validate_mcp_inventory.py"]
            ), contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = VALIDATOR.main()
            return code, stdout.getvalue(), stderr.getvalue()

    def test_documented_inventory_array_returns_controlled_error(self):
        code, stdout, stderr = self.run_with_documented_payload(["list_posts"])
        self.assertEqual(code, 2)
        self.assertIn("ERROR: documented inventory must be a JSON object", stderr)
        self.assertNotIn("Traceback", stderr)

    def test_documented_inventory_requires_official_source_and_tools(self):
        payload = {
            "source": "https://developers.athenous.io/mcp",
            "tools": ["list_posts", "list_connectors"],
        }
        code, stdout, stderr = self.run_with_documented_payload(payload)
        self.assertEqual(code, 0, stderr)
        self.assertIn("Documented hosted tools: 2", stdout)

    def test_runtime_inventory_still_accepts_array_or_object(self):
        self.assertEqual(VALIDATOR.names_from(["list_posts"], "runtime inventory"), {"list_posts"})
        self.assertEqual(
            VALIDATOR.names_from({"tools": ["list_posts"]}, "runtime inventory"),
            {"list_posts"},
        )

    def test_runtime_subset_is_allowed_and_undocumented_tools_fail(self):
        documented = {
            "source": "https://developers.athenous.io/mcp",
            "tools": ["list_posts", "list_connectors"],
        }
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "hosted-mcp-tools.json"
            inventory.write_text(json.dumps(documented), encoding="utf-8")
            subset = Path(directory) / "subset.json"
            subset.write_text(json.dumps({"tools": ["list_posts"]}), encoding="utf-8")
            extra = Path(directory) / "extra.json"
            extra.write_text(json.dumps({"tools": ["list_posts", "publish_post"]}), encoding="utf-8")
            stdout = io.StringIO()
            with patch.object(VALIDATOR, "DOCUMENTED", inventory), patch(
                "sys.argv", ["validate_mcp_inventory.py", "--runtime-inventory", str(subset)]
            ), contextlib.redirect_stdout(stdout):
                self.assertEqual(VALIDATOR.main(), 0)
            self.assertIn("SESSION SUBSET", stdout.getvalue())
            stdout = io.StringIO()
            with patch.object(VALIDATOR, "DOCUMENTED", inventory), patch(
                "sys.argv", ["validate_mcp_inventory.py", "--runtime-inventory", str(extra)]
            ), contextlib.redirect_stdout(stdout):
                self.assertEqual(VALIDATOR.main(), 1)
            self.assertIn("INVENTORY DRIFT", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
