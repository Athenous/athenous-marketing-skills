"""Load hosted OAuth tool names from the public Athenous MCP reference."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MCP_DOCS = "https://developers.athenous.io/mcp"
COMMITTED_INVENTORY = ROOT / "docs" / "hosted-mcp-tools.json"
API_KEY_MARKER = "Tools with an API key only"
TOOL_ROW = re.compile(r"<tr><td><code>([a-z][a-z0-9_]+)</code></td>")


def hosted_tool_names(html: str | None = None) -> list[str]:
    if COMMITTED_INVENTORY.exists():
        raise ValueError("docs/hosted-mcp-tools.json must not be committed")
    if html is None:
        try:
            request = Request(MCP_DOCS, headers={"User-Agent": "athenous-skills-validator"})
            with urlopen(request, timeout=30) as response:
                html = response.read().decode("utf-8")
        except (URLError, TimeoutError, OSError) as exc:
            raise ValueError(f"could not fetch {MCP_DOCS}: {exc}") from exc
    split_at = html.find(API_KEY_MARKER)
    if split_at < 0:
        raise ValueError(f"{MCP_DOCS} is missing the API-key-only tools section")
    names = TOOL_ROW.findall(html[:split_at])
    if not names:
        raise ValueError(f"{MCP_DOCS} did not list hosted tools")
    if len(names) != len(set(names)):
        raise ValueError("hosted MCP docs have duplicate tool names")
    return names
