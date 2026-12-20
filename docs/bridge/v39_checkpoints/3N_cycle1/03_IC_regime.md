# 3N_IC1-IC5 — DEEP REGIME RESEARCH + TRACK AD ENQUEUE (cycle-1)

- Owner word: DEEP REGIME RESEARCH; IC2 target 2-3 regime-aware enqueued.
- Prereg: `docs/preregistration/v49_regime_prereg_nc.json` (sha16 8baf3e2a0a1ce901,
  commit 6567a11 BEFORE run, R13). Run: `data/battery/v49_nc_regime.json`.
- Spec: `data/preregistration/trackad_cells_v49.json` (sha16 df66400fd5c96e27).

## IC1 — regime atlas (deterministic addendum, descriptive)

- ADX-state atlas committed in the run artifact (`state_atlas_addendum`): XAUUSD
  h1 / XAGUSD h1 trend-state and range-state fractions + dwell medians/p90/max.
- Frozen 3K GMM+HMM atlas states remain READ-ONLY (no refit — 3L IC1 carried);
  the descriptive finding (metals h1 regimes transient, allocation should key
  h4/d1 + transition timing) is carried verbatim.

## IC2 — regime-aware variants (target 2-3 => 2 = TARGET MET)

- NEW class: deterministic ADX-state transition-timing gating (rolling ADX14
  pctile(300); trend/range states; fresh 1<=age<F / stale age>=F; F in {4,12})
  — same transition-timing CLASS as 3M MC but a DIFFERENT state variable
  (trend-strength vs volatility; novelty disclosed, no gate re-shop R10).
- N=48 (6 bases x 2 states x 2 modes x 2 windows), BH alpha 0.05 across ALL 48.
- **2 BH-FDR survivors**:
  - RD1range_stale_F4-V10-017850 (XAGUSD h4): n=50 PF 20.38 (4.1x base 5.00),
    cost2x PF 17.44, DD 0.78
  - RD1trend_fresh_F12-V10-024378 (XAGUSD m30): n=61 PF 5.84 (1.31x base 4.46),
    cost2x PF 5.65, DD 1.03
- Track AD staged: 2 cells TRACKAD-001..002, mechanical order, UNBOUND
  (lesson-26). **IC2 target 2-3 => 2 = TARGET MET (no shortfall this cycle).**

## IC3 — transition analysis (carried + fed)

- 3L IC3 vol-break lead-lag lift 2.6-6.0x carried verbatim; the ADX-state
  fresh/stale survivors ARE the transition-timing application of that finding
  (fresh = just-transitioned state trades).

## IC4 — persistence study

- Deterministic ADX-state dwell distributions committed (atlas addendum):
  median/p90/max dwell per state per symbol — informs regime-conditional
  allocation (descriptive only).

## IC5 — regime-conditional portfolio

- Full regime-conditional correlation computation remains UNCOUNTED this cycle:
  the 15 device ledgers still have zero 20-overlap-day coverage (rho 0.0, IE2),
  and AD/AC are UNBOUND n=0 — any regime-conditional correlation matrix would be
  fabricated from empty data. HONEST DEFER with unlock condition: first device
  bind + >=20 overlap days. (3L/3M precedent carried; no fabrication.)

## Enqueue wiring + pins

- Executor patch mirrors Track AB exactly (rnc.state_age_cache + keep shared);
  pins: registry-sync track_ad=2 EXPECTED_TOTAL 226->228; alerts counted-set +
  track_ad; tg_daily AD line; production check composition 242->244; rotate-verify
  242->244; 10 test files 242->244 + EXPECTED_TOTAL 226->228.
- Canonical suites: **pytest 488/0 (483+5 AD) + paths 7/7 + merge 16/17 (same
  disclosed skip)**. Composition 242 -> **244**. Track AD UNBOUND n=0.

Counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; no orders.
