# 3M_IB1 + IB2 + IB3 — CYCLE-2 (MICROSTRUCTURE V4 + RISK V4) CLOSE

Generated: 2026-12-19T19:15:00Z (UTC). Counters EXACT 8,125,655 / fwd_demo=0 /
never_summed; no orders (R1); rc=7 LOCKED.

## 3M_IB1 — MICROSTRUCTURE V4 (prereg 49fc4fb BEFORE run; run data/battery/v33_ib1_micro.json)
- COMPUTABILITY DISCLOSURE (prereg verbatim): device forward stores verified 6 columns
  (ts,o,h,l,c,v) => taker/OBI filters are NOT device-computable => RESEARCH-ONLY
  (computed for the record from data/altdata/taker, 96 research rows, NEVER staged).
  TRUE multi-tenor funding term structure NOT computable in-repo => MD = honest
  single-series 3-obs funding-slope proxy (disclosed).
- AMENDMENTS 1 (pre-run, disclosed): (a) loader gap — repo crypto historical stores are
  single-file `<SYM>_<TF>.csv.gz` matching NEITHER loader glob => wrapper fallback via
  the SAME parser (engine paths unchanged); (b) vb.FUND_P90 initialized battery-CLI-
  verbatim (registered FGATE semantics need it; import-only leaves it empty).
- Bases: BTCUSDT/ETHUSDT h1 registry scenarios, mechanical rule (first 12 by id per
  symbol) = 24 bases. Eligible variants: 24 x 5 families (MA amihud terciles / MB
  funding sign / MC funding terciles / MD funding slope / ME liquidity-volume mix)
  = N=240 + BH alpha 0.05 across ALL 240.
- RESULT: **2 BH-FDR survivors** (MC/bot — funding bottom tercile) on BTCUSDT h1
  atr_trail_trend__p1__R3__short: base n=530 PF 0.9536 (LOSING short) -> filtered
  n=177 PF 1.8371 expR +0.5564 DD 3.81%, cost2x PF 1.521 expR +0.3952, p_t 9.7e-05.
  **LINEAGE DISCLOSED: ONE strategy cell** (ids V10-000611/612 differ ONLY in
  intel_gate) staged as 2 cells — no inflation (3L Track Z precedent verbatim).
  5 one-leg near-misses. Target "2+ enqueued": MET (with the lineage caveat).
- TRACK X ENQUEUED: spec sha16 eb83f02dc71769c5 (2 cells, mechanical order); executor
  _track_x_keep (funding file ships in-repo => device-computable); parity tests EXACT
  (both cells); UNBOUND lesson-26; composition 142 -> 144; pins updated (registry-sync
  128, rotate-verify, alerts X, tg_daily, trackv/w/z/t2 composition).

## 3M_IB2 — RISK MODELING V4 (prereg d8969cb BEFORE run; run data/battery/v33_ib2_risk.json)
- Frozen 530-pool universe EXACT assert (3K IA3) + 15 forward ledgers (IE4 CI rule).
- Universe aggregate: exp_R **-0.0334** (the historical universe is net-negative — no
  robust positive core, consistent with 3L); VaR99 4.03R / CVaR99 6.76R (positive loss
  magnitudes).
- IN-CYCLE SELF-CATCH (disclosed verbatim): the first VaR/CVaR draft took the (1-q)
  percentile of the SIGNED -r distribution (returns the biggest GAIN as VaR; negative
  CVaR) — WRONG convention, fixed to the loss distribution (L=-r; VaR=q-quantile of L;
  CVaR=mean of L beyond VaR); deterministic re-run.
- S_regime_shift: rows joined to the FROZEN XAUUSD_d1 GMM state of entry day (no
  lookahead); best state dropped deterministically; per-pool + universe exp_R without
  best regime committed.
- S_corr_break: worst-5%-days cross-pool block — INTERPRETATION GUARD DISCLOSED: the
  block DD assumes ALL 530 pools trade simultaneously at 1% each = theoretical
  SCENARIO BOUND, not a portfolio DD (single-position equivalent committed).
- S_black_swan: worst-day x2 shock (pooled + single-position equivalents).
- Sharpe/Sortino/Calmar recomputed IE4-formula-verbatim (disclosed recompute); CAGR
  clamp disclosed (float64 overflow at 1% compounding); S_tail_k + S_drop_best carried
  VERBATIM from IE4 (not re-run); interpretation guard carried (short forward spans).

## 3M_IB3 — CYCLE-2 INTEGRITY
- Canonical pytest **458/0** (453 + 5 trackx) + paths 7/7 + merge 16/17 same disclosed
  skip; secret scan CLEAN (re-run at close); dashboard v3.2 refreshed (cycle-2 lines);
  composition 144; audit chain appended + verified; TG cycle-2 sent.
