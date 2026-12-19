# PHASE 3K (v31) — 3K_IA6 OBSERVABILITY v3 (dashboard v3.0)

Owner word: OBSERVABILITY UPGRADE. Generated from committed JSONs ONLY (no fabricated values).

## DELIVERED
- scripts/v313k_dashboard_build.py — composes v36k base + v38 (3J) v2.2 addendum + NEW v31 (3K)
  addendum; output docs/bridge/dashboard_v2/index.html, synced to docs/dashboard/index.html.
- New panels (every value traced to a committed artifact file, shown inline in the table):
  1. REGIME INDICATOR: XAUUSD_d1 GMM dwell (s0 7.38 / s1 19.75 / s2 18.90 — IC1 lineage parity)
     + NEW HMM dwell (s0 59.50 persistent low-vol / s1 1.00 / s2 1.00 — hmmlearn 0.3.3 IS-frozen)
     — source data/battery/v313k_ia1_atlas.json.
  2. Regime expectancy join: 591793/591793 rows, 27 families, both models — v313k_ia1_results.json.
  3. Regime-gated grid N=24: survivors 0 — HONEST ZERO regime-v2; NO Track Y/Z staging.
  4. Microstructure v2: BH-FDR survivors 11/12 (L1 BTC rho -0.475; T1-T10 slope decay, half-lives
     2-12x8h); research-only NO enqueue path — v313k_ia2_micro.json.
  5. RISK GAUGES v2: VaR99 block-bootstrap CI width median 0.0177R / p90 4.8935R / max 14.2560R
     (530 pools, 590,267 rows) — v313k_ia3_risk_cis.json.
  6. ENGINE v313k: honest nproc=2 speedups parse 1.25x / replay 1.40x / GMM-EM 1.34x; warm memmap
     86.78x vs re-parse; parity bit-identical vs v10 — v313k_engine_bench.json.
  7. PORTFOLIO: honest refuse stands, LOCKED until CONNECT MT5; last device pusher fd0c036
     2026-12-18T10:42:25Z; FULL per-trade ledgers PENDING_DEVICE (V1).
  8. Base panels carried: counters (EXACT 8,125,655 fwd_demo=0 never_summed), accrual ETA,
     integrity, rubric, audit chain count (v36k base build, unchanged).

## VERIFICATION
- grep confirms BOTH addendum sections present in the built HTML (2/2).
- No numbers hand-entered: the generator reads the committed JSONs at build time.

Counters untouched; no orders; no secrets in HTML.
