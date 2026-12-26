# PHASE 6A-FULL (v54.1) — MISSION GA CHECKPOINT (GA0-GA6, R211)
Generated: 2026-12-26T16:30Z. Module: `scripts/v541_guardrails.py` (paper-first,
no order path). Pins: `tests/test_v541_guardrails.py`.

## GA0 WebSocket low-latency (optional upgrade) — MEASURED (live probe)
- Tool: `scripts/v541_ga0_ws_latency.py`; evidence
  `data/forward/reports/v541_ga0_ws_latency.json` (utc 2026-12-26T16:26:09Z).
- Binance public: WS kline_1m latency(arrival - event E): **p50 31.8ms / p95 32.0ms**
  (n=7 over 12s). REST /api/v3/klines x10: **p50 82.5ms / p95 88.1ms**.
- WS ~2.6x lower latency. Recommendation recorded: adopt WS for crypto feed when
  device returns, REST kept as fallback. Adoption stays OPTIONAL — REST pipeline
  remains canonical until owner words (no gate change).

## GA1 pip/percentage normalization — COMPLETE (tested)
- `pip_size()/normalize_move()`: FX 0.0001 (JPY 0.01), metals 0.01, crypto bps_pct
  (no pips — raises, tested); 0.0015 EURUSD => 15.0 pips; $50 on $100k BTC => 5 bps.
  Unknown symbol rejected.

## GA2 independent risk manager (pre-order) — COMPLETE (tested)
- `RiskManager.pre_order()`: PASS/BLOCK — duplicate order-id idempotency, size
  bounds (max_size 1.0), fat-finger price deviation vs reference (>1%), per-trade
  risk cap (1%), portfolio heat cap (3%), max open (3), daily-loss halt (5%).
  BLOCK is final for that order; verdicts recorded with ts. Independence: limits
  frozen at init; strategy layer cannot mutate (tested: duplicate id, fat finger,
  heat cap, daily halt, size+risk caps, verdict recording).

## GA3 kill-switch drills — COMPLETE (tested)
- `kill_switch_evaluate()`: daily-loss (5%), stale-feed (lag>120s), duplicate-order
  stream => HALT + flatten_positions recommendation; exit/flatten NEVER blocked by
  day limits (out path always open, tested). Drill = trigger per leg asserted.

## GA4 crypto outage-check + slippage buffers — COMPLETE (tested)
- `outage_check()`: lag>max => outage => halt-new-entries + spread guard (tested).
- `slippage_buffer()`: FX 5bps-ish 0.00005, METAL 0.0003, CRYPTO 0.001 (tested
  ordering + exact values). Uptime/DR: carried TB1 runbook (Restart-only, never
  Redeploy per R91/R92).

## GA5 API trade-only + withdrawals-disabled + IP-whitelist + sshd key-only — COMPLETE (tested)
- `validate_exchange_api_config()`: trade_only + withdrawals_disabled +
  ip_whitelist(+nonempty) — any missing => config REJECTED (fail-closed, tested).
- `validate_sshd_config()`: password_auth_disabled + key_auth_only +
  root_login restricted — fail-closed (tested). Device-side application runs at
  takeover (v52 PA3 sshd stopasgroup + key-only carried).

## GA6 paper-first rc=7 — VERIFIED
- `assert_no_order_path()` (inspected in tests: no send/place/submit/post order
  functions in module); full canonical suite re-run rc=0; demo/live remain LOCKED;
  no orders while FX closed; no scheduled tasks (R97).

## Mission verdict
GA0 MEASURED (live evidence); GA1-GA6 COMPLETE sandbox-side (all pins passing).
Device-side enforcement wiring is part of TB3 supervision at takeover.
