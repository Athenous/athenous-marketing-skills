"""Regression tests for the public hosted MCP inventory validator."""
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

DOCS_PATH = ROOT / "scripts" / "hosted_mcp_docs.py"
DOCS_SPEC = importlib.util.spec_from_file_location("hosted_mcp_docs", DOCS_PATH)
DOCS = importlib.util.module_from_spec(DOCS_SPEC)
DOCS_SPEC.loader.exec_module(DOCS)

SAMPLE_HTML = """
<table>
<tr><td><code>list_posts</code></td><td>None.</td><td>List posts.</td></tr>
<tr><td><code>list_connectors</code></td><td>None.</td><td>List connectors.</td></tr>
</table>
<h2>Tools with an API key only</h2>
<table>
<tr><td><code>publish_post</code></td><td>None.</td><td>Publish a post.</td></tr>
</table>
"""


class McpInventoryValidatorTests(unittest.TestCase):
    def test_public_docs_parser_keeps_hosted_tools_only(self):
        self.assertEqual(DOCS.hosted_tool_names(SAMPLE_HTML), ["list_posts", "list_connectors"])

    def test_public_docs_parser_requires_api_key_section(self):
        with self.assertRaises(ValueError):
            DOCS.hosted_tool_names("<table><tr><td><code>list_posts</code></td></tr></table>")

    def test_live_public_docs_list_hosted_tools(self):
        names = DOCS.hosted_tool_names()
        self.assertGreaterEqual(len(names), 1)
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("whoami", names)
        self.assertNotIn("publish_post", names)

    def test_runtime_inventory_still_accepts_array_or_object(self):
        self.assertEqual(VALIDATOR.names_from(["list_posts"], "runtime inventory"), {"list_posts"})
        self.assertEqual(
            VALIDATOR.names_from({"tools": ["list_posts"]}, "runtime inventory"),
            {"list_posts"},
        )

    def test_runtime_subset_is_allowed_and_undocumented_tools_fail(self):
        documented = ["list_posts", "list_connectors"]
        with tempfile.TemporaryDirectory() as directory:
            subset = Path(directory) / "subset.json"
            subset.write_text(json.dumps({"tools": ["list_posts"]}), encoding="utf-8")
            extra = Path(directory) / "extra.json"
            extra.write_text(json.dumps({"tools": ["list_posts", "publish_post"]}), encoding="utf-8")
            stdout = io.StringIO()
            with patch.object(VALIDATOR, "hosted_tool_names", return_value=documented), patch(
                "sys.argv", ["validate_mcp_inventory.py", "--runtime-inventory", str(subset)]
            ), contextlib.redirect_stdout(stdout):
                self.assertEqual(VALIDATOR.main(), 0)
            self.assertIn("SESSION SUBSET", stdout.getvalue())
            stdout = io.StringIO()
            with patch.object(VALIDATOR, "hosted_tool_names", return_value=documented), patch(
                "sys.argv", ["validate_mcp_inventory.py", "--runtime-inventory", str(extra)]
            ), contextlib.redirect_stdout(stdout):
                self.assertEqual(VALIDATOR.main(), 1)
            self.assertIn("INVENTORY DRIFT", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
