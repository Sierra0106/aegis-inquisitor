---
name: highstakes-trading
description: Optional G10 Open-Position Safety and Display-vs-Decision firewall (G8) for algorithmic trading, broker adapters, and risk-gate repositories. Use when editing exit paths, halts, locks, or dashboards in live financial systems.
---

# Highstakes Trading Safety (G8 & G10)

1. **Open-Position Safety (G10):** Any new or modified failure path (`halt`, `SystemExit`, exception, lock release, restart, key migration) MUST include an Open-Position Safety table (`Failure path | Who manages open LIVE exit? | Is the trade still recorded? | Evidence`).
2. **Default Safe Behaviour:** On any fault while a LIVE position is open, block NEW entries, keep managing/exiting the open position, keep recording, and alert; halt only when flat.
3. **Display ≠ Decision Firewall (G8):** Visual dashboards and analytics must never feed trading gates, sizing engines, or strategy selection without an explicit isolation test.
