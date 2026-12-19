# 3J IC1 — REGIME ATLAS v2 + DWELL/TRANSITION + STATE-GATED U2-CONFIG VARIANTS

generated_utc: 2026-12-19T15:50:00Z. Prereg v383j_regime_prereg_ic1.json committed BEFORE run
(R13; commit eafe1ab + structure-fix commit — gates dict added machine-readable BEFORE any
results existed, semantic content unchanged, disclosed). Harness: scripts/v383j_regime_ic1.py
(v36m IB2 clone, methodology VERBATIM: DiagGMM k=3 diagonal EM IS-frozen 70/30, features
[vol=ATR14/price, adx14, |ret24|], descriptive vol-ordered states, no Baum-Welch/HMM claimed —
GMM leg of the instruction's HMM/GMM with dwell+transition reporting).

## Atlas (40 symbol-tf series underlying the v383j IB1 rows)

- Full atlas committed: data/battery/v383j_ic1_atlas.json (state shares, feature means,
  transition_counts, transition_probs_rownorm, dwell_stats per series).
- U2 symbols (d1): XAUUSD shares s0/s1/s2 = 0.154/0.506/0.302, dwell mean 7.4/19.8/18.9 bars,
  persistence diag 0.865/0.949/0.952. XAGUSD: dwell 9.0/13.8/19.3, diag 0.889/0.930/0.948 —
  states are persistent (days-scale regimes), low-vol state s0 is the shortest-lived.

## Regime-conditional expectancy (ALL 16 v383j families, research-only)

Per-trade rows joined to state-at-entry (483,038 trades). Highlights (n>=20 per state):
- **CR (tsmom, the ENQUEUE family): positive in ALL states — s0 +0.768R (n=380),
  s2 +0.545R (n=1080), s1 +0.369R (n=1406)** — strongest in the LOW-VOL state; the edge is
  not concentrated in a single exploitable state.
- Positive best-state: CP +0.065 (s2), CX +0.093 (s1), CQ +0.038, CY +0.050, CO +0.028,
  CN +0.012, CU +0.043 — small-magnitude, within honest-zero norms.
- Negative best-state: CS -0.083, CT -0.125, CW -0.047, CZ -0.041, CV -0.024, DB -0.021.

## Regime-gated variants (N=12, prereg grid: 2 ENQUEUE configs x 2 base-pass symbols x 3 states)

- Gate = state-at-entry REPLACES the vol-gate (v36m precedent verbatim); base tsmom registry
  verbatim; G1-G5 identical; BH-FDR q=0.10 over all 12.
- Result: 6 configs, **0 candidates, 0 BH-FDR survivors** (all 6 FAIL at
  per_symbol_base_or_min_symbols) — honest zero #4-regime. State-gating ALONE does not lift
  the variants over the bar; the U2 configs' pre-registered vol-gate remains the validated
  form. No Track U3 staging (enqueue rule not met — honest).
- F-3 fix carried + verdict-completeness assert PASSED (6 == 6).

## Artifacts

- data/battery/v383j_ic1_atlas.json / v383j_ic1_results.json (committed)
- Prereg docs/preregistration/v383j_regime_prereg_ic1.json; harness scripts/v383j_regime_ic1.py
- v36m_regime_ib2.py latent F-3 audit: committed v36m regime results 66/66 verdict-complete
  (bug never triggered historically); v36m script fix included in the IB1 F-3 commit lineage
  (disclosed in 3J_IB1_mining.md).
