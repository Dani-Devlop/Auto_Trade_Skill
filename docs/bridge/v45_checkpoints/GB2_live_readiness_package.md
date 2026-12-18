# v45.1 GB2 — LIVE-READINESS PACKAGE (R53 BUILD-ONLY) — checkpoint

Owner word (verbatim, message 2026-12-19): "AUTHORIZE LIVE-READINESS PACKAGE".
R53 (verbatim): "LIVE-READINESS package BUILD-ONLY locked; enables nothing
without owner words."
Status: DELIVERED (package + scripts + tests + wiring). Device fire-drill and
first device reconcile cycle: PENDING_DEVICE_RUN (GB8 deploy).

## Delivered

**Package docs** (`docs/live_readiness/`, BUILD-ONLY stated in every file):
- `00_README.md` — index, what the package IS / is NOT (not an activation
  switch; pass-set=0; no demo/live order ever placed, R1/R25).
- `01_capital_allocation.md` — fixed-fractional sizing: demo/shadow rung
  0.25%/trade (simulation choice; pre-registered forward 0.10% rung UNCHANGED,
  R10/R16); DEMO_EQUITY 3000.0 traced to the committed broker ACCOUNT snapshot
  (balance 3000.0, MetaQuotes-Demo); escalation ladder bound to owner words
  (CONNECT MT5 -> CONNECT LIVE -> AUTONOMOUS LIVE, pass-set>0 gate, R11/R25).
- `02_limits.md` — per-trade/daily/weekly limits mirrored in code constants
  (0.25%, 3 concurrent symbols, 7 entries/day, loss-pause, kill DD 15%,
  MAX_HOLD 480 bars) + soft weekly -6R stop + breach behavior (SKIP/HALT
  journal events; all skip reasons observed firing in the GB1 validation).
- `03_kill_switch.md` — kill design: trigger FILE (works with all daemons
  dead), three triggers (MANUAL KILL file; SHADOW_DD >=15%; FWD_DD any counted
  DD-track cell n>=30 DD>15% — mirrors v39.1 P1 declaration, R50 live-cross
  only), fire drill runbook.
- `04_reconciliation.md` — daily ledger cross-check design + known-benign
  transient mismatch semantics (never repairs; root-cause via GitHub only, R2).
- `05_compliance_audit.md` — audit trail: git history (never rewritten),
  prereg SHAs asserted by tests, hash-chained journals, counters discipline
  (recompute-only; never_summed), secrets hygiene (S8 scrubbing; .env 600
  gitignored; 1,639-file secret scans).
- `06_disaster_recovery.md` — failure-class table (daemon crash, SSH loss,
  container loss, corrupt state, secrets compromise, bridge dead) with the two
  recovery primitives (KEEP volume + GitHub-at-boot; recompute-only executor);
  RTO <= 10 min documented rollback.
- `07_monitoring_alerting.md` — two-layer supervision, liveness artifacts table
  with freshness expectations, §T contract + v45.1 additions, alert taxonomy.
- `08_owner_runbooks.md` — RB-1 rebuild deploy; RB-2 demo enable (INERT until
  pass-set>0; switch LOCKED rc=7); RB-3 kill now (echo > KILL); RB-4 clear
  (owner words recorded verbatim); RB-5 daily 5-min operator check; RB-6
  ROTATE NOW; RB-7 STOP CAMPAIGN.

**Code**:
- `scripts/v45_kill_switch.py` — trigger evaluator (pure function, testable)
  + state writer + scrubbed TG alert (non-blocking) + --status/--clear; rc=7
  guards; no order path (test-scanned).
- `scripts/v45_reconcile.py` — read-only 4-ledger cross-check (shadow journal
  chain + record; counters vs cells last-row sums; broker ACCOUNT snapshot;
  journal integrity) -> reports/v45_reconcile.json; mismatch = exit 1 + TG.
- **Executor consumption patch** (`v14_executor.py`): kill_switch_state.json
  active=true -> cycle HALTS BEFORE trade computation (verbatim log line);
  missing/corrupt file = normal run; counted state untouched (recompute-only).
- **Pipeline wiring** (`pipeline_loop.sh`): kill_switch child (5-min) +
  reconcile child (6h).

## Evidence

- Tests: tests/test_v45_readiness.py — 15/15 PASS (manual/shadow-DD/fwd-DD
  triggers incl. n>=30 gate and below-threshold negatives, state round-trip,
  executor halt via subprocess with the verbatim halt line asserted, reconcile
  match/mismatch/missing/broker paths, rc=7 env, no-order-code scans).
  Combined GB1+GB2: 28/28 PASS.
- Sandbox reconcile dry-run against the committed repo state: shadow journal
  chain OK; counters-vs-cells check computes from committed artifacts
  (counters.json generated_utc 2026-12-18T10:29:30Z device report).

## UNTESTED (labeled)

- Device fire drill (KILL file -> alert -> executor halt -> clear) and first
  device reconcile cycle — wired, not yet run on device (GB8 deploy first).
- Broker-demo-backed reconcile values — broker store is a device artifact;
  sandbox sees the committed snapshot samples only.

## Honesty boundaries

- Enables nothing (R53): no switch flipped, no orders, pass-set=0 unchanged,
  forward_demo_trades stays 0, prereg/SHAs/counters untouched, R50 boundary
  respected (FWD_DD fires only on the live cross).
