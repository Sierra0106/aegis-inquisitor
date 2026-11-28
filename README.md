<p align="center">
  <img src="assets/logo.svg?v=2" alt="AegisInquisitor Logo" width="120" height="120" />
</p>

<h1 align="center">AegisInquisitor</h1>

<p align="center">
  <strong>Portable Google Antigravity reliability plugin: G1–G11 engineering rules, AegisInquisitor pre-mortem audits (V1–V6), modular Agent Skills, and warn-mode verification hooks.</strong>
</p>

<p align="center">
  <a href="https://github.com/Sierra0106/aegis-inquisitor/actions/workflows/validate-plugin.yml"><img src="https://github.com/Sierra0106/aegis-inquisitor/actions/workflows/validate-plugin.yml/badge.svg" alt="Validate Plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2563EB.svg?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/stop--gate-warn%20mode-F59E0B.svg?style=flat-square" alt="Stop Gate: Warn Mode" />
</p>

---

## Why AegisInquisitor?

AI coding agents often fail in predictable process ways: editing unread files, inventing fallback values, reporting stale test runs as green, or drifting outside the requested scope.

**AegisInquisitor** packages battle-tested engineering discipline into a single portable **Antigravity Plugin** without requiring heavy lockouts:
- **Lean `AGENTS.md` + On-Demand Skills** so your customization token budget stays small and never truncates.
- **Warn-mode lifecycle hooks** (`pre_tool_guard.py`, `post_tool_tracker.py`, `stop_gate.py`) using `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` — zero hardcoded paths.
- **Opt-in high-stakes domain safety** (`skills/highstakes-trading`) separated from general software-engineering defaults.

---

## Installation

### Option 1: Full Antigravity Plugin (Rules + Skills + Hooks)
```bash
agy plugin install https://github.com/Sierra0106/aegis-inquisitor.git
agy plugin validate .
```

### Option 2: Skills Only (Lightweight)
```bash
npx skills add Sierra0106/aegis-inquisitor --agent antigravity --yes
```

---

## What's Inside

### 1. Core Operating Rules (`rules/AGENTS.md`)
| Rule | Summary |
| :--- | :--- |
| **G1** | **Self-Review, No Self-Approval** — 4-point pre-mortem (`Failure Mode / Trigger / Detection / Prevention`); never output `APPROVED` for your own work. |
| **G2** | **Deterministic Impact Analysis** — List every touched file, symbol, config key, DB table, and UI element with verified callers. |
| **G3** | **Evidence vs. Hypothesis** — Back runtime claims with empirical queries, logs, or test outputs; mark guesses `HYPOTHESIS`. |
| **G4** | **Tool Failure = Hard Stop** — Stop and diagnose on non-zero exits or policy blocks; never bypass sandboxes; report `Failed calls`. |
| **G5** | **Zero Fake Telemetry** — Never return silent synthetic defaults (e.g. `1.0` / `15.0`) as real measurements. |
| **G6–G7** | **Context & Drift Check** — Load workspace invariants at start and verify docs against live source code. |
| **G8** | **Display ≠ Decision** — Keep analytics/dashboards isolated from automated decision gates unless explicitly tested. |
| **G9** | **Read Behaviour, Not Just Location** — Inspect dependency bodies, failure paths, and caller import resolution. |
| **G11** | **Scope Lock & Git Safety** — Edit only approved targets; never run destructive git commands without explicit approval. |

### 2. AegisInquisitor Pre-Mortem Vectors (`V1–V6`)
- **V1:** Concurrency & DOM lifecycle safety (non-blocking async loops, layout reflow before CSS animation restarts)
- **V2:** Stream liveness (decoupled SSE queues + keep-alive heartbeats)
- **V3:** Blast radius & caller-signature verification before modifying shared modules
- **V4:** Sandbox boundaries (workspace-relative / `${PLUGIN_ROOT}` paths only)
- **V6:** Deterministic rollback & clean per-step commits

### 3. Modular Skills (`skills/*/SKILL.md`)
- `review-plan` — Pre-flight G1/G2/G9 plan review & pre-mortem
- `verification-gate` — Fresh post-edit proof & zero-fake-telemetry check
- `blast-radius-audit` — Caller signature & AST impact checks
- `invariant-evolve` — Append root causes & defenses to `.agents/invariants/ledger.md`
- `highstakes-trading` *(optional)* — G10 Open-Position Safety & G8 firewall for live trading repos

### 4. Lifecycle Hooks (`hooks.json`)
`stop_gate.py` runs in **`warn` mode by default** (`AEGIS_STOP_GATE_MODE=warn`):
- `PreToolUse` (`pre_tool_guard.py`) — Warns on destructive git commands (`reset --hard`, `push`, `rebase`).
- `PostToolUse` (`post_tool_tracker.py`) — Records mutated files and passing test/validator runs in `${PLUGIN_DATA}`.
- `Stop` (`stop_gate.py`) — Emits a clear warning if files were modified after the last passing test run. Set `AEGIS_STOP_GATE_MODE=block` for strict exit-code-2 enforcement.
- **Impact Bot (`scripts/aegis_report_bot.py`)** — Generates a Markdown discipline scorecard (`python3 scripts/aegis_report_bot.py`) showing mutated files and post-edit verification status.

---

## Local Development & Tests
```bash
pytest -q tests/
```

## License
[MIT](LICENSE)
