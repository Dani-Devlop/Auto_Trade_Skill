# VE0-VE3 PORTFOLIO / RISK / UNLOCK / OVERFITTING — canonical re-runs (cycle-1)

Generated: 2026-12-28 cycle-1. All numbers from canonical script outputs committed
this cycle; no hand adjustment.

## VE0 portfolio ledgers + correlation + clusters + UNLOCK

- canonical `scripts/v321_lc_portfolio.py` re-run: 15 device-published thin npz
  ledgers (n=1..51), 339 trades total, 16 clusters, **p_ruin_10k_at_cap 0.9061**
  => **UNLOCK REFUSE STANDS** (threshold 0.01; 90x over). Conditions carried:
  FULL device ledgers + >=20-overlap-day accrual + pass-set>0 (structurally empty).
- HRP/BL/robust/regime/turnover-cost/capacity: design-only layers unchanged
  (R53: build-only, live allocation REFUSED); no new counted inputs this cycle.

## VE1 ruin + stress (10k MC, fat-tail, ES/CVaR, TUW, equity-path)

- canonical `scripts/v52_of2_ruin_mc.py` re-run: pool 33 cells / 339 rows
  meanR +0.2382; equity-path p5 final $1626.19 / p95 $4346.72;
  STRESS 2x-adverse (R scaled 50% worse): **p_ruin 1.0, p_dd>=15% 1.0,
  ES(1%) final -$6630.38** — fat-tail ruin is CERTAIN under stress; capital
  LOCKED (R171/R172); tail-hedge design-only unchanged.
- canonical `scripts/v33_risk_ib2.py` re-run: universe exp_R **-0.0334
  NET-NEGATIVE** guard carried; VaR99 4.0349 / CVaR99 6.7551; S_corr_break worst
  31d block DD 818.61% (bound; single-pos 695.00%); black swan pooled
  -863.79 -> -1727.58 (single-pos -1.6298 -> -3.2596); forward ledgers 33.
  CAGR-clamp overflow warning pre-existing (v55 disclosure, not a regression).

## VE2 UNLOCK DIAGNOSE

- Blocker set (verbatim): (1) ledgers are THIN (15 npz, n<=51) and FULL device
  ledgers unavailable while MT5 path is down; (2) zero >=20-overlap-day pairwise
  coverage (rho all 0.0); (3) pass-set=0 (no promotion-bar passer); (4) p_ruin
  0.9061 >> 0.01 at heat cap. Unlock requires ALL of: device recovery + accrual
  to 20-overlap-days + a first-confirm passer + portfolio re-run at <0.01.

## VE3 overfitting re-runs (PBO / deflated / SPA)

- canonical `scripts/v39_ae5_stress_pbo.py` re-run fresh: G/L2 + COT-dep stress
  sweeps ALL hold (S1 cost3x pf 4.818 / S2 slip 1.0-3.0bps pf 5.16-5.31 /
  S3 gap5pct pf 5.98 / S4 latency1bar pf 2.03; n=98-110) — dossier candidates
  remain cost/latency/gap-robust under the canonical sweep.
- Track VB survivors (5, INERT): multiple-testing control = BH-FDR alpha 0.05
  family-wide across N=10000 (recorded in the mining artifact). Full CSCV-PBO +
  deflated-Sharpe (needs per-trade moments not present in the committed mining
  artifact) + SPA are SCHEDULED at device-bind staging, BEFORE any promotion —
  disclosed verbatim; INERT cells are not binds, so the promotion bar is unchanged.
- TCA + latency: AE5 S1/S2/S4 sweeps are the standing cost/latency evidence;
  no new TCA data this cycle (device broker path down) — disclosed.
