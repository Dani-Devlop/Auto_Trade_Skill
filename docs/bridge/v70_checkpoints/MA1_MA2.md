# v70 MA1 + MA2 — DISPATCHER-ACTIVE + 16H LONG WATCH (2026-12-30)

Owner words honored: DISPATCHER-ACTIVE, AUTONOMOUS_DEMO (paper), TINY-SIZE-ACK,
KEEP-PAPER-ARMED, COST-FLOOR, LONG-WATCH. No re-lock performed. LIVE rc=7
verified separate and UNCHANGED (no CONNECT LIVE ever given).

## MA1 — dispatcher built, deployed, ARMED

- `scripts/v70_dispatcher.py` (device `/root/ats/scripts/`, compiled OK):
  consumes `signals_inbox.jsonl` FORWARD_SIGNAL lines via byte cursor;
  layered gates G0-G9 (see module docstring for the full table):
  G0 rc=7 adversarial refusal; G1 exact-DEMO account check before every send;
  G2 lots <= 0.01; G3 klass allowlist (34 klasses from 53 REPAIRED ledger
  entries + 4 P7 pass_set cells, sha256-pinned to
  `data/universe/universe_ledger_v68.jsonl`); G3b EA symbol gate
  (InpAllowSyms = USDJPY,XAUUSD,XAGUSD — EA source truth); G4 idempotent keys;
  G5 completed-bar + stale-skip (never chases, never re-stamps); G6 daily-loss
  breaker 3% / daily cap 5 / max concurrent 3; G7 R252 cost-floor in price
  space (sl_dist >= 2*cost AND cell exp_R >= 2*cost_R, live SYMBOLINFO spread);
  G8 entry-quality DEMO >= 0.45 via v68 scorer (weights disclosed; M1-bridge
  resampled inputs; d1_bias neutral when span < 2d — disclosed approximation);
  G9 fat-finger sl/tp bounds + tiny-risk ack risk_usd <= 0.5% day-start equity.
- `data/universe/v70_paper_allowlist.json` committed (provenance + sha).
- Pins: `tests/test_v70_dispatcher.py` — 17 tests (rc7, demo fail-closed,
  lots cap, stale/future, cost-floor struct+edge, risk-USD JPY conversion,
  entry-quality thresholds/weights/bounds, resample, d1-bias, adx seed,
  allowlist provenance vs ledger sha, pipeline stale->dup idempotency,
  pipeline ORDER_PLACED end-to-end on mock bridges (lots 0.01, tp=3xSL),
  EA-symbol gate, cost-floor block, allowlist block).
- **Full suite: 935 passed / 0 failed** (918 carried + 17 new) in 282s.
- Adversarial re-proof on device: `ATS_ALLOW_REAL_ORDERS=1 python3
  v70_dispatcher.py --once` -> stderr "FATAL rc=7 ... LIVE locked" exit code 7
  (verified via escaped-$? probe; earlier 0 readings were a local-shell
  expansion artifact of the SSH probe harness, not device behavior).
- First cursor sweep: 207 backlog signals, ALL `not_allowlisted` (V10-track_a
  scenarios incl. V10-017853 thin-n20 — none in REPAIRED set). Honest: backlog
  resolved as skipped, zero orders fabricated. fwd_demo remains 0.

## MA2 — LONG-WATCH armed

- `scripts/v70_watch.py` nohup on device (log
  `/root/forward_state/logs/v70_watch.log`): start 2026-12-30T10:28:39Z,
  deadline 2026-12-31T02:28:39Z (16h), self-terminating, buckets dir
  `/root/forward_state/v70_watch/buckets/` (15-min checkpoints), hourly TG
  digest (batching disclosed: 4 buckets/digest), per-fill + per-failure TG
  immediate via queue flush, dispatcher run once/min in subprocess isolation,
  crash-safe restart from decisions.jsonl counters.
- On valid signal -> ONE 0.01 demo order via 15558 (EA InpMaxOpen=1 upper
  bound; dispatcher concurrent cap 3 is stricter-binding only pre-EA).
- TG start message sent; bucket_0000 written.

## Truth deltas disclosed

- SSH endpoint drift handled: reseau.proxy.rlwy.net:36034 (v70 spec).
- Device audit plane still behind repo plane (seq147 vs 158) — carried from
  MA0, will rebase before any device-side append.
- Local `$?` expansion artifact in SSH probes disclosed above (probe-harness
  bug, NOT a device/gate bug; device gates verified correct).

No orders placed yet (no fresh allowlisted signal). fwd_demo 0.
Cycle continues (MB..ML).
