# 3M_IA2 — REGIME ATLAS v4 (dwell-age gating) — HONEST ZERO (prereg committed BEFORE run)

Generated: 2026-12-19T18:30:00Z (UTC). Owner word: AUTHORIZE REGIME ATLAS V4. Device dark
(~31h) — sandbox-first. Counters EXACT 8,125,655 / fwd_demo=0 / never_summed; no orders.

## WHAT RAN
- Prereg: docs/preregistration/v33_regime_prereg_ia2.json (committed BEFORE run, R13).
- NEW hypothesis class: DWELL-AGE gating — ref_state_age(day D) = consecutive days
  ending at D in the same reference state; fresh (<5d) vs mature (>=5d), k=5 pinned
  zero-dof. Same FROZEN reference (XAUUSD_d1 gmm+hmm, sha16 2db0980e7130ae1f, NO refit;
  3L IE1 lineage). Semantics verified leak-free in the 3M IA0 remediation analysis
  (signal bar day-D gated by day-D state; entry at D+1 00:00 = completed day).
- Grid: 2 models x 2 cfgs (base/hc126) x 3 states x 2 age-classes = **N=24** pooled
  POOLEDMETALS variants. Gates v383j ladder VERBATIM (asserts passed); G5 perm 1000
  seed 20261219 + BH q=0.10 over ALL 24. F-3: **24/24 verdicts COMPLETE**.

## RESULT — HONEST ZERO
- **0 survivors** (Track X gmm: 0; Track Y hmm: 0). Fail stages: 18
  per_symbol_base_or_min_symbols (the age-class split thins per-symbol slices below the
  n>=50 G1 bar), 6 pooled_n (pooled rows < 200 after the age mask).
- Tracks X/Y NOT consumed (prereg enqueue rule verbatim). No staging commit.
- Interpretation guard (disclosed): dwell-age conditioning is a strictly finer slice of
  an already-strict pooled gate — the honest-zero outcome is a sample-size consequence
  as much as an edge absence; both disclosed without spin.

## DESCRIPTIVE DELIVERABLES (R65)
- Dwell/transition refresh from the FROZEN sequences (no refit): GMM mean dwell 15.6d
  (median 6.0, p90 51.6, 40 runs; state shares 0.154/0.506/0.302); HMM mean dwell 2.5d
  (median 1.0, p90 1.0, 251 runs — near-iid switching).
- Regime-conditional expectancy for ALL families: **591,793 rows joined** across 27
  families (CA..CM + CN..DC committed mining-row ledgers) vs both models' states,
  fresh/mature split per state — n + expectancy_R per cell committed in
  `data/battery/v33_ia2_atlas_results.json`.
