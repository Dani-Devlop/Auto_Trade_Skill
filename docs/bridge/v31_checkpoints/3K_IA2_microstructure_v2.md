# PHASE 3K (v31) — 3K_IA2 MICROSTRUCTURE v2 (prereg 0aa562c BEFORE run, R13)

Owner word: SANDBOX-FIRST DEEP RESEARCH (IA2). RESEARCH-ONLY: crypto is NOT wired to the battery
engine — NO enqueue path exists under any outcome (disclosed in the prereg up front).

## CARRIED VERBATIM (not re-run)
3J IC2 taker-persistence results (committed e8e3fed): taker imbalance ACF1 0.165/0.171 >= 0.15 gate
REAL but naive 5m signal net-of-cost -9.94/-10.00 bps -> 0 BH survivors over 48 trials; funding
persistence 10/10 PASS; funding premia corr gate FAILS (BTC -0.0031 p.317 / ETH -0.0175 p.496).

## DELIVERED
- docs/preregistration/v313k_micro_prereg_ia2.json (committed BEFORE run 0aa562c).
- scripts/v313k_micro_ia2.py — runs ONLY the two NEW pre-declared blocks (12 gated trials).
- data/battery/v313k_ia2_micro.json — results.

## BLOCK L — LIQUIDITY PREMIA (funding level vs Amihud illiquidity PROXY, weekly UTC buckets)
- Proxy disclosed: illiq = mean(|ret_5m_bps| / coin_volume) from taker m5 stores; true depth-of-book
  not in local stores. Overlap 2024-10..2025-12, n=66 weeks per symbol.
- L1 BTCUSDT: Spearman rho = -0.475, permutation p = 0.001 (min expressible, 1000 shuffles) —
  |rho| >= 0.25 gate PASS + BH-FDR reject. DIRECTION CAUTION DISCLOSED: the relation is INVERSE
  (higher funding weeks <-> lower illiquidity-proxy weeks) — opposite of the classic positive
  liquidity-premium reading; the coin-volume-denominated Amihud proxy conflates price/volume regime
  shifts, so this is a persistence/interaction finding, NOT a tradable premia confirmation.
- L2 ETHUSDT: rho = -0.155, p = 0.214 — gate FAIL.
- IN-RUN FIX DISCLOSED (before results committed): first run produced n=0 weeks — taker store
  timestamps are epoch-SECONDS while funding is ms; explicit x1000 normalization added; re-run 66/66
  weeks. First-run outputs never committed.

## BLOCK T — FUNDING TERM-STRUCTURE SLOPE (PROXY, single-tenor disclosure)
- TRUE multi-tenor futures curves are NOT in local stores (single 8h perp tenor) — pre-declared PROXY:
  OLS log-ACF slope (lags 1..24) + moving-block bootstrap 95% CI (block 90 obs = 30d, 1000 reps,
  seed 20261219); reject iff CI excludes 0 AND slope < 0; half-life descriptive.
- T1..T10: ALL 10 symbols reject — slope -0.014 (XRP) .. -0.057 (SOL), all CIs fully negative;
  half-lives: BTC 12 lags (4 days, most persistent), ETH 7, SOL 3, most alts 2 lags (16h).
  Funding persistence is REAL (IC2 10/10 ACF1) and DECAYS fast — consistent with IC2's finding that
  the 5m taker edge does not survive costs: the persistent carry regime lives at 8h-4d horizons.

## FAMILY-WIDE MULTIPLEXITY
BH-FDR q=0.10 over ALL 12 gated trials (L + T; slope trials map gate_pass -> 0.001, else 1.0 —
one family, disclosed): 11/12 survive (L1 + T1..T10). N=12 disclosed. Zero post-hoc additions.

## DECISION
No enqueue (no path exists — structural). Findings feed the playbook + future prereg candidates
only via NEW pre-registered studies. Counters EXACT 8,125,655 fwd_demo=0 never_summed untouched.
No orders. 
