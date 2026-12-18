# v45.1 GB1 — SHADOW-DEMO ENGINE (R52) — checkpoint

Phase: PHASE 3J.1 (v45.1) — PRODUCTION-READINESS LEAP
Owner words in force (message 2026-12-19, verbatim): AUTHORIZE SHADOW-DEMO ;
AUTHORIZE LIVE-READINESS PACKAGE ; TARGET 60-74% ; KEEP BAR ; CONTINUE ACCRUAL ;
GATE EVENTS AUTO ; DEMO READINESS ; DEPLOY REBUILD (owner).
Status: DELIVERED (engine + wiring + sandbox validation). Device REAL-DEMO
sustained record: PENDING_DEVICE_RUN (needs owner rebuild deploy, GB8).

## R52 contract (verbatim)

"SHADOW-DEMO never places real orders; simulated fills on real demo quotes;
rc=7; journal tamper-evident."

## Delivered

1. **Engine** `scripts/v45_shadow_engine.py` (device-runnable, /usr/bin/python3
   3.8.15 + numpy 1.19.5 compatible):
   - Quote sources, priority-labeled per record: (1) REAL broker demo M1 wires
     `data/forward/broker/wire/M1_<SYM>.csv` (SOURCE=BROKER_DEMO_M1) + median
     REAL demo spreads from `broker_spread_snapshots.jsonl` SYMBOLINFO
     (SOURCE=BROKER_DEMO_SPREAD); (2) REAL exchange M1 `data/forward/bars/`
     (SOURCE=EXCHANGE_M1; sandbox has crypto m1 only — FX/metals m1 exists only
     on device via the bridge); (3) synthetic (selftest only,
     SOURCE=SYNTHETIC_MOCK). Missing spread -> documented per-class default
     (label MODEL_DEFAULT_SPREAD). No source is ever mixed into a REAL record
     silently.
   - Conservative fill model: next-bar entry at ask/bid = mid +/- spread/2 +/-
     slip (slip = max(0.25*spread, 0.0001*mid)); SL from the engine's own
     risk_ret; family exits (be1r_t -> 1R TP + breakeven move + 20-bar trailing
     stop; R2/R3/R4/R5 -> fixed TP; unknown -> 1R TP, label MODEL_DEFAULT_EXIT);
     same-bar SL/TP conflict -> SL first; MAX_HOLD 480 bars; END_OF_DATA close
     labeled. Commission 0.00002 notional/side; swap not modeled (holds <1d so
     far; disclosed).
   - Risk manager (mirrors executor LIMITS + GB2 sizing plan): risk_frac 0.0025,
     max_concurrent_symbols 3, max_entries_per_utc_day 7, consecutive-loss
     pause = ONE-SHOT 240-min cooldown (a permanent block would deadlock a
     recompute-only engine; documented), kill_switch_dd_pct 15.0 -> HALT blocks
     NEW entries (open positions still walk out; no silent flatten).
   - Tamper-evident journal `data/forward/shadow/shadow_journal.jsonl`:
     append-only, per-line sha256(prev+body) chain, genesis prev = 64 zeros;
     `--verify-journal` recomputes (exit 5 on corruption).
   - Outputs: shadow_track_record.json, shadow_pnl_curve.csv, shadow_summary.json
     (dashboard input). Track record rebuilt from journal EXITs (single source
     of truth); idempotent re-runs via journal replay (duplicate inbox lines are
     no-ops).
