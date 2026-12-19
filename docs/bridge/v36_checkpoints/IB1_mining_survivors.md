# PHASE 3K (v36) MASSIVE — IB1 MINING N=500 RESULTS (cycle-1)

generated_utc: 2026-12-19T11:14:00Z
prereg: docs/preregistration/v36m_mining_prereg_ib1.json — **committed BEFORE the run**
(ef2038b, R13/R10 discipline). Results: data/battery/v36m_ib1_results.json.
Script: scripts/v36m_mine_ib1.py (engine UNCHANGED: v10_battery load_series/indicators/
apply_masks/replay_fast/gate_filter; entry-side filters only, R15).

## Disclosure

- **N = 500** (owner R55 target met: N>=500 mined+validated this cycle). Cycle mining
  history: v45 GB3 + v36k HB1 (150) + v36k HB3 (120) = 270 prior; running total **770**.
- Family split: CA rsi_extreme 72 / CB zscore_mr 48 / CC donchian_adapt 48 / CD
  inside_bar_break 32 / CE failure_fade 48 / CF sweep_reclaim 48 / CG nr_breakout 32 /
  CH ma_cross 64 / CI orb_session 24 / CJ lead-lag h4 12 / CL vol-percentile squeeze 48 /
  CM dow pullback 24.
- Universe: committed histdata store (Core6 = EURUSD USDJPY AUDJPY XAUUSD SPXUSD GBPJPY;
  Wide8 adds EURJPY XAGUSD), 2024-2025. Device full data still unavailable (device down
  per IA1-IA5 a681fdb) — disclosed in the prereg, not silent.
- 500/500 variants ran clean (0 errors), 19s sequential, **108,755 trades, costs INCLUDED**
  (net_r per trade), no lookahead (vol-percentile gate uses trailing window incl. current
  bar only; dow filter uses bar-time UTC weekday; h4 lead gate uses prior bars).

## Verdict: HONEST ZERO (third consecutive cycle)

- **0 candidates, 0 BH-FDR survivors** (q=0.10 family-wide over ALL 500 p-values;
  non-passing configs p=1.0). 86 configs; fail stages: 86/86 at
  `per_symbol_base_or_min_symbols` (G1/G2) — pooling/OOS/permutation never reached.
- Structural finding IDENTICAL to HB1+GB3/HB3: every base-pass is a SINGLE symbol; the
  committed G2 min_symbols=2 gate cannot be met. NOT weakened (R10).
- Configs with >=1 base-pass symbol: 2 — CLCFG-h4-long-{}-p60 [XAUUSD only] and
  CLCFG-h4-long-{}-p75 [XAUUSD only]; 5/6 symbols fail G1 in both.

## Best runs (disclosed verbatim, none enqueue-eligible)

| Variant | n | WR | PF | DD% | why FAIL |
|---|---|---|---|---|---|
| CA-h4-SPXUSD-long rsi14/30-70 | 30 | 80.00% | 4.4920 | 9.13 | n<50 G1, single symbol |
| CJ-XAUUSD<-XAGUSD-k2 | 599 | 67.78% | 3.5595 | 57.74 | DD>15% G1 + single-symbol |
| CL-h4-XAUUSD-long p75 | 73 | 60.27% | 3.1620 | 5.91 | base-pass ONLY on XAUUSD -> G2 min_symbols=2 FAIL |
| CJ-XAUUSD<-XAGUSD-k4 | 575 | 67.65% | 3.0141 | 56.63 | DD>15% + single-symbol |
| CE-h4-USDJPY-long range20 | 38 | 63.16% | 2.7424 | 15.51 | n<50 G1, DD over, single |
| CL-h4-XAUUSD-long p60 | 122 | 56.56% | 2.6695 | 6.89 | base-pass ONLY on XAUUSD -> G2 FAIL |
| CH-h4-XAUUSD-long 10/30 | 42 | 47.62% | 2.6798 | 4.02 | n<50, WR<55% G1 |
| CJ-XAGUSD<-XAUUSD-k2 | 668 | 62.57% | 2.3199 | 72.52 | DD>15% + single-symbol |

- CJ (lead-lag h4): 12/12 variants single-symbol by construction — disclosed in the prereg;
  metrics verbatim above; verdicts FAIL; same honest handling as W2 (HB1).
- Trades per family: CB 27,872 / CM 21,960 / CC 12,912 / CD 11,525 / CL 9,106 / CF 7,140 /
  CH 6,222 / CJ 6,930 / CI 2,782 / CE 1,775 / CA 507 / CG 24 (CG d1 NR7 near-no-signal —
  disclosed).

## Enqueue decision

- **Enqueue 0** (R45: gate-passing + computable only). Executor NOT patched. Candidate
  surface unchanged (41 cells + prior enqueue history).
- The XAUUSD-only CL runs are noteworthy as RESEARCH leads (adaptive vol-percentile gate
  on metals h4) but are NOT candidates under the committed gates; a multi-symbol
  confirmation attempt stays possible ONLY as a new pre-registered cycle (no re-runs on
  the same cell to fish for passes — that would be p-hacking).

## Honesty block

- Honest zero #3 allowed (owner: "honest zero allowed"). No bar movement (R10); no gate
  weakening; gates VERBATIM v45 GB3 ladder; BH-FDR scope = all 500 (disclosed); counters
  untouched (EXACT 8,125,655 / fwd_demo=0, never summed); no orders (R1/R52); no
  promotion (R25).
