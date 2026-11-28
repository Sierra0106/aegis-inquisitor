---
name: blast-radius-audit
description: Inspect AST/grep caller signatures and cross-module dependencies (V3) before editing shared or high-in-degree modules. Use when refactoring shared helpers, changing function signatures, or assessing change blast radius.
---

# Blast Radius Audit (V3)

1. Run `rg -n` or code-graph queries to find all callers, consumers, and test mocks of any symbol you plan to modify.
2. Verify argument signatures, return shapes, and exception contracts across every caller before editing.
3. Keep refactors local to the approved scope (G11) and list all modified files in `Files changed`.
