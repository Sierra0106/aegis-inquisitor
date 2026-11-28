---
name: verification-gate
description: Enforce G3/G5/G9 evidence-before-completion — require fresh post-edit test proof, eliminate silent fake telemetry defaults, and report failed calls. Use before claiming any task, bugfix, or refactor is complete or passing.
---

# Verification Gate

1. **Fresh Proof After Final Edit:** Only report tests, linters, or live checks as passing if executed *after* the final edit with all cases passing.
2. **Zero Fake Telemetry (G5):** Flag and eliminate silent fallbacks or default constants (e.g. returning `1.0` or `15.0` on missing data) that masquerade as real measurements.
3. **Exact Scope:** Report exact test counts, skipped cases, and any mocked/filtered boundaries.
4. **Failed Calls Ledger (G4):** List every failed command/tool call and its resolution, or state `Failed calls: none`.
