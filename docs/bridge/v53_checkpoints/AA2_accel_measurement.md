# v53 AA2 — ACCEL (crypto-24/7 + T3) measured (R146/R147)

- Standing config (v50 XA3, owner-visible): collector universe = t1_always(10) + t2_always(7) + t3_liquidity_gated(10,
  6h re-probe on quoteVolume gate); crypto polling is 24/7 (no session gating) — `v14_universe.json` version
  `2I-v14-forward-universe+v43_ea1+v50xa3_t3accel`.
- 24/7 proof (verbatim heartbeat/log): executor 1097 cycles on 12-23 (60s cadence ≈ 24h coverage),
  620 by 14:56Z on 12-24; forward service heartbeat `consecutive_failures: 0, degraded: false, cycles: 80`.
- T3 admission (collector heartbeat verbatim): `t3_admitted: ["AAVEUSDT","PEPEUSDT","UNIUSDT"]` (3/10 pass the
  liquidity gate this window; re-probe every 6h).
- Shadow signals/day (UNCOUNTED, R52; verbatim from executor.log):
  - 2026-12-22: 266 (log window starts 19:21Z post-restore; 19 cycles)
  - 2026-12-23: 299 (1097 cycles)
  - 2026-12-24: 7,774 by 14:56Z (620 cycles; partial day)
- Uplift attribution (honest): the 12-24 wave is dominated by TODAY's bind wave — AS/AT/AU bound 11:05:24Z (v52.1),
  CS 18 bound 14:01:14Z (AA0) — and the AA1 FX/metals/indices store repair 14:18Z (cells became computable).
  T3 contributes via the 3 admitted symbols' collector coverage (standing since v50 XA3). A clean pre/post-T3-only
  counterfactual is UNOBSERVABLE from the available log window (disclosed).
- Artifact: `data/forward/reports/aa2_accel_measurement.json` (signals/day, cycles/day, T3 timeline).
- Counters untouched: fwd=21 res=116 (research); no counted-entry change from AA2 (measurement only).
