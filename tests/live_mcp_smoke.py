#!/usr/bin/env python3
"""Read-only live smoke test for the Athenous hosted Streamable HTTP MCP server.

Requires ATHENOUS_MCP_ACCESS_TOKEN. Never writes to Athenous. See
docs/live-mcp-smoke-test.md for setup and client-specific evidence.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_URL = "https://mcp.athenous.io/mcp"
READ_ONLY_TOOLS = {
    "whoami", "list_workspaces", "list_connectors", "list_ad_accounts",
    "list_posts", "get_post", "post_analytics_summary",
    "automation_analytics_summary", "list_campaigns", "get_campaign",
    "get_campaign_publications", "list_campaign_bulk_jobs",
    "get_campaign_bulk_job", "validate_campaign_plan",
    "get_campaign_platform_recommendations", "get_brand_voice",
    "list_inbox", "get_inbox_item", "inbox_stats",
    "spy_list_analyses", "spy_get_analysis", "spy_list_watchlists",
    "spy_get_watchlist_activity", "spy_list_competitors", "spy_get_competitor",
    "spy_list_adapters", "spy_compare_analyses", "spy_list_reports",
    "spy_list_campaign_briefs", "mcp_setup_hint",
}
PERMISSION_MARKERS = (
    "permission", "forbidden", "not authorized", "unauthorized",
    "insufficient_scope", "consent", "scope",
)
BRAND_VOICE_MISSING_MARKERS = (
    "not configured", "not set", "no brand voice", "missing brand voice",
)


class SmokeError(RuntimeError):
    pass


class MCPClient:
    def __init__(self, url: str, token: str | None, timeout: int = 30):
        self.url = url
        self.token = token
        self.timeout = timeout
        self.session_id: str | None = None
        self.protocol_version = "2025-03-26"
        self.next_id = 1

    def _post(self, payload: dict[str, Any], authenticated: bool = True):
        data = json.dumps(payload).encode("utf-8")
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        }
        if authenticated and self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        if self.session_id:
            headers["MCP-Session-Id"] = self.session_id
        if self.protocol_version:
            headers["MCP-Protocol-Version"] = self.protocol_version
        request = urllib.request.Request(self.url, data=data, headers=headers, method="POST")
        started = time.monotonic()
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                raw = response.read().decode("utf-8")
                self.session_id = response.headers.get("MCP-Session-Id", self.session_id)
                content_type = response.headers.get("Content-Type", "")
                status = response.status
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            return exc.code, raw, time.monotonic() - started, dict(exc.headers.items())
        except (urllib.error.URLError, TimeoutError) as exc:
            raise SmokeError(f"HTTP transport failed: {exc}") from exc
        return status, self._decode(raw, content_type), time.monotonic() - started, {}

    @staticmethod
    def _decode(raw: str, content_type: str):
        if "text/event-stream" not in content_type:
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return raw
        messages = []
        for block in raw.replace("\r\n", "\n").split("\n\n"):
            data_lines = [line[5:].lstrip() for line in block.splitlines() if line.startswith("data:")]
            if data_lines:
                joined = "\n".join(data_lines)
                try:
                    messages.append(json.loads(joined))
                except json.JSONDecodeError:
                    messages.append(joined)
        return messages

    def rpc(self, method: str, params: dict[str, Any] | None = None):
        request_id = self.next_id
        self.next_id += 1
        payload = {"jsonrpc": "2.0", "id": request_id, "method": method}
        if params is not None:
            payload["params"] = params
        status, body, elapsed, headers = self._post(payload)
        if status >= 400:
            raise SmokeError(f"{method} returned HTTP {status}: {str(body)[:300]}")
        candidates = body if isinstance(body, list) else [body]
        for item in candidates:
            if isinstance(item, dict) and item.get("id") == request_id:
                if "error" in item:
                    raise SmokeError(f"{method} JSON-RPC error: {item['error']}")
                return item.get("result"), elapsed
        raise SmokeError(f"{method} returned no JSON-RPC response (HTTP {status})")

    def notify(self, method: str):
        payload = {"jsonrpc": "2.0", "method": method}
        status, body, _, _ = self._post(payload)
        if status >= 400:
            raise SmokeError(f"{method} notification returned HTTP {status}: {str(body)[:200]}")

    def initialize(self):
        result, elapsed = self.rpc("initialize", {
            "protocolVersion": self.protocol_version,
            "capabilities": {},
            "clientInfo": {"name": "athenous-live-smoke", "version": "1.0.0"},
        })
        negotiated = result.get("protocolVersion") if isinstance(result, dict) else None
        if negotiated:
            self.protocol_version = negotiated
        self.notify("notifications/initialized")
        return result, elapsed


def parse_sse_or_json(raw: str):
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        for line in raw.splitlines():
            if line.startswith("data:"):
                try:
                    return json.loads(line[5:].strip())
                except json.JSONDecodeError:
                    pass
    return None


def unauthenticated_probe(url: str, timeout: int):
    """Confirm the server rejects an unauthenticated MCP initialize request."""
    payload = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26", "capabilities": {},
            "clientInfo": {"name": "athenous-auth-negative-test", "version": "1.0"},
        },
    }).encode()
    request = urllib.request.Request(url, data=payload, method="POST", headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    })
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
            body = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        status = exc.code
        body = exc.read().decode("utf-8", errors="replace")
    if status in (401, 403):
        return {"status": "pass", "http_status": status}
    parsed = parse_sse_or_json(body)
    if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
        message = str(parsed["error"].get("message", "")).lower()
        if any(marker in message for marker in ("auth", "token", "credential", "unauthorized")):
            return {"status": "pass", "http_status": status, "reason": "JSON-RPC authentication rejection"}
    return {
        "status": "fail",
        "http_status": status,
        "reason": "Unauthenticated initialize was not explicitly rejected",
    }


def result_text(result: Any) -> str:
    if not isinstance(result, dict):
        return str(result)
    parts = []
    for item in result.get("content", []):
        if isinstance(item, dict) and isinstance(item.get("text"), str):
            parts.append(item["text"])
    if "structuredContent" in result:
        parts.append(json.dumps(result["structuredContent"], ensure_ascii=False))
    return "\n".join(parts) or json.dumps(result, ensure_ascii=False)


def brand_voice_is_missing(result: Any, text_value: str) -> bool:
    """Recognize explicit empty/unconfigured brand-voice responses."""
    if any(marker in text_value.lower() for marker in BRAND_VOICE_MISSING_MARKERS):
        return True

    def inspect(value: Any) -> bool:
        if isinstance(value, dict):
            for key in ("configured", "is_configured", "isConfigured"):
                if key in value and value[key] is False:
                    return True
            for key in ("brand_voice", "brandVoice", "voice"):
                if key in value and value[key] in (None, {}, "", []):
                    return True
            return any(inspect(child) for child in value.values())
        if isinstance(value, list):
            return any(inspect(child) for child in value)
        return False

    structured = result.get("structuredContent") if isinstance(result, dict) else None
    return inspect(structured)


def classify_tool_error(error: Exception) -> str:
    message = str(error).lower()
    if any(marker in message for marker in PERMISSION_MARKERS):
        return "permission_denied"
    if "not found" in message or "unknown tool" in message:
        return "tool_not_found"
    if "invalid" in message or "validation" in message or "schema" in message:
        return "invalid_arguments"
    if "401" in message or "403" in message or "auth" in message:
        return "authentication"
    return "other"


def load_args() -> dict[str, dict[str, Any]]:
    raw = os.getenv("ATHENOUS_TOOL_ARGS_JSON", "{}")
    value = json.loads(raw)
    if not isinstance(value, dict) or any(not isinstance(v, dict) for v in value.values()):
        raise SmokeError("ATHENOUS_TOOL_ARGS_JSON must be an object mapping tool names to argument objects")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=os.getenv("ATHENOUS_MCP_URL", DEFAULT_URL))
    parser.add_argument("--output", help="Write sanitized JSON report to this path")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    token = os.getenv("ATHENOUS_MCP_ACCESS_TOKEN")
    if not token:
        print("SKIP: set ATHENOUS_MCP_ACCESS_TOKEN to run authenticated hosted checks.", file=sys.stderr)
        return 2

    report: dict[str, Any] = {
        "tested_at": datetime.now(timezone.utc).isoformat(),
        "endpoint": args.url,
        "mode": "read-only",
        "checks": {},
        "tools": [],
        "operations": [],
    }
    auth = unauthenticated_probe(args.url, args.timeout)
    report["checks"]["unauthenticated_request_rejected"] = auth

    client = MCPClient(args.url, token, args.timeout)
    try:
        init, latency = client.initialize()
        report["checks"]["authenticated_initialize"] = {
            "status": "pass", "latency_ms": round(latency * 1000),
            "protocol_version": init.get("protocolVersion") if isinstance(init, dict) else None,
            "server_name": (init.get("serverInfo") or {}).get("name") if isinstance(init, dict) else None,
        }
        tools_result, latency = client.rpc("tools/list", {})
        tools = list(tools_result.get("tools", []))
        cursor = tools_result.get("nextCursor")
        while cursor:
            page, _ = client.rpc("tools/list", {"cursor": cursor})
            tools.extend(page.get("tools", []))
            cursor = page.get("nextCursor")
        names = [tool.get("name") for tool in tools]
        schema_errors = []
        for tool in tools:
            schema = tool.get("inputSchema")
            if not isinstance(schema, dict) or schema.get("type") != "object":
                schema_errors.append(tool.get("name"))
                continue
            properties = schema.get("properties", {})
            required = schema.get("required", [])
            if not isinstance(properties, dict) or any(
                not isinstance(key, str) or not key or not isinstance(value, dict)
                for key, value in properties.items()
            ):
                schema_errors.append(tool.get("name"))
            if (
                not isinstance(required, list)
                or any(not isinstance(key, str) for key in required)
                or not set(required).issubset(set(properties) if isinstance(properties, dict) else set())
            ):
                schema_errors.append(tool.get("name"))
        duplicates = sorted({name for name in names if names.count(name) > 1})
        report["checks"]["tool_discovery"] = {
            "status": "pass" if tools and not duplicates else "fail",
            "count": len(tools), "duplicate_names": duplicates,
            "latency_ms": round(latency * 1000),
        }
        report["checks"]["tool_schemas"] = {
            "status": "pass" if not schema_errors else "fail",
            "count": len(tools) - len(schema_errors), "invalid_tools": schema_errors,
        }
        report["tools"] = sorted(names)

        # A deliberately unknown, non-mutating tool name verifies that protocol
        # errors are surfaced and classified rather than mistaken for success.
        try:
            invalid_result, _ = client.rpc("tools/call", {
                "name": "__athenous_smoke_test_unknown_tool__", "arguments": {},
            })
            if isinstance(invalid_result, dict) and invalid_result.get("isError"):
                report["checks"]["error_handling"] = {
                    "status": "pass", "observation": "unknown tool returned an MCP error",
                }
            else:
                report["checks"]["error_handling"] = {
                    "status": "fail", "observation": "unknown tool request did not return an error",
                }
        except Exception as exc:
            category = classify_tool_error(exc)
            report["checks"]["error_handling"] = {
                "status": "pass" if category == "tool_not_found" else "fail",
                "error_category": category,
            }

        by_name = {tool["name"]: tool for tool in tools if isinstance(tool.get("name"), str)}
        args_by_tool = load_args()
        selected = [
            "whoami", "list_workspaces", "list_connectors", "list_ad_accounts",
            "list_posts", "post_analytics_summary", "automation_analytics_summary",
            "list_campaigns", "list_campaign_bulk_jobs", "get_campaign_bulk_job",
            "list_inbox", "spy_list_analyses", "get_brand_voice",
        ]
        workspace_observations = []
        for name in selected:
            if name not in by_name:
                report["operations"].append({"tool": name, "status": "skip", "reason": "not exposed in this session"})
                continue
            schema = by_name[name].get("inputSchema", {})
            required = schema.get("required", [])
            call_args = args_by_tool.get(name, {})
            if any(key not in call_args for key in required):
                report["operations"].append({
                    "tool": name, "status": "skip",
                    "reason": "required arguments not supplied in ATHENOUS_TOOL_ARGS_JSON",
                })
                continue
            started = time.monotonic()
            try:
                result, _ = client.rpc("tools/call", {"name": name, "arguments": call_args})
                is_error = bool(result.get("isError")) if isinstance(result, dict) else False
                text_value = result_text(result)
                status = "fail" if is_error else "pass"
                detail = "tool returned an MCP error" if is_error else "read completed"
                error_category = classify_tool_error(Exception(text_value)) if is_error else None
                if is_error and error_category == "permission_denied":
                    status = "skip"
                    detail = "read requires a permission or consent not granted to this identity"
                if name == "get_brand_voice" and not is_error:
                    if brand_voice_is_missing(result, text_value):
                        report["checks"]["missing_brand_voice_handling"] = {
                            "status": "pass", "observation": "workspace reports no configured brand voice",
                        }
                    else:
                        report["checks"]["missing_brand_voice_handling"] = {
                            "status": "not_tested",
                            "observation": "brand voice is present or absence is not explicit; use a dedicated unconfigured workspace to test the missing case",
                        }
                if name in ("whoami", "list_workspaces") and not is_error:
                    workspace_observations.append(text_value)
                report["operations"].append({
                    "tool": name, "status": status, "latency_ms": round((time.monotonic() - started) * 1000),
                    "detail": detail,
                    **({"error_category": error_category} if error_category else {}),
                })
            except Exception as exc:  # report categories, never raw server payloads
                report["operations"].append({
                    "tool": name, "status": "fail",
                    "error_category": classify_tool_error(exc),
                })

        expected_workspace = os.getenv("ATHENOUS_EXPECTED_WORKSPACE_ID")
        if expected_workspace:
            matched = any(expected_workspace in value for value in workspace_observations)
            report["checks"]["workspace_binding"] = {
                "status": "pass" if matched else "fail",
                "expected_workspace_checked": True,
                "observation": "expected workspace identifier found in identity/workspace read" if matched
                    else "expected workspace identifier not found in whoami or list_workspaces response",
            }
        else:
            report["checks"]["workspace_binding"] = {
                "status": "not_tested",
                "reason": "set ATHENOUS_EXPECTED_WORKSPACE_ID to verify the workspace bound to this OAuth grant",
            }

        # Summarize health signals without retaining customer identifiers or payloads.
        connector_reads = [item for item in report["operations"] if item.get("tool") == "list_connectors" and item.get("status") == "pass"]
        bulk_reads = [item for item in report["operations"] if item.get("tool") in ("list_campaign_bulk_jobs", "get_campaign_bulk_job") and item.get("status") == "pass"]
        report["workspace_health_signals"] = {
            "connector_inventory_read": bool(connector_reads),
            "bulk_job_inventory_read": bool(bulk_reads),
            "note": "Detailed connector states and job diagnostics must be reviewed in the authorized workspace; this public-safe report intentionally omits raw records and IDs.",
        }

        permission_tool = os.getenv("ATHENOUS_PERMISSION_PROBE_TOOL", "")
        if permission_tool:
            if permission_tool not in READ_ONLY_TOOLS or permission_tool not in by_name:
                report["checks"]["missing_permissions"] = {
                    "status": "fail", "reason": "permission probe must be an exposed, allowlisted read-only tool",
                }
            else:
                try:
                    probe_args = args_by_tool.get(permission_tool, {})
                    schema = by_name[permission_tool].get("inputSchema", {})
                    if any(key not in probe_args for key in schema.get("required", [])):
                        report["checks"]["missing_permissions"] = {
                            "status": "not_tested", "reason": "required probe arguments not supplied",
                        }
                    else:
                        result, _ = client.rpc("tools/call", {
                            "name": permission_tool, "arguments": probe_args,
                        })
                        if isinstance(result, dict) and result.get("isError"):
                            category = classify_tool_error(Exception(result_text(result)))
                            report["checks"]["missing_permissions"] = {
                                "status": "pass" if category == "permission_denied" else "fail",
                                "error_category": category,
                            }
                        else:
                            report["checks"]["missing_permissions"] = {
                                "status": "not_tested",
                                "reason": "restricted read succeeded; use a test identity without that permission",
                            }
                except Exception as exc:
                    category = classify_tool_error(exc)
                    report["checks"]["missing_permissions"] = {
                        "status": "pass" if category == "permission_denied" else "fail",
                        "error_category": category,
                    }
        else:
            report["checks"]["missing_permissions"] = {
                "status": "not_tested",
                "reason": "set ATHENOUS_PERMISSION_PROBE_TOOL to a read-only tool the test identity is not permitted to use",
            }

    except Exception as exc:
        report["checks"]["authenticated_initialize"] = {
            "status": "fail", "error_category": classify_tool_error(exc),
        }

    statuses = [item.get("status") for item in report["checks"].values()]
    statuses.extend(item.get("status") for item in report["operations"])
    report["overall"] = (
        "fail" if "fail" in statuses else
        "pass" if statuses and all(status == "pass" for status in statuses) else
        "partial"
    )
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 1 if report["overall"] == "fail" else 0


if __name__ == "__main__":
    raise SystemExit(main())
