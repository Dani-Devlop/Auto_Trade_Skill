# PHASE 3K (v31) — 3K_IA1 DEEP REGIME ATLAS v2 (prereg 7a1a1df BEFORE run, R13)

Owner word: SANDBOX-FIRST DEEP RESEARCH (IA1). Research-only; NO enqueue inside the run; counters untouched.

## DELIVERED
- docs/preregistration/v313k_regime_prereg_ia1.json — committed BEFORE run (7a1a1df); gates
  assert-equal to the v383j IC1 prereg at runtime (no bar movement R10); N=24 pre-declared.
- scripts/v313k_regime_ia1.py — harness (IC1 DiagGMM/features/run_state_gated VERBATIM; NEW HMM leg).
- data/battery/v313k_ia1_atlas.json — 110/110 series atlas, BOTH models (GMM + HMM), dwell+transition.
- data/battery/v313k_ia1_results.json — expectancy + N=24 gated grid + G1-G5 + BH-FDR verdicts.
- data/battery/v313k_ia1_states.npz — full state sequences (5.0MB) for audit/reproduction.

## ATLAS v2 (FULL pre-declared 2024-25 universe: 110 series = 22 symbols x m15/m30/h1/h4/d1)
- GMM leg: IC1 DiagGMM VERBATIM — XAUUSD_d1 dwell 7.38/19.75/18.9 (matches IC1 committed 7.4/19.8/18.9,
  lineage parity confirmed).
- HMM leg (NEW, prereg-declared): hmmlearn 0.3.3 GaussianHMM (diag, min_covar=1e-6, n_iter=100,
  tol=1e-4, random_state=20261219), IS-frozen 70/30, Viterbi decode, pip-installed THIS CYCLE
  (disclosed; IC1 era ran GMM-only with the no-HMM disclosure). XAUUSD_d1 HMM: persistent low-vol
  state (dwell 59.5 bars, self-transition 0.983) + two alternating states (dwell 1.0) — a genuine
  temporal-regime structure the exchangeable GMM cannot express. Neither model privileged.

## REGIME-CONDITIONAL EXPECTANCY (DESCRIPTIVE ONLY — ALL families, BOTH models)
- 591,793/591,793 rows joined (100%): v36m (108,755) + v383j (483,038), 27 families
  (CA..CM, CN..CZ, DB, DC). Zero unjoined rows.
- DEFECTS FIXED (disclosed): (1) v383j IC1 silently dropped DC lead-lag rows via a trailing-'<'
  parse quirk (its committed file joined 14/15 families while the commit claimed 16); (2) CJ rows
  (6,930) were unjoined on the first v2 run (CJ is ALSO a lead-lag family, same '<-' id scheme) —
  fixed BEFORE any results were committed; final run joins 100%.
- Example (CR family, tsmom lineage): GMM s0 +0.768R (n=380) / s1 +0.369 / s2 +0.545 — edge present
  in ALL states (NOT single-state; same conclusion as 3J IC1). HMM s2 +0.682R vs s0 +0.323R — HMM
  temporal states differentiate more, but the pre-declared GATE decides, and it failed below.

## REGIME-GATED VARIANTS N=24 — HONEST ZERO (regime-v2)
- Grid: 2 models (HMM, GMM) x 2 CRCFG configs (base, hc126) x 2 G1 base-pass symbols
  (XAUUSD, XAGUSD) x 3 states. F-3 verdict-completeness: 24/24, zero errors.
- Result: 0 BH-FDR survivors (q=0.10). ALL 24 fail at per_symbol_base_or_min_symbols: state-gated
  d1 slices cannot sustain G1 on BOTH symbols simultaneously (n>=50/WR>=0.55/PF>=1.5/DD<=15 per
  symbol) — same structural lesson as 3J IC1 honest zero #4-regime, now proven for the Baum-Welch
  HMM leg as well. Illustrative slices: XAGUSD GMM s1 n=116 WR .759 PF 13.13 passes G1 alone, but
  its XAUUSD twin fails => pooled stage never reached => no CANDIDATE => no ENQUEUE.
- DECISION (per prereg enqueue_rule): zero survivors => NO Track Y/Z staging; tracks NOT consumed;
  honest zero (regime-v2) documented; U2 vol-gate remains the validated form. Enqueue rule not met.

## HONESTY
Engine v10 UNCHANGED; state gate entry-side only (R15); costs included; counters EXACT 8,125,655
fwd_demo=0 never_summed untouched; prereg-before-run held (R13); gates identical to v383j (asserted
at runtime, R10); parallel per-series fits via the 3K IA5 engine (deterministic, disclosed);
in-run fixes disclosed (CJ parse; first-run unjoined rows) — no results committed mid-fix.
No orders. STOP-after-cycle-1 honored.
