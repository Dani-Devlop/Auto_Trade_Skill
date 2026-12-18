# v45.1 GB2 — LIVE-READINESS PACKAGE (R53, BUILD-ONLY LOCKED)

Owner word (verbatim, message 2026-12-19): "AUTHORIZE LIVE-READINESS PACKAGE".
R53 (verbatim): "LIVE-READINESS package BUILD-ONLY locked; enables nothing
without owner words."

## What this package IS

The complete, testable operating specification for running the campaign on a
REAL broker demo account, and — only after a promotion event plus explicit
owner words (CONNECT MT5 -> CONNECT LIVE -> AUTONOMOUS LIVE, each gated by
pass-set>0 and R11 demo-before-live) — on a live account. Every component is
committed code or documentation; NOTHING in this package self-enables. The
executor consumes the kill-switch trigger file only when it exists; the sizing
plan applies only when the owner activates demo execution; the runbooks are
instructions, not automation.

## What this package is NOT

- Not an activation switch. pass-set=0 as of 2026-12-19; forward_demo_trades=0;
  no real or demo order has ever been placed by this project (R1).
- Not a promotion. R25: promotion never happens automatically; dossier +
  owner word required.

## Components (index)

| File | Component | Committed artifact |
| --- | --- | --- |
| 01_capital_allocation.md | sizing + equity plan | constants + rationale |
| 02_limits.md | per-trade / daily / weekly limits | constants mirroring executor LIMITS |
| 03_kill_switch.md | kill design | scripts/v45_kill_switch.py + executor patch |
| 04_reconciliation.md | daily ledger cross-check | scripts/v45_reconcile.py |
| 05_compliance_audit.md | audit trail | hash-chained journals + prereg SHAs + git trail |
| 06_disaster_recovery.md | DR + rollback | deploy/REBUILD_RUNBOOK_v44.md + deploy/rollback.md |
| 07_monitoring_alerting.md | monitoring | heartbeat + supervisor + §T alerts |
| 08_owner_runbooks.md | owner procedures | step-by-step runbooks |

## Test coverage

tests/test_v45_readiness.py — trigger evaluation (manual file, shadow DD,
forward DD at n>=30), state write/clear round-trip, reconcile ledger checks
(match and mismatch paths), rc=7 locks. All PASS (see GB7 integrity run).

## Honest status

BUILD-ONLY. The package has been exercised in the sandbox against synthetic
and committed artifacts; the device run (kill-switch fire drill + reconcile
cycle) executes after the GB8 rebuild deploy; until then device-side execution
is PENDING_DEVICE_RUN and is never claimed as done.