2. **R52 locks (structural, grep-able):** no order code path in the engine
   (test asserts absence of order_send/OrderSend/place_order/create_order/buy(/sell();
   env `ATS_ALLOW_REAL_ORDERS` set -> exit 7 at import; any `--place-orders`/
   `--live`/`--real` argument -> exit 7; `forward_demo_trades` counter NEVER
   touched (executor owns counters; shadow writes only under data/forward/shadow/).
3. **Signal feed (executor patch, fail-open):** `v14_executor.py` emits one
   `signals_inbox.jsonl` line per counted forward trade (dedup key
   `scenario|ts_in|side`, `emitted.json` ledger, cap 200k keys). The call is
   wrapped in try/except -> a shadow failure can never block the counted
   pipeline; counters untouched (log line labels it "uncounted, R52").
4. **Pipeline wiring** `scripts/pipeline_loop.sh`: new supervised child
   `shadow` (5-min loop, own log). **Pusher whitelist**: all seven shadow
   artifacts + validation dir committed every 5 min by the device pusher.

## Validation evidence (sandbox, honest labels)

- `python3 scripts/v45_shadow_engine.py --selftest` -> **SELFTEST PASS**:
  80 synthetic signals -> 80 simulated fills (n=80, wr 0.5625, PF 1.628,
  chain 240 lines verified); idempotent re-run n unchanged; deliberate
  journal tamper -> verify FAILS (detection proven); rc=0.
- Sandbox MOCK validation (committed at `data/forward/shadow/validation/`,
  label MOCK_SANDBOX_VALIDATION): SYNTHETIC signals (seed 20261219, labeled
  MOCK_SANDBOX) over REAL committed exchange M1 bars (bnc_* crypto;
  EXCHANGE_M1): 72 signals seen, 31 simulated fills (SL 20 / TP 10 / TRAIL 1),
  risk manager exercised live: DAILY_CAP 21 skips, LOSS_PAUSE 12,
  MAX_CONCURRENT 8; equity 3000.00 -> 2978.69, max DD 0.71%; journal chain
  verified. The negative expectancy is EXPECTED — random synthetic signals
  validate the ENGINE (fills, costs, risk, journal), not an edge; the README
  in the validation dir states this verbatim.
- Criteria check ("run sustained (>=24h or >=50 signals)"): the validation run
  processed **72 signals (>=50)** across the full committed m1 window
  (2026-12-12..16). The >=24h REAL-DEMO sustained run is device-side
  (PENDING_DEVICE_RUN, GB8 deploy) — honesty: NOT claimed here.
- Tests: tests/test_v45_shadow.py — 13/13 PASS (chain, tamper, seq-break,
  entry spread/slip math, SL-first conflict, TP hit, daily cap, loss-pause
  resume, rc=7 env guard, rc=7 arg guard, no-order-code scan, executor emit
  dedup/shape, selftest determinism).

## UNTESTED (labeled, honesty)

- Device path with REAL broker demo quotes (bridge wire M1 + SYMBOLINFO
  spreads on FX/metals) — authored, wired, but NOT yet executed on device;
  status PENDING_DEVICE_RUN until owner deploy (GB8) + first device cycle.
- Sustained >=24h device run — not yet run (sandbox cannot sustain wall-clock;
  not fabricated).

## Device runbook (after GB8 rebuild deploy)

1. Verify bridge alive: `data/forward/broker/bridge_alive_evidence.json` fresh.
2. Pipeline supervisor auto-starts the `shadow` child (5-min).
3. Executor starts appending `FORWARD_SIGNAL` lines to signals_inbox.jsonl
   (fail-open; dedup).
4. After >=24h or >=50 FORWARD_SIGNAL fills: inspect
   `shadow_track_record.json` (mode SHADOW_DEMO, quotes_label
   BROKER_DEMO_M1/EXCHANGE_M1 per record) and `shadow_pnl_curve.csv`; pusher
   commits them to GitHub; §T report to owner.
5. Tamper check any time: `python3 scripts/v45_shadow_engine.py --verify-journal`.

## Honesty boundaries

- No orders anywhere (R1/R52); pass-set=0 unchanged; forward_demo_trades stays 0.
- Shadow namespace is NEVER summed with forward counters or the historical
  8,125,655 replays (never_summed).
- No bar lowered; no auto-promotion (R25); promotion pipeline untouched.
