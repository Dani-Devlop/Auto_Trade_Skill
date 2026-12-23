# WC OVERFITTING DEFENSE — v49.1 cycle-1 (owner word: OVERFITTING DEFENSE)
Prereg committed BEFORE run: docs/preregistration/v49_wc_overfitting_defense_prereg.json
sha16 d87e853abf0dee05 (commit 77fe2c8 — VE2 sequencing lesson applied). Sandbox-side
compute (R101). Diagnostics ONLY: NO enqueue/promotion/bar movement (R10/R25/R140);
FULL B6 bar remains THE promotion gate.

## WC1 CPCV/PBO (CSCV S=16, ALL C(16,8)=12870 combos, per-day R matrix)
- AK universe (N=1024, 7 bases x 16 K-tags x 4 ks): PBO = 0.0713 (< 0.5 PASS leg).
- AJ universe (N=1024, 16 bases x 16 J-tags x 4 ks): PBO = 0.0342 (< 0.5 PASS leg).
- REPLAY PARITY: per-cell n/exp_R/PF recomputed from registry bases + shared
  fam_cond == committed mine results with 0 mismatches in BOTH universes (2048
  cells) — deterministic miner replay parity evidence (WA5-adjacent).

## WC2 Deflated Sharpe (dual variant, disclosed)
- SR0 null on the prereg-LITERAL universe (n>=2) is noise-dominated (tiny-n cells
  with near-degenerate std produce SR up to 22,914; disclosed verbatim — the
  pathological tail IS the finding). Primary = n>=50 universe (frozen survivor
  gate; 148 cells AK / 148-class AJ) for comparable horizons:
  - AK: SR0 0.7394; survivor median SR edge = -0.2218 (NEGATIVE — leg FAIL);
    median DSR probability 0.0578.
  - AJ: SR0 0.6761; survivor median SR edge = +0.1118 (leg PASS);
    median DSR probability 0.7962.

## WC3 Hansen SPA + White RC (stationary bootstrap L=5, B=500, seed 20261223)
- AK: SPA upper/consistent/lower = 0.0120 / 1.0000 / 0.0000; White RC survivors
  p = 0.7520. AJ: 0.0100 / 1.0000 / 0.0000; RC p = 0.6160.
- CONSISTENT SPA FAILS in both universes (1.0 > 0.05): after recentering, the
  universe max-stat is NOT distinguishable from luck — the strongest defense leg
  and it FAILS. Honest.

## WC4 Regime robustness (pre-declared diagnostic: d1 ATR14 tercile x d1 EMA20
slope sign, 6 buckets; STABLE iff >=4 buckets with n>=5 and consistent sign)
- AK survivors: 5/29 stable-diagnostic. AJ survivors: 0/9 stable-diagnostic.
- Diagnostic only (not a gate); low stability disclosed verbatim.

## WC5 Stationarity (rolling w=40% n, step 20% n)
- Median exp_R sign flips: AK 0 / AJ 0 (within windows); drift values per survivor
  in data/battery/v49_wc_overfitting_defense.json (universes[*].wc5_stationarity).

## WC6 PROMOTION GATE TABLE (PBO<0.5 AND deflated_edge>0 AND SPA<0.05)
- AK: PBO leg PASS / deflated leg FAIL (-0.2218) / SPA leg FAIL (1.0000) => FAIL.
- AJ: PBO leg PASS / deflated leg PASS (+0.1118) / SPA leg FAIL (1.0000) => FAIL.
- G/L2/E/H34/AC/AD/AG: SERIES-PENDING (per-trade R-series require re-running each
  track's bespoke miner; not scored as pass/fail — honest; listed for future cycles).
- CONSEQUENCE (honest, no bar movement): the AJ/AK selection classes DO NOT clear
  the full WC6 defense table; this STRENGTHENS R113 confirmatory requirements and
  the trust ladder's caution; the B6 forward bar (n>=30 + WR>=55/PF>=1.5/DD<=15/
  >=200 occ/>=2 sym & >=2 regimes + C3) remains the ONLY promotion gate (R10/R25).
  NO cells retired by WC (R140: retirement needs live-gate cross or owner word).
