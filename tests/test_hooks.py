"""Unit tests for AegisInquisitor pre_tool_guard, post_tool_tracker, and warn-mode stop_gate."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import post_tool_tracker
import pre_tool_guard
import stop_gate


def test_pre_tool_guard_warns_on_destructive_git():
    res_warn = pre_tool_guard.evaluate_pre_tool(
        {"tool_name": "run_command", "tool_input": {"CommandLine": "git reset --hard HEAD"}},
        mode="warn",
    )
    assert res_warn["allow"] is True
    assert "git-safety warning" in res_warn["warning"]

    res_block = pre_tool_guard.evaluate_pre_tool(
        {"tool_name": "run_command", "tool_input": {"CommandLine": "git push origin main"}},
        mode="block",
    )
    assert res_block["allow"] is False


def test_stop_gate_warn_mode_and_verification_flow(tmp_path: Path):
    sp = tmp_path / "session_state.json"

    # 1. File mutated -> stop_gate warns in warn mode (exit_code 0) and blocks in block mode (exit_code 2)
    post_tool_tracker.record_post_tool(
        {"tool_name": "edit_file", "tool_input": {"Path": "src/app.py"}},
        state_path=sp,
    )
    res_warn = stop_gate.evaluate_stop_gate(state_path=sp, mode="warn")
    assert res_warn["passed"] is False
    assert res_warn["exit_code"] == 0
    assert "WARN:" in res_warn["warning"]

    res_block = stop_gate.evaluate_stop_gate(state_path=sp, mode="block")
    assert res_block["exit_code"] == 2

    # 2. Passing test run recorded after mutation -> stop_gate passes
    time.sleep(0.01)
    post_tool_tracker.record_post_tool(
        {"tool_name": "run_command", "tool_input": {"CommandLine": "pytest -q tests/"}, "exit_code": 0},
        state_path=sp,
    )
    res_ok = stop_gate.evaluate_stop_gate(state_path=sp, mode="warn")
    assert res_ok["passed"] is True
    assert res_ok["exit_code"] == 0
    assert res_ok["warning"] == ""


def test_plugin_manifest_and_hooks_json_valid():
    root = Path(__file__).resolve().parent.parent
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    hooks = json.loads((root / "hooks.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "aegis-inquisitor"
    assert "Stop" in hooks["hooks"]
    for sk in manifest["skills"]:
        assert (root / sk / "SKILL.md").read_text(encoding="utf-8").startswith("---")
