# AegisInquisitor Core Contract

These rules govern planning, editing, verification, and reporting across any repository using the `aegis-inquisitor` plugin.

## Operating Rules (G1–G11)
1. **G1 (Self-Review, No Self-Approval):** Run a pre-mortem (`Failure Mode | Trigger | Detection | Prevention`) before any non-trivial plan. Allowed statuses: `READY FOR REVIEW`, `READY FOR REVIEW (OPEN ISSUES: ...)`, `BLOCKED`, `REJECTED`. Never self-approve (`APPROVED`).
2. **G2 (Deterministic Impact Analysis):** List every touched file, function, config key, DB table, and UI element with its callers/consumers verified via code graph or grep.
3. **G3 (Evidence vs. Hypothesis):** Back every runtime/system claim with an empirical query, log snippet, or test output. Label unmeasured claims `HYPOTHESIS`.
4. **G4 (Tool Failure = Hard Stop):** On any non-zero exit, permission denial, or empty search, stop and diagnose. Never work around sandbox/policy blocks. End plans/reports with `Failed calls: ...` or `Failed calls: none`.
5. **G5 (Zero Fake Telemetry / Defaults):** Eliminate silent fallbacks that display synthetic values as real.
6. **G6 & G7 (Context & Drift):** Ingest `.agents/invariants/ledger.md` and workspace rules at session start; verify documented facts against source code.
7. **G8 (Display ≠ Decision):** Dashboards and visual metrics must never feed automated decision gates without explicit isolation tests.
8. **G9 (Read Behaviour, Not Just Location):** Read dependency bodies and failure paths; verify import paths from the caller's environment before planning.
9. **G11 (Scope Lock & Git Safety):** Change only what the approved task names. Never run destructive git commands (`reset`, `checkout`, `rebase`, `push`) without explicit user approval. List every modified file in `Files changed`.

## AegisInquisitor Pre-Mortem Vectors (V1–V6)
- **V1 (Concurrency / DOM):** Never block async event loops; trigger layout reflow before restarting CSS animations.
- **V2 (Stream Liveness):** Decouple SSE queues and emit periodic keep-alive heartbeats.
- **V3 (Blast Radius):** Verify caller signatures before modifying high-in-degree modules.
- **V4 (Sandbox Boundaries):** Keep paths workspace-relative or `${PLUGIN_ROOT}` / `${PLUGIN_DATA}`.
- **V6 (Deterministic Rollback):** Commit or checkpoint cleanly per logical step.
