# v38 AD2/AD4 — G/L2 DEEP ATTRIBUTION + DEEP ANALYSIS (checkpoint 02)

Owner words: FOCUS ON G/L2; DEEPEN ATTRIBUTION. Diagnostic/informational ONLY —
no promotion, no bar change, no forward-count impact. PASS SET=0. No orders.

Scripts: `scripts/v38_ad2_g_deep.py`, `scripts/v38_ad2_l2_deep.py` (committed).
Artifacts: `data/battery/v38_ad2_g_deep.json`, `data/battery/v38_ad2_l2_deep.json`.
Verdict criteria were PRE-DECLARED in the script docstrings (committed before running).
SHAP library not installed (R6 wheels-only device; reproducibility) — attribution uses
three SHAP-substitute lenses disclosed verbatim: (a) pinned-logit standardized
contributions, (b) single/pair neutral-feature ablation, (c) v34 OOS permutation
importance (carried).

## 1. Track G (TRACKG-001 XAUUSD + TRACKG-002 XAGUSD, pinned v32 meta-label theta 0.55)

Rebuild: engine-exact v34 frame reuse; filtered OOS pooled n=976 (XAU 479 / XAG 497)
matches v32 gate artifacts 1:1 (carried verification).

Pooled OOS: base n=4910 WR 54.60% PF 1.4089 expR 0.5388 DD 36.83% ->
filtered n=976 WR 63.52% PF 2.2372 expR 1.0941 DD 8.88%.

**VERDICT (pre-declared, pooled): ROBUST — all 5 criteria PASS:**
- c1 terciles PF t1 3.083 / t2 1.847 / t3 2.170 (n 311/320/345, all >=1.3) PASS
- c2 pinned rolling folds PF 3.29/3.60/1.76/1.62/2.56/1.87 — 6/6 >= 1.0 PASS
- c3 block-20 bootstrap PF CI95 [1.64, 3.08] (low > 1.0) PASS; expR CI95 [0.68, 1.50]
- c4 top-5 gross-win share 4.27% (<= 35%) PASS; PF ex-top-5% 1.649; PF ex-best-session 1.854
- c5 theta band [0.50..0.60] PF 1.90/1.95/2.24/2.69/2.68 (all >= 1.3) PASS

Regime-conditional: PF r0 2.301 (n=214) / r1 1.923 (n=365) / r2 2.487 (n=397) —
edge present in ALL THREE ADX regimes => NOT regime-dependent.
Robust vs fragile: **ROBUST**. Weaknesses disclosed: max consecutive losses 13,
R-trough -10.7R (streak risk -> sizing, R15), OOS DD at pinned rung 8.88%.

Feature attribution (NEW):
- `rsi_gap` dominates: abs contribution share 0.595 (XAU) / 0.721 (XAG);
  neutral ablation dExpR -0.940 (XAU) / -1.133 (XAG) per kept trade and
  -454/-497 kept trades. The oversold-entry gap IS the primary edge carrier.
- `htf_slope_h1` second: share 0.160/0.202; ablation changes kept n by
  -122/-223 (mainly a volume filter) with small ExpR delta on XAU.
- `regime_adx`/`session`/`vol_ratio_atr` minor (shares <= 0.13 each).

Optimal conditions (informational): edge spans all sessions/terciles/regimes;
concentration analysis shows a BROAD edge (top-5 trades only 4.3% of gross win).

## 2. Track L2 (TRACKL2-001-HTF-XAUUSD = V10-017853 + h1 EMA50 slope==+1 overlay)

Reproduction gate (v35 AB2 protocol verbatim, pre-declared): base_oos n=187 PF 1.454,
filt_oos n=147 PF 1.9390 — rebuilt EXACT (n 187/187, 147/147; PF 1.454/1.454,
1.939/1.939). Engine-exact confirmed.

**VERDICT (pre-declared): PARTIAL** — (1) repro PASS, (2) kept PF 1.939 > base 1.454
PASS, (3) direction PASS: dropped set (n=40, 21.4% of OOS) is WR 40.0% / PF 0.2747 /
expR -1.0222R — the overlay removes precisely the losing context. BUT:
(4) kept block-20 expR CI95 [-0.134, 1.940] — lower bound <= 0 FAIL (n=147,
max 9 consecutive losses, R-trough -22.89R), (5) pinned folds PF>=1.0 in 4/6
(fold1 PF 0.28, fold5 PF 0.67) FAIL.

Honest reading: overlay economics VALIDATED (kept 1.939 vs dropped 0.27), stability
NOT proven at n=147. This is exactly what the forward n>=30 gate is for; the
promotion dossier must carry the CI/fold weaknesses verbatim. No tuning (R15/R24).

Full-history secondary view: base n=713 PF 1.4872 -> kept n=515 PF 1.7881 (informational).

COT buckets (kept OOS): ALL 147 trades in COT z [-1, 0) bucket — consistent with the
v37 finding that gold COT z ran negative Oct2025->Dec2026; L2 accrues INSIDE the
negative-z regime (disclosure: no positive-z forward history exists yet).

EMA variants (STRICTLY informational, NOT a param search, frozen cell unchanged, R15):
kept PF ema20 2.170 / ema50 1.939 (frozen) / ema100 2.263 / ema200 2.136 /
level(50>200) 1.615 — slope family broadly similar; no action.

## 3. AD4 answers (walk-forward stability / param sensitivity / regime-conditional)

- G: fold-stable (6/6), theta-stable across a +/-0.05 band, regime-uniform =>
  ROBUST (not regime-dependent). R14 rider applies at promotion: family PBO 0.705
  (B4) -> n>=300 + deflated metrics required before any promotion reading.
- L2: overlay direction-validated but fold/CI-unstable at n=147 => REGIME/STABILITY-
  DEPENDENT evidence; forward accrual + n>=30 gate is the decisive test.

PASS SET=0. No orders. Next: AD3 NEW MINING.
