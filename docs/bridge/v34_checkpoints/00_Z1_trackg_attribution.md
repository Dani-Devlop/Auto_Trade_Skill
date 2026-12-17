# v34.1 Z1 — Track G Meta-Label Attribution (checkpoint 00)

Generated: 2026-12-18 (sandbox compute, engine-exact rebuild).
Artifact: `data/battery/v34_z1_trackg_attribution.json`
Method: pinned v32 model (`v32_trackG_model_params.json`, theta 0.55) rebuilt bar-exact
via the v32.1 gate harness (`v32_ghij_gates.py` code path). **Reproduction verified**:
XAUUSD filt n=479 / PF 2.2754 / expR 1.0539; XAGUSD filt n=497 / PF 2.2048 / expR 1.1329
— matches `v32_ghij_gates.json` exactly. Informational only; never counts forward.

## (a) Feature importance — OOS permutation (K=20, seed 20261218)

| feature | XAU expR-drop | XAG expR-drop | verdict |
|---|---|---|---|
| rsi_gap | **+0.313** (sd .139) | **+0.311** (sd .202) | DOMINANT — consistent both symbols |
| htf_slope_h1 | +0.071 | +0.086 | SECOND — consistent both symbols |
| regime_adx | +0.098 | -0.043 | symbol-specific (helps XAU, noise in XAG) |
| vol_ratio_atr | +0.061 | -0.143 | minor/noisy |
| session | +0.006 | -0.163 | minor/noisy |

Pinned weight ordering agrees (w[rsi]=+.228/+.137 > w[slope]=+.103/+.087).
Pinned-score OOS AUC: XAU 0.5495, XAG 0.6001 — modest; the filter's economics come from
cutting the loser tail at theta 0.55 (keep-rate ~21%), not from high ranking AUC.

## (b) Where the edge lives (filtered OOS, both symbols)

- **Sessions (UTC)**: positive expR in ALL 4 sessions both symbols. Strongest s1 07-12
  (XAU PF 2.49 / XAG PF 4.51); weakest s0 00-07 (XAU PF 1.34). Pooled pnl share:
  s0 19.2%, s1 50.4%, s2 20.1%, s3 10.3% — s1 largest but not a concentration failure.
- **ADX regimes**: positive expR in ALL 3 regimes both symbols (6/6 buckets).
- **OOS terciles**: XAU decays mildly t1 1.02 -> t3 0.62 (PF 2.48 -> 1.61, still >1.5);
  XAG non-monotonic (t2 dip 0.36, t3 recovers 1.48) — no monotonic decay evidence.

## (c) Robust vs regime-dependent — VERDICT: ROBUST (core), peripheral features noisy

- Pooled 12 session-x-regime buckets with n>=5: **11/12 positive expR, 10/12 beat their
  own base bucket** (the 1 miss: filter avoids a losing bucket entirely — counted good).
- Fold weight-sign stability (5 purged folds): rsi_gap 1.00 and htf_slope_h1 1.00 in BOTH
  symbols; vol_ratio 0.8; regime/session signs less stable (0.6-1.0) — consistent with
  permutation (they contribute little).
- Edge is NOT regime-dependent: it survives trend/range/mid and all sessions. The
  working core = entry-quality (RSI distance off the pullback) + HTF alignment (h1 ema50
  slope), i.e. a pullback-timing filter, not a regime switch.

## Caveats (verbatim discipline)

- worst 5% of filtered trades sum to **-374.85R** (pooled 976 trades): the left tail is
  real (consistent with D1 be1r_t lesson). Tail handled ONLY via sizing/ruin gates (R15,
  no exit change). Forward verdicts still require n>=30/cell + FULL B6 bar + C3 PBO
  (B4 PBO 0.705 -> R14 applies to Track G promotion: n>=300 + deflated).
- Breakdowns are backtest-faithful diagnostics, NOT forward evidence. UNTESTED forward.
