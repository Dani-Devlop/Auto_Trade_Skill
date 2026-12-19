# HB1 — LARGE-SCALE MINING (PHASE 3K v36k) — CYCLE-1 RESULTS

- Status: RUN COMPLETE — **HONEST ZERO (0/150 candidates; 0 enqueued)**
- Prereg (committed BEFORE run): `docs/preregistration/v36k_mining_prereg_hb1.json` @ da87cbc
- Runner: `scripts/v36k_mine_hb1.py` (deterministic, seed 20261219)
- Results artifact: `data/battery/v36k_hb1_results.json`
- Owner words honored: AUTHORIZE MASSIVE EXPANSION; KEEP BAR (gates VERBATIM v45 GB3 ladder, R10); no fabrication.

## Disclosed N = 150 (grid assertion passed in-runner: "grid: 150 variants (prereg N=150) OK")

| Track | Variants | Family |
|---|---|---|
| V2 vol-regime pullback ext (m15/m30 × 6 symbols × L/S) | 36 | pullback_ma p1 be1r_t |
| W2 lead-lag comovement ext (6 pairs × k{12,24}) | 12 | pullback_ma (single-symbol BY CONSTRUCTION — disclosed) |
| X2 session squeeze ext (london/ny × h1/h4 × 6 symbols × L/S) | 48 | squeeze_break p1 mm |
| Y hour-bucket meta-label pullback (asia/kill_london/kill_ny × 4 symbols × L/S) | 24 | pullback_ma p1 be1r_t |
| Z MTF h1-trend-confirmed pullback (EMA{50,100,150} × 5 symbols × L/S, closed-bar rule) | 30 | pullback_ma p1 be1r_t |

Execution: 150/150 variants ran clean (0 errors) in 16 s sequential; 162,737 trades total; costs INCLUDED (v10 CostEngine verbatim, net_r); engine UNCHANGED (R15/R48: entry-side filters only; Track Z uses closed-h1-bar rule `h1_ts[i]+3600 <= ts_in`, no lookahead).

## Verdicts (38 configs; all FAIL — verbatim fail-stage distribution)

- `per_symbol_base_or_min_symbols`: 38/38 configs. No config reached pooled-n (G2), OOS (G4), permutation or BH-FDR (G5) stages.
- BH-FDR q=0.10 applied family-wide over all 150 variant p-values (non-passing assigned p=1.0 per prereg): 0 rejects.
- **Survivors: [] — candidates: [] — enqueued: 0 (R45; enqueue rule cannot fire on zero passers). Candidate surface UNCHANGED (41 enqueued cells from carry state).**

## Nearest misses (disclosed verbatim, no bar moved)

1. `X2CFG-london-h4-long` — XAUUSD base-passes alone (n=136, WR 56.62%, PF 2.6999, DD 12.42%) but the other 5 symbols fail G1 (WR 32.95–47.58%), so `min_symbols=2` fails → FAIL at G1/G2. Regime coverage was fine (trend 256 / range 207 pooled). Single-symbol concentration is exactly the v45 V-h1-CHFJPY pattern; NOT promoted, NOT weakened.
2. `V2CFG-m15-long-0.0020` — EURUSD n=29 (below min_n_per_symbol=50), SPXUSD n=847 WR 58.09% but DD 70.6% > 15 → FAIL.
3. `YCFG-kill_ny-long` — AUDJPY n=254 PF 1.706 but WR 51.18% < 55 → FAIL.
4. `ZCFG-*` — XAUUSD pools n≈4.1k per config, WR 53.5–54.2% < 55, DD 92.9–97.9% → FAIL (MTF confirmation does not rescue the base edge).
5. `W2CFG-CHFJPY<-USDJPY-k12` — best W2: n=1255 WR 52.91% PF 1.202 — single-symbol by construction, FAIL disclosed (no weakening).

## Honesty block

- Consistent with the historical honest zero (8,125,655 replays; never summed with forward counters).
- No executor patch in this checkpoint (R45: enqueue only gate-passing+computable).
- Forward counters untouched; pass-set=0; no orders of any kind (R1/R52); demo LOCKED.
- Crypto substitution + W2 single-symbol + v36k naming disclosures are in the prereg `disclosure` block.
- Environment note: mining executed in agent sandbox on the committed histdata store (2024–2025 window); identical grid is re-runnable on device via `PY=/usr/bin/python3 scripts/v36k_mine_hb1.py`.
