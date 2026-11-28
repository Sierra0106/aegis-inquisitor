# AegisInquisitor

A portable **Google Antigravity** reliability plugin combining:
- **G1–G11 Engineering Discipline** (no self-approval, deterministic impact analysis, zero fake telemetry, scope lock, git safety)
- **AegisInquisitor Pre-Mortem (`V1–V6`)** + self-healing invariant ledger
- **Modular Agent Skills** (`review-plan`, `verification-gate`, `blast-radius-audit`, `invariant-evolve`, plus optional `highstakes-trading`)
- **Mechanical Lifecycle Hooks (`warn` mode by default)** using `${PLUGIN_ROOT}` and `${PLUGIN_DATA}`

## Installation

### Full Antigravity Plugin
```bash
agy plugin install https://github.com/<your-handle>/aegis-inquisitor.git
agy plugin validate .
```

### Skills Only
```bash
npx skills add <your-handle>/aegis-inquisitor --agent antigravity --yes
```

## Hook Enforcement Mode
`stop_gate.py` defaults to **`warn`** mode (`AEGIS_STOP_GATE_MODE=warn`): if files were mutated after the last recorded test/validator run, it prints a clear warning without blocking your session. Set `AEGIS_STOP_GATE_MODE=block` when you want strict enforcement.
