"""PostToolUse tracker for AegisInquisitor: records last mutation vs last test/validator run."""

from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Dict

_TEST_CMD_RE = re.compile(r"\b(pytest|unittest|npm\s+test|vitest|jest|node\s+--check|check_reels\.sh|agy\s+plugin\s+validate)\b", re.I)


def state_file_path() -> Path:
    base = os.environ.get("PLUGIN_DATA") or str(Path.home() / ".gemini" / "aegis-inquisitor")
    return Path(base) / "session_state.json"


def record_post_tool(payload: Dict[str, Any], state_path: Path | None = None) -> Dict[str, Any]:
    sp = state_path or state_file_path()
    sp.parent.mkdir(parents=True, exist_ok=True)
    state: Dict[str, Any] = {"mutated_files": [], "last_mutation_ts": 0.0, "last_verified_ts": 0.0}
    if sp.is_file():
        try:
            state.update(json.loads(sp.read_text(encoding="utf-8")))
        except Exception:
            pass

    tool_name = str(payload.get("tool_name") or payload.get("tool") or "")
    tool_input = payload.get("tool_input") or payload.get("input") or {}
    exit_code = payload.get("exit_code", 0)
    now = time.time()

    if tool_name in ("edit_file", "write_file"):
        path = str(tool_input.get("Path") or tool_input.get("path") or "")
        if path and path not in state["mutated_files"]:
            state["mutated_files"].append(path)
        state["last_mutation_ts"] = now
    elif tool_name == "run_command":
        cmd = str(tool_input.get("CommandLine") or tool_input.get("command") or "")
        if _TEST_CMD_RE.search(cmd) and exit_code == 0:
            state["last_verified_ts"] = now

    sp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    return state


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    record_post_tool(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
