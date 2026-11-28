"""PreToolUse guard for AegisInquisitor (warn-mode default; checks destructive git commands)."""

from __future__ import annotations

import json
import os
import re
import sys
from typing import Any, Dict

_DESTRUCTIVE_GIT_RE = re.compile(
    r"\bgit\s+(?:reset\s+--hard|checkout\s+--|restore\b|clean\s+-[a-z]*f|rebase\b|push\b)",
    re.I,
)


def evaluate_pre_tool(payload: Dict[str, Any], mode: str = "warn") -> Dict[str, Any]:
    tool_name = str(payload.get("tool_name") or payload.get("tool") or "")
    tool_input = payload.get("tool_input") or payload.get("input") or {}
    cmd = str(tool_input.get("CommandLine") or tool_input.get("command") or "")

    if tool_name == "run_command" and _DESTRUCTIVE_GIT_RE.search(cmd):
        msg = f"[aegis-inquisitor] G11 git-safety warning: destructive git command detected: {cmd}"
        return {"allow": mode != "block", "warning": msg}
    return {"allow": True, "warning": ""}


def main() -> int:
    mode = os.environ.get("AEGIS_STOP_GATE_MODE", "warn").strip().lower()
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    res = evaluate_pre_tool(payload, mode=mode)
    if res.get("warning"):
        print(res["warning"], file=sys.stderr)
    return 0 if res["allow"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
