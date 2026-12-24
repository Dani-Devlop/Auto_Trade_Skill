# v54.1 ZD1..ZD8 — DEEP RESEARCH (honest, prereg-first, BH-FDR everywhere)

**Generated**: 2026-12-24T18:45Z | All preregs committed BEFORE runs (R13); device commits 5fdc50a / 328f1ef / a5300e8 / ZD6 prereg commit; audit seq 121-124

| Mission | Battery | N | Passers | BH survivors | Disposition |
|---|---|---|---|---|---|
| ZD1 VE2 re-run proper (R134) | vol-state × 16 original bases × fresh/stale | 96 | 4 | **2** (V10-024378 vol_lo/fresh pf 5.48 + vol_hi/fresh pf 5.89, XAGUSD) | **ENQUEUED INERT** (mission text: enqueue only; staging spec `trackzd1_cells_v54.json`) |
| ZD2 MASSIVE MINING round-5 (R167) | 16 NEW L-series tags LA..LP × 86 new bases | 5504 (declared) / 5160 evaluated | 63 | **20** (XAGUSD×7, JPXJPY×3, EURAUD×2, NSXUSD×2, +6 singles; best ELMfm_edge-000488 pf 5.42 p_t→0) | **BOUND Track DB** (R167 "bind immediately"; UNBOUND→pinned 18:44:19Z verbatim) |
| ZD3 regime refinement | rvol terciles × 17 round-4 survivors | 51 | 10 | **8** | **ENQUEUED INERT** (staging spec `trackzd3_cells_v54.json`) |
| ZD4 microstructure (REAL Binance) | funding + taker-flow IC, 5 T1 symbols | 30 pairs | 3 | **3** (BTC fund_level IC +0.0825 perm_p .0005; BNB/XRP fund_delta24) | RESEARCH-ONLY hypotheses (association evidence; R45: not device-computable → no cells) |
| ZD5a seasonality/event | H-series HA/HB/HC calendar families × 80 fresh bases | 960 | 0 | **0** | honest zero disclosed |
| ZD5b cross-asset lead-lag | XAU→XAG, BTC→ETH spearman+perm | 2 pairs | computed | see artifact | association evidence only |
| ZD6 ML meta-label (R118) | numpy logistic, 8 features, purged 6-fold CV, 20 validated-only cells | 20 | 0 | **0** | honest zero: OOS AUC 0.31–0.44 range observed — features do NOT add signal |
| ZD7 ensemble validated-only (R148) | structural | — | — | **0** | honest zero declared BEFORE run: eligible set (confirmed cells w/ pass-set>0) is EMPTY |
| ZD8 confirmatory carry (R113) | single pre-reg alpha EEJprs_up-000203 | 10k perms | — | verdict in artifact | honest perm_p + split-half recorded |

**R167 target ≥50 new survivors: NOT MET — cumulative honest count: round-4 17 + round-5 20 = 37** (verbatim; no inflation; no bar lowering).

## Honesty chain

- 7 preregs + ZD6 prereg committed to device BEFORE each run (R13); sha16s asserted in runners; amendments 1+2 disclosed BEFORE first evaluation (LK computability-zero expectation; TAG2KS key-naming defect found pre-run with ZERO variants evaluated).
- Gates VERBATIM frozen tuple (50/1.5/1.2/15/1.5/0.05/0.05/1234) + BH-FDR α=0.05 per battery; shuffle-control + cost2x + base-relative legs everywhere.
- ZD5a/ZD6/ZD7 honest zeros disclosed verbatim (no resurrection without new prereg).
- ZD4: REAL Binance public data only (spot 1h klines + fapi funding); OBI/depth/term-structure NOT available → NOT tested (no fabricated proxies); association evidence only.
- Bind discipline: Track DB forward-accrual-only, lesson-26 UNBOUND (18:44:19Z '378 scenarios ... db_bound=UNBOUND') → pinned second deploy → verified; counters monotonic (track_db=0 at bind); fwd 23 / res 117 / demo 0 / 8,125,655 never summed; kill armed (pools wired); SPA SERIES-PENDING at bind (R158).

## Artifacts

- Preregs: `docs/preregistration/v54_zd{1,2,3,4,5,6,7,8}_*.json`
- Results: `data/battery/v54_zd1_ve2_rerun.json`, `v54_zd2_mining_runs.json`, `v54_zd3_regime_refinement.json`, `v54_zd4_micro_runs.json`, `v54_zd5_seasonality_runs.json`, `v54_zd5_leadlag.json`, `v54_zd6_metalabel_runs.json`, `v54_zd8_confirmatory_runs.json`
- Staging specs: `data/preregistration/trackdb_cells_v54.json` (bound), `trackzd1_cells_v54.json` + `trackzd3_cells_v54.json` (INERT enqueue)
- Executor patch: `scripts/v54_zd2_bind_db.py` (backup `pre_v54db_*`, pin `pre_v54dbpin_*`)
