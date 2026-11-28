---
name: invariant-evolve
description: Self-healing invariant logger — extract root causes and mandatory defenses into .agents/invariants/ledger.md after edge cases, sandbox denials, or regressions. Use when capturing lessons learned so future agent runs do not repeat the same bug.
---

# Invariant Evolve

Whenever an unhandled edge case, sandbox boundary issue, or regression is resolved:
1. Extract the exact **Root Cause** (what failed and why).
2. State the **Mandatory Defense** (the structural invariant that prevents recurrence).
3. Append a dated entry to `.agents/invariants/ledger.md` in the workspace.
