---
name: review-plan
description: Pre-flight G1/G2/G9 plan review and 4-point pre-mortem audit (V1-V6) before any non-trivial code or architecture change. Use when reviewing plans, checking dependency behaviour, preventing self-approval, or auditing runtime failure modes before implementation.
---

# Review Plan Protocol

1. **Dependency & Behaviour Proof (G9):** Inspect every dependency's body and failure path; never verify by name alone. List `Dependency | What it actually does | OK/FAKE/MISSING/MISMATCH/UNIMPORTABLE | Evidence`.
2. **Existing-Feature Search:** Search both backend and frontend for existing solutions (`EXTENDING`, `REPLACING`, or `NONE FOUND`).
3. **Deterministic Impact (G2):** List every touched file, symbol, config key, DB table, and UI element with its callers.
4. **4-Point Pre-Mortem (G1):** Include `Failure Mode | Trigger | Detection | Prevention` plus AegisInquisitor `[V1, V2, V3, V4, V6]` checks.
5. **No Self-Approval:** End with `READY FOR REVIEW`, `READY FOR REVIEW (OPEN ISSUES: ...)`, `BLOCKED`, or `REJECTED`. Never output `APPROVED`.
