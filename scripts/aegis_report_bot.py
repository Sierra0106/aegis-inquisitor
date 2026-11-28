"""AegisInquisitor Impact & Discipline Report Bot.

Summarizes session discipline metrics (verified edits, stop-gate status, active rules)
from ${PLUGIN_DATA}/session_state.json so users and PRs can see the concrete impact
of running Antigravity with AegisInquisitor rules.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from post_tool_tracker import state_file_path
from stop_gate import evaluate_stop_gate


def build_impact_report(state_path: Path | None = None, mode: str = "warn") -> str:
    sp = state_path or state_file_path()
    state: Dict[str, Any] = {"mutated_files": [], "last_mutation_ts": 0.0, "last_verified_ts": 0.0}
    if sp.is_file():
        try:
            state.update(json.loads(sp.read_text(encoding="utf-8")))
        except Exception:
            pass

    gate = evaluate_stop_gate(state_path=sp, mode=mode)
    mutated = state.get("mutated_files") or []
    verified_after_edit = bool(gate.get("passed"))
    status_badge = "PASS (verified after last edit)" if verified_after_edit else f"WARN ({len(mutated)} file(s) need fresh verification)"

    lines = [
        "### AegisInquisitor Impact & Discipline Report",
        f"- **Verification Status:** {status_badge}",
        f"- **Files Mutated in Session:** {len(mutated)}",
        "- **Active Guardrails:** G1–G11 + AegisInquisitor V1–V6 + `stop_gate` (`warn` mode)",
    ]
    if mutated:
        lines.append("- **Tracked Files:** " + ", ".join(f"`{f}`" for f in mutated[:10]))
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate AegisInquisitor Impact Report")
    parser.add_argument("--state", type=Path, default=None, help="Optional path to session_state.json")
    parser.add_argument("--mode", default="warn", choices=["warn", "block"])
    args = parser.parse_args()
    print(build_impact_report(state_path=args.state, mode=args.mode))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
