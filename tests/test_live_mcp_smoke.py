import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("live_mcp_smoke.py")
SPEC = importlib.util.spec_from_file_location("live_mcp_smoke", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class LiveMcpSmokeTests(unittest.TestCase):
    def test_sse_decode(self):
        value = MODULE.MCPClient._decode(
            'event: message\ndata: {"jsonrpc":"2.0","id":1,"result":{"ok":true}}\n\n',
            "text/event-stream",
        )
        self.assertEqual(value[0]["result"]["ok"], True)

    def test_json_decode(self):
        value = MODULE.MCPClient._decode('{"tools":[]}', "application/json")
        self.assertEqual(value, {"tools": []})

    def test_permission_error_classification(self):
        self.assertEqual(
            MODULE.classify_tool_error(Exception("insufficient_scope: permission denied")),
            "permission_denied",
        )

    def test_unknown_tool_classification(self):
        self.assertEqual(
            MODULE.classify_tool_error(Exception("unknown tool name")),
            "tool_not_found",
        )

    def test_result_text_uses_structured_content(self):
        result = {
            "content": [{"type": "text", "text": "read ok"}],
            "structuredContent": {"count": 3},
        }
        rendered = MODULE.result_text(result)
        self.assertIn("read ok", rendered)
        self.assertIn('"count": 3', rendered)

    def test_missing_brand_voice_explicit_flag(self):
        self.assertTrue(MODULE.brand_voice_is_missing(
            {"structuredContent": {"configured": False}}, ""
        ))

    def test_missing_brand_voice_null_payload(self):
        self.assertTrue(MODULE.brand_voice_is_missing(
            {"structuredContent": {"brandVoice": None}}, ""
        ))

    def test_configured_brand_voice_not_missing(self):
        self.assertFalse(MODULE.brand_voice_is_missing(
            {"structuredContent": {"brandVoice": {"tone": "clear"}}}, ""
        ))

    def test_read_only_allowlist_excludes_mutations(self):
        self.assertIn("list_posts", MODULE.READ_ONLY_TOOLS)
        self.assertIn("get_brand_voice", MODULE.READ_ONLY_TOOLS)
        self.assertNotIn("schedule_post", MODULE.READ_ONLY_TOOLS)
        self.assertNotIn("save_brand_voice", MODULE.READ_ONLY_TOOLS)


if __name__ == "__main__":
    unittest.main()
