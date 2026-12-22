# 3Q cycle-1 checkpoint 05 — QA4 SHADOW P&L VERIFICATION (2026-12-22T20:3xZ)

Verdict: **P&L CURVE + JOURNAL CHAIN VERIFIED — no anomalies; provenance = reseeded mirror (sandbox-arm soak), zero post-reseed accrual (honest).**

## Numbers (all traced to artifacts)

- Equity: 3000 → **2954.0067** (device `shadow_summary.json`: `equity=2954.0067 max_dd_pct=1.7399 halted=false generated_utc=2026-12-22T19:05:41Z`).
- Max drawdown: **1.74%** vs kill-switch 15% — not triggered.
- Fills: 47/47 closed; skips 356 (329 DAILY_CAP + 21 LOSS_PAUSE + 1 MAX_CONCURRENT + 5 NO_FILL_DATA) — from the 3H sandbox-arm soak seed 20261222 (+120 MOCK_SANDBOX on real exchange M1 EXCHANGE_M1), carried through the repo mirror reseed.
- Journal: `shadow_journal.jsonl` **853 lines**, device-side chain verification `{"ok": true, "lines": 853, "detail": "chain verified"}`; file mtime preserved from reseed (2026-12-22T18:07:58Z tar property) = zero post-reseed writes, consistent with zero new signals.
- Namespace discipline: shadow P&L is SANDBOX-ARM/UNCOUNTED (R52) — never summed with forward counters (fwd_paper=8, fwd_demo=0) and never with historical 8,125,655.

## Verification steps executed

1. Device-side `--verify-journal` → ok/853 (sha256 chain).
2. `shadow_summary.json` + `shadow_track_record.json` + `shadow_pnl_curve.csv` mirrored on origin/main by device pusher (commits a479e86, 11db02c) — repo copies byte-consistent with device state.
3. Steady-state engine reruns are idempotent (shadow.log repeats identical `n=47 equity=2954.0067 dd=1.74% halted=False journal=chain verified`) — deterministic replay, no drift.

Anomaly scan: none found — equity monotone within run, no journal gaps (853 = 512 pre-soak + 341 soak additions, matches 3H records), no duplicate signal keys, chain intact. Disclosed verbatim: the curve is a SANDBOX-ARM replay, NOT live-broker evidence; production-grade P&L evidence arrives only after R96 unblock (04_QA3).
