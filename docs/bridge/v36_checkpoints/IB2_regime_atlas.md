# PHASE 3K (v36) MASSIVE — IB2 DEEP REGIME ANALYSIS (cycle-1)

generated_utc: 2026-12-19T11:26:00Z
prereg: docs/preregistration/v36m_regime_prereg_ib2.json — committed BEFORE the run
(f0ae225; amended v2 BEFORE any successful run: first attempt failed at sklearn import
under the pinned /usr/bin/python3 (PEP 668; --break-system-packages declined), zero
results produced; implementation switched to a self-contained numpy EM-GMM (diag) with
identical declared semantics — disclosed in prereg sklearn_note_v2).
Artifacts: data/battery/v36m_ib2_atlas.json + data/battery/v36m_ib2_results.json.
Script: scripts/v36m_regime_ib2.py (engine UNCHANGED; entry-side state gate only, R15).

## Method (as pre-declared)

- Features [ATR14/price, ADX14, |ret24|] per bar on the trading timeframe, IS-standardized
  (IS = ts < 0.7 split, same as gate G4); numpy EM-GMM k=3 diag, best-of-3 deterministic
  inits, seed 20261219; centroids FROZEN on IS; online argmax assignment (no lookahead).
- GMM-state-sequence analysis: transition counts + dwell times (hmmlearn unavailable —
  NO Baum-Welch HMM claimed, disclosed). 24 symbol-tf series atlas-ed.

## Atlas highlights (full matrix in the committed JSON)

- State semantics (post-hoc ordering by IS vol, s0=lowest): s0 low-vol/range
  (ADX 19-22), s1 mid-vol/trend-onset (ADX ~32), s2 high-vol/trend (vol 2-4x s0,
  ADX 33-38, |ret24| highest).
- Transition matrices diagonal-dominant: p(stay) 0.874-0.929 across series; s0<->s2
  direct jumps rare (<=1.7%). Dwell means 7.2-14.0 h1 bars (XAUUSD: s0 11.1, s1 7.2,
  s2 14.0).
- Shares: XAUUSD_h1 43.8/34.3/21.7%; EURUSD_h1 51.4/40.7/7.6%; SPXUSD_h1 46.6/48.5/4.6%.

## Regime-conditional expectancy for ALL families (n, expectancy_R per state)

| fam | s0 (low-vol) | s1 (trend-onset) | s2 (high-vol/trend) |
|---|---|---|---|
| CA rsi_extreme | 73, +0.2570 | 378, -0.0057 | 56, -0.0623 |
| CB zscore_mr | 6982, -0.1456 | 16680, -0.0969 | 4210, +0.0288 |
| CC donchian | 2830, -0.1151 | 7786, -0.0321 | 2296, **+0.1730** |
| CD inside_bar | 5022, -0.1483 | 4870, -0.0138 | 1633, -0.0280 |
| CE failure_fade | 681, -0.1539 | 863, -0.2631 | 231, -0.5496 |
| CF sweep_reclaim | 3094, **+0.1785** | 3164, +0.0280 | 882, +0.0668 |
| CG nr_breakout | 14, -0.7942 | 9, -0.1596 | 1, -1.0394 |
| CH ma_cross | 4055, -0.0038 | 1720, **+0.1766** | 447, -0.0879 |
| CI orb | 1098, -0.0135 | 1389, -0.0569 | 295, +0.0234 |
| CL vol-pctile squeeze | 1846, -0.1432 | 5156, +0.0345 | 2104, **+0.1465** |
| CM dow pullback | 12096, -0.1138 | 7881, -0.0415 | 1983, +0.0227 |

READ (verbatim, research-only): breakout/trend families (CC donchian, CL squeeze, CH
ma_cross) concentrate positive expectancy in s2/s1; the sweep-reclaim family is the
standout LOW-vol performer (CF s0 +0.1785, n=3094). Mean-reversion families (CB/CD/CM)
stay negative in nearly every state after costs. These are CONDITIONAL observations on
2024-2025 committed histdata — NOT forward-eligible edges until they pass the full
pre-registered gate ladder.

## Regime-aware variants (N=444, pre-declared): HONEST ZERO

- 444/444 clean (28s), 66 configs: 65 FAIL at G1/G2, 1 reaches pooling and FAILs
  pooled_gates. **0 candidates, 0 BH-FDR survivors** (q=0.10 family-wide over all 444).
- Closest (verbatim): RGCFG-CB-h1-short-s2 — pooled n=481, WR 61.12%, **PF 1.0768**
  (fails PF>=1.5 badly), base-pass on USDJPY+GBPJPY only. No gate was bent (R10).
- Enqueue 0 (R45). Executor NOT patched. Candidate surface unchanged.

## Honesty block

- IS-frozen centroids disclosed (IS assignment is in-sample by construction; OOS gate
  G4 + permutation G5 protect). CJ excluded from regime variants (single-symbol by
  construction) — disclosed in prereg. No bar movement (R10); counters untouched
  (EXACT 8,125,655 / fwd_demo=0, never summed); no orders (R1/R52); no promotion (R25).
- Research leads flagged for FUTURE pre-registered cycles only (no p-hacking re-runs on
  the same cells): (a) CF sweep_reclaim low-vol gating, (b) CC/CL high-vol state gating
  with multi-symbol pooling — both need NEW preregs with grids that differ structurally
  from today's cells.
