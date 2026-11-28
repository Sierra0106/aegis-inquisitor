"""Stop-gate for AegisInquisitor (warn mode by default): checks whether tests ran after last mutation."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Dict

from post_tool_tracker import state_file_path


def evaluate_stop_gate(state_path: Path | None = None, mode: str = "warn") -> Dict[str, Any]:
    sp = state_path or state_file_path()
    if not sp.is_file():
        return {"passed": True, "exit_code": 0, "warning": ""}

    try:
        state = json.loads(sp.read_text(encoding="utf-8"))
    except Exception:
        return {"passed": True, "exit_code": 0, "warning": ""}

    last_mut = float(state.get("last_mutation_ts") or 0.0)
    last_ver = float(state.get("last_verified_ts") or 0.0)
    mutated = state.get("mutated_files") or []

    if last_mut > 0 and last_ver < last_mut:
        msg = (
            f"[aegis-inquisitor] WARN: {len(mutated)} file(s) modified after the last passing test/validator run. "
            "Run verification before claiming completion."
        )
        return {
            "passed": False,
            "exit_code": 2 if mode == "block" else 0,
            "warning": msg,
        }
    return {"passed": True, "exit_code": 0, "warning": ""}


def main() -> int:
    mode = os.environ.get("AEGIS_STOP_GATE_MODE", "warn").strip().lower()
    res = evaluate_stop_gate(mode=mode)
    if res.get("warning"):
        print(res["warning"], file=sys.stderr)
    return int(res["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
