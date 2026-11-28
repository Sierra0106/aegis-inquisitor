---
name: invariant-evolve
description: Self-healing invariant logger — append root causes and mandatory defenses to .agents/invariants/ledger.md after edge cases or regressions.
---

# Invariant Evolve

Whenever an unhandled edge case, sandbox boundary issue, or regression is resolved:
1. Extract the exact **Root Cause** (what failed and why).
2. State the **Mandatory Defense** (the structural invariant that prevents recurrence).
3. Append a dated entry to `.agents/invariants/ledger.md` in the workspace.
