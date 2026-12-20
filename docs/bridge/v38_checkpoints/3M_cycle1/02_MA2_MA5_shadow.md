# PHASE 3M (v38) cycle-1 — MA2-MA5 SHADOW CHILD (device-gated) + SANDBOX SOAK EXTENSION

- generated_utc: 2026-12-20T10:58:00Z
- owner words: DEVICE SHADOW SUSTAINED (24h+ OR 100+ signals) ; PRODUCTION-READY VERIFICATION

## MA2 SHADOW CHILD START — DEVICE-GATED, OWNER-PENDING

- Device dark 48.19h (last data 2026-12-18T10:42:25Z) => no device-side shadow child launch can be verified (R51: never fake device access).
- Device launch/config checklist carried verbatim for post-rebuild verify: shadow child launched by supervisord; rc=7 lock active; risk manager (0.25%/trade, 3-concurrent, 7/day, 3-loss one-shot pause 240min); kill-switch DD15; tamper-evident sha256-chain journal; commits shadow P&L + journal chain + fill stats hourly.
- Honest status: **MA2 = PENDING_DEVICE_RUN**.

## MA3 SUSTAINED SHADOW RECORD — SANDBOX SOAK EXTENSION EXECUTED (SANDBOX-ONLY)

Run record (engine `scripts/v45_shadow_engine.py` UNCHANGED at HEAD ad40526; soak helper `scripts/v48_ma3_inbox.py` committed this cycle):

- inbox appended: **120 signals** (seed 20261220, label MOCK_SANDBOX, keys MOCK|<sym>|20261220|i) across BTCUSDT/ETHUSDT/XRPUSDT — the 3 crypto bases with REAL committed exchange M1 bars in-repo (label EXCHANGE_M1 at fill time; spread MODEL_DEFAULT_SPREAD — no demo SYMBOLINFO for crypto in committed snapshots).
- R52 100+ signals threshold: **120 signals seen — crossed in the SANDBOX arm.**
- fills: 32 ENTRY / 32 EXIT; skips 88 = DAILY_CAP 77 + LOSS_PAUSE 10 + MAX_CONCURRENT 1 (risk manager active, reasons recorded per line).
- equity 3000.0000 -> 2962.8811; peak 3006.3124; max DD 1.4447%; kill-switch DD15 armed, NOT triggered; WR 34.38%; PF 0.7674; sum_r -4.9333; hold mean 54.1 bars / max 208 (< 480 cap).
- **Negative expectancy is EXPECTED and validates the ENGINE (not edge)** — synthetic uniform-random signals have no edge; same disclosure pattern as the 2026-12-19 soak.
- journal: 272 lines, `--verify-journal` => {"ok": true, "detail": "chain verified"}.
- rc=7 structural lock re-proven LIVE: `ATS_ALLOW_REAL_ORDERS=1 python3 scripts/v45_shadow_engine.py --run` => **exit 7** "FATAL rc=7 ... must never run under a real-order unlock (R52)".
- tamper evidence re-proven BOTH WAYS (on a /tmp copy; real journal untouched): modified pnl_r at journal line 122 => {"ok": false, "detail": "sha mismatch at line 122"}; untouched journal => {"ok": true, "lines": 272}.

## MA4 SHADOW P&L VERIFICATION — PASS (SANDBOX ARM)

- P&L curve recomputed from the journal chain itself (chain-verified before audit); equity/peak/DD figures above trace 1:1 to `data/forward/shadow/shadow_summary.json` + `shadow_track_record.json` + `shadow_pnl_curve.csv`. Anomalies: none found; the 88 SKIP decisions were audited and are all attributable to declared risk-manager rules (no silent drops: SIGNAL_SEEN = ENTRY + SKIP exactly, 120 = 32 + 88).

## MA5 SHADOW FILL STATS — COMMITTED (SANDBOX ARM)

- fill rate: 32/120 = 26.7% (constraints: 7 entries/UTC-day cap dominates — 77 DAILY_CAP skips; 3-concurrent; 3-loss one-shot 240-min pause).
- exit labels present in journal (SL/TP/MAX_HOLD/END_OF_DATA families per declared model); hold distribution mean 54.1 / max 208 M1 bars; slippage model = max(0.25*spread, 0.0001*mid) with MODEL_DEFAULT_SPREAD per class (crypto has no demo SYMBOLINFO snapshots — declared limitation).
- latency: not measurable in sandbox (no bridge wire) — declared, not fabricated.

## PRODUCTION PROOF STATUS (R52) — HONEST

- SANDBOX arm: machinery proven again (rc=7 lock, risk caps, kill-switch armed, tamper-evident chain, conservative fills).
- **DEVICE arm (the actual R52 production proof: real broker demo quotes via bridge wire M1 + SYMBOLINFO median spreads, sustained >=24h or >=100 signals, hourly commits): PENDING_DEVICE_RUN — blocked by device darkness + REBUILD owner-pending.** No device evidence exists; none is claimed.
- counters: forward_demo_trades=0 untouched; historical 8,125,655 never summed; no orders anywhere.
