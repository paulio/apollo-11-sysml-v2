#!/usr/bin/env python3
"""Minimal stdio MCP server for read-only SysML queries via syster.

This server intentionally exposes only read-like operations and enforces that
all path-based requests stay under a configured repository root.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


SERVER_NAME = "syster-sysml-mcp"
SERVER_VERSION = "0.1.0"
JSONRPC_VERSION = "2.0"


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a read-only syster MCP server over stdio")
    parser.add_argument("--repo-root", default=".", help="Repository root path")
    parser.add_argument("--allowed-path-prefix", default=None, help="Allowed path prefix (defaults to repo root)")
    parser.add_argument("--pinned-version", default="0.4.3-alpha", help="Pinned syster version")
    parser.add_argument("--syster-bin", default="syster", help="Path to syster executable")
    parser.add_argument("--timeout-seconds", type=int, default=10, help="Timeout for syster calls")
    return parser.parse_args()


def _real(path: str) -> Path:
    return Path(path).expanduser().resolve()


def _is_within(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


class SysterMcpServer:
    def __init__(self, args: argparse.Namespace) -> None:
        self.repo_root = _real(args.repo_root)
        self.allowed_prefix = _real(args.allowed_path_prefix) if args.allowed_path_prefix else self.repo_root
        self.pinned_version = args.pinned_version
        self.syster_bin = args.syster_bin
        self.timeout_seconds = args.timeout_seconds
        self._shutdown_requested = False
        self.default_model_target = self._detect_default_model_target()

    def _detect_default_model_target(self) -> Path:
        candidate = self.repo_root / "Apollo11Model.sysml"
        if candidate.exists():
            return candidate.resolve()
        return self.repo_root

    def run(self) -> int:
        for raw in sys.stdin:
            line = raw.strip()
            if not line:
                continue
            try:
                req = json.loads(line)
            except json.JSONDecodeError:
                continue

            if not isinstance(req, dict):
                continue

            msg_id = req.get("id")
            method = req.get("method")
            params = req.get("params", {})

            if method == "exit":
                break

            if method == "notifications/initialized":
                continue

            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                }
                self._send_result(msg_id, result)
                continue

            if method == "shutdown":
                self._shutdown_requested = True
                self._send_result(msg_id, None)
                continue

            if self._shutdown_requested:
                self._send_error(msg_id, -32000, "Server is shutting down")
                continue

            if method == "tools/list":
                self._send_result(msg_id, {"tools": self._tools_schema()})
                continue

            if method == "tools/call":
                if not isinstance(params, dict):
                    self._send_error(msg_id, -32602, "Invalid params")
                    continue
                self._handle_tools_call(msg_id, params)
                continue

            if msg_id is not None:
                self._send_error(msg_id, -32601, f"Method not found: {method}")

        return 0

    def _tools_schema(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": "sysml_readiness_check",
                "description": "Check syster availability, pinned version match, and model-read readiness.",
                "inputSchema": {
                    "type": "object",
                    "properties": {},
                    "additionalProperties": False,
                },
            },
            {
                "name": "sysml_list_elements",
                "description": "List SysML elements from a file or directory under the repository root.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "scopePath": {"type": "string", "description": "Optional repo-relative .sysml file or directory"},
                        "kind": {"type": "string", "description": "Optional metaclass filter"},
                    },
                    "additionalProperties": False,
                },
            },
            {
                "name": "sysml_query_elements",
                "description": "Query SysML elements by substring name, optionally filtered by kind.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Name substring to match"},
                        "scopePath": {"type": "string", "description": "Optional repo-relative .sysml file or directory"},
                        "kind": {"type": "string", "description": "Optional metaclass filter"},
                    },
                    "required": ["name"],
                    "additionalProperties": False,
                },
            },
            {
                "name": "sysml_inspect_element",
                "description": "Inspect a specific SysML element by name or qualified name.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Element name or qualified name"},
                        "scopePath": {"type": "string", "description": "Optional repo-relative .sysml file or directory"},
                    },
                    "required": ["name"],
                    "additionalProperties": False,
                },
            },
        ]

    def _handle_tools_call(self, msg_id: Any, params: Dict[str, Any]) -> None:
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        if not isinstance(arguments, dict):
            self._send_error(msg_id, -32602, "Tool arguments must be an object")
            return

        try:
            if tool_name == "sysml_readiness_check":
                payload = self._tool_readiness_check()
            elif tool_name == "sysml_list_elements":
                payload = self._tool_list_elements(arguments)
            elif tool_name == "sysml_query_elements":
                payload = self._tool_query_elements(arguments)
            elif tool_name == "sysml_inspect_element":
                payload = self._tool_inspect_element(arguments)
            else:
                self._send_error(msg_id, -32602, f"Unknown tool: {tool_name}")
                return
        except ValueError as exc:
            self._send_error(msg_id, -32602, str(exc))
            return
        except Exception as exc:  # pragma: no cover - defensive fallback
            self._send_error(msg_id, -32000, f"Tool execution failed: {exc}")
            return

        self._send_result(
            msg_id,
            {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(payload, indent=2),
                    }
                ]
            },
        )

    def _resolve_scope(self, scope_path: Optional[str]) -> Path:
        if scope_path:
            target = _real(str(self.repo_root / scope_path))
        else:
            target = self.default_model_target

        if not _is_within(target, self.allowed_prefix):
            raise ValueError("scopePath is outside allowed repository boundary")
        if not target.exists():
            raise ValueError("scopePath does not exist")
        return target

    def _tool_readiness_check(self) -> Dict[str, Any]:
        version_proc = subprocess.run(
            [self.syster_bin, "--version"],
            capture_output=True,
            text=True,
            timeout=self.timeout_seconds,
            check=False,
        )
        version_text = (version_proc.stdout or version_proc.stderr).strip()
        parsed_version = version_text.replace("syster", "").strip()

        list_probe = self._run_syster(self.default_model_target, ["--json", "--list"])

        return {
            "repoRoot": str(self.repo_root),
            "allowedPathPrefix": str(self.allowed_prefix),
            "syster": {
                "versionOutput": version_text,
                "parsedVersion": parsed_version,
                "pinnedVersion": self.pinned_version,
                "matchesPinned": parsed_version == self.pinned_version,
                "available": version_proc.returncode == 0,
            },
            "modelReadProbe": {
                "target": str(self.default_model_target),
                "ok": list_probe["ok"],
                "exitCode": list_probe["exitCode"],
                "stderr": list_probe["stderr"],
            },
        }

    def _tool_list_elements(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        target = self._resolve_scope(arguments.get("scopePath"))
        kind = arguments.get("kind")
        extra_args = ["--json", "--list"]
        if kind:
            extra_args.extend(["--kind", str(kind)])
        result = self._run_syster(target, extra_args)
        return {"scopePath": str(target), **result}

    def _tool_query_elements(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        name = str(arguments.get("name", "")).strip()
        if not name:
            raise ValueError("name is required")
        target = self._resolve_scope(arguments.get("scopePath"))
        kind = arguments.get("kind")

        extra_args = ["--json", "--query", name]
        if kind:
            extra_args.extend(["--kind", str(kind)])
        result = self._run_syster(target, extra_args)
        return {"scopePath": str(target), "query": name, **result}

    def _tool_inspect_element(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        name = str(arguments.get("name", "")).strip()
        if not name:
            raise ValueError("name is required")
        target = self._resolve_scope(arguments.get("scopePath"))
        result = self._run_syster(target, ["--json", "--inspect", name])
        return {"scopePath": str(target), "element": name, **result}

    def _run_syster(self, target: Path, extra_args: List[str]) -> Dict[str, Any]:
        cmd = [self.syster_bin, str(target)] + extra_args
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=self.timeout_seconds,
            check=False,
            cwd=str(self.repo_root),
            env=self._safe_env(),
        )

        payload: Dict[str, Any] = {
            "ok": proc.returncode == 0,
            "exitCode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "command": cmd,
        }
        parsed_json: Optional[Any] = None
        if proc.stdout:
            try:
                parsed_json = json.loads(proc.stdout)
            except json.JSONDecodeError:
                parsed_json = None
        if parsed_json is not None:
            payload["json"] = parsed_json
        return payload

    def _safe_env(self) -> Dict[str, str]:
        env = dict(os.environ)
        return env

    def _send_result(self, msg_id: Any, result: Any) -> None:
        if msg_id is None:
            return
        self._write_message({"jsonrpc": JSONRPC_VERSION, "id": msg_id, "result": result})

    def _send_error(self, msg_id: Any, code: int, message: str) -> None:
        if msg_id is None:
            return
        self._write_message(
            {
                "jsonrpc": JSONRPC_VERSION,
                "id": msg_id,
                "error": {
                    "code": code,
                    "message": message,
                },
            }
        )

    def _write_message(self, message: Dict[str, Any]) -> None:
        sys.stdout.write(json.dumps(message, ensure_ascii=True) + "\n")
        sys.stdout.flush()


def main() -> int:
    args = _parse_args()
    server = SysterMcpServer(args)
    return server.run()


if __name__ == "__main__":
    raise SystemExit(main())
