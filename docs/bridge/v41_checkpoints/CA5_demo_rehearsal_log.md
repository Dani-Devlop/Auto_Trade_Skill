# v41.1 CA5 — DEMO-PATH PROVEN: end-to-end LOCKED rehearsal log (checkpoint)

- Owner word: **DEMO-PATH PROVEN** (v41.1). Mission: bridge v1 + order module + risk + kill-switch + journal end-to-end LOCKED rehearsal (mock) signal→risk→order→journal→halt; commit log; rc=7.
- Script: `scripts/v41_ca5_demo_rehearsal.py`; artifact: `data/battery/v41_ca5_demo_rehearsal.json`. ALL MOCK (no sockets, no MT5, no orders). Exit code of the rehearsal script: 0.

## Components rehearsed (the CURRENT stack, not a toy)

| stage | component | source |
|---|---|---|
| signal | T-001 cell metadata event (mock; cell UNBOUND — no live signal claimed) | v41.1 CA1 |
| risk/order gate | `v28_demo_ops.OrderGate` — rc=7 LOCK while pass_set=0 | v28 demo ops (LOCKED) |
| order bridge | `mt5_bridge_v1.MT5BridgeV1` — paper backend: idempotent ledger, spread-shock, stale-quote, daily-cap, loss-pause, heartbeat, R19 shutdown | v37 AC5 (production-ready) |
| kill-switch/journal | `v28_demo_ops.KillSwitchHarness` — halt+flatten-all, seq+prev-hash tamper-evident journal | v28 |

## Cases (5/5 PASS)

1. **R1_signal_ingest PASS** — signal event built from the enqueued T-001 cell metadata.
2. **R2_order_gate_LOCKED_rc7 PASS** — `OrderGate(pass_set=0).check()` → **rc=7**, reason cites pass_set — the LOCKED invariant (R1/R16/R26).
3. **R3_bridge_zero_orders_under_lock PASS** — with the real gate state (pass_set=0), **`bridge.place_order` invocations = 0** (structural skip, counted via a subclass); R19 `graceful_shutdown` verified to `sys.exit(0)`.
4. **R4_paper_pipeline_mechanics_rehearsal_only PASS** — rehearsal-only gate simulation (explicitly flagged in-code as local to this run) exercising the paper backend: FILL → **idempotent dedupe returns the ORIGINAL record** → 3 consecutive losses → `ABORT_LOSS_PAUSE` → recovery result clears pause → spread 1.10 vs baseline 0.09 → `ABORT_SPREAD_SHOCK` → 300s-old quote → `ABORT_STALE_QUOTE` → 8th order of the day → `ABORT_DAILY_CAP` (cap=7) → shutdown → post-shutdown order `REJECTED`.
5. **R5_journal_and_halt PASS** — kill-switch halt + flatten-all (2 mock positions) + hash-chained journal **verify PASS**; deliberate tamper (event byte flipped) → **verify FAIL** (tamper-evidence proven both ways).

## Verdict

The demo path is PROVEN end-to-end in mock: signal → risk gate → order bridge (guards + idempotency) → journal → halt. With pass_set=0 (the real, current state) NOTHING can reach the bridge — rc=7 class behavior at the gate; the bridge mechanics that WILL carry demo orders after owner words CONNECT MT5 all behave (fills, dedupe, guards, caps, shutdown). No orders were placed; no secrets touched; rehearsal artifacts committed.
