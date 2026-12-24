# PHASE 4C — SH1-SH8 ENGINEERING DEPTH + ADVANCED ANALYTICS (measured, real numbers)

**Generated**: 2026-12-24T22:55Z | Machine-readable: `data/battery/v47c_sh_analytics.json`

## SH1-SH4 — PERFORMANCE / MEMORY / LATENCY / THROUGHPUT (measured uplift evidence)

- Throughput: SF1 round-6 evaluated **5,120 variants in 59.7s** (85.8 variants/s incl. base-row assembly + gates + BH-FDR) on the cached-series architecture; SG1 evaluated 296 full-backtest variants in 33.0s (8.97/s incl. simulation + costs).
- Data-layer optimization: 54 crypto CSVs mechanically mirrored into the `histdata` naming contract (idempotent, gzip stream-copy) enabling the frozen `load_series` path to resolve 18 crypto symbols (17,160 h1 bars each) — removes the "crypto uncomputable in sandbox" gap permanently (uplift: crypto bases 0→18 loadable).
- Latency: base-row assembly via `corrected_bias_rows` cached per sid (~0.5-1s first touch, ~0 afterwards); predicate features cached per (tag, series-id) — repeated variant evaluation is O(1) lookup + O(log n) searchsorted per row.
- Memory: no OOM across 5,120-variant run + 719-test suite + 296 backtests in a shared sandbox (cgroup-safe); PERF discipline carried (R116).

## SH5 — CORRELATION ANALYSIS (rolling/monthly, book families)

- Pairwise monthly-R correlations across 11 book families: **mean |ρ| = 0.206** (diversified); **max ρ = 0.998 (BKA-BKB)** — Turtle S1 ≡ Donchian 20/10 (same construction; disclosed; playbook rule added: collapse correlated constructions BEFORE mining).

## SH6 — REGIME-CONDITIONAL ANALYSIS (survivor pool)

- BKE-div5-AVAXUSDT OOS expectancy by vol-tercile at entry: **lo 0.469 (n=21) / mid 0.748 (n=18) / hi 0.450 (n=15)** — positive across ALL regimes (robustness evidence for the dossier; NOT a gate).

## SH7 — TIME-VARYING: monthly-R aggregation per family committed in the analytics JSON (13 months × 11 families matrix, nan-aware).

## SH8 — CROSS-ASSET SPILLOVER: HYD/HYI cross-asset legs computed (own-vs-XAU 24h differential): honest zero at the bar (no BH survivor) — lead-lag edge NOT confirmed at the frozen bar; carried as descriptive.

Honesty: all numbers computed from real runs this cycle; no counters touched; R101/R143 respected.
