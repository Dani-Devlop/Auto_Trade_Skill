# YF1-YF8 RESEARCH EXPANSION (R154) — v51.1 cycle-1

Owner word: RESEARCH EXPANSION. Prereg committed BEFORE any run (R13):
v1 sha16 a9362d68a1400e90 (9810787) — **ABORTED PRE-RUN** by the mechanical
tag-collision proof (Q-series taken by v33 prior prereg; ZERO data produced,
WH2 v1 precedent); v2 sha16 **8f46abb730d4d64c** (3fb310c) = B-series BA..BP,
mechanically FREE vs 228 prior tags across BOTH prereg dirs. Sandbox-side
compute (R101). Enqueue = INERT staging ONLY; binding = owner word (lesson-26).
Artifacts: data/battery/v51_yf_research_runs.json + three spec files.

## YF1 VE2 CLOSURE RE-RUN — 2 BH SURVIVORS + MACHINERY-DRIFT DISCLOSURE
- N=96 (WH1 grid VERBATIM: vol_pct_rank realized-vol terciles x 2h freshness),
  gates VERBATIM (+shuffle leg) => **2 BH-FDR survivors**:
  RVOL-vol_lo-fresh-V10-024378 (n=100 wr .66 PF 5.4729 exp_R 1.5784 dd 1.76
  p_t 0.0) and RVOL-vol_hi-fresh-V10-024378 (n=113 wr .708 PF 5.3837 exp_R
  1.2756 dd 1.31 p_t 0.0).
- **DRIFT DISCLOSURE (verbatim)**: the carried v49.1 WH1 artifact shows ALL 96
  rows filt n=0 — the state never evaluated on ANY row in that run's
  environment => the carried "VE2 honest zero / R134 closure" was a
  **COMPUTABILITY ZERO**, not an edge absence. The current canonical machinery
  computes states and yields the 2 survivors. The R134 closure claim is
  AMENDED: the VE2 grid was never validly tested until this run. The prereg
  declared "any non-zero survivor disclosed verbatim" — done.
- Staged INERT: data/preregistration/trackat_cells_v51.json sha16
  e9ce7255136a4c21 (2 cells; predicates = scripts/v51_regime_rvol.py SHARED
  module; drift disclosure embedded in the spec).

## YF2 B-SERIES MINING N=1024 — 18 BH SURVIVORS => Track AS STAGED
- 16 NEW families BA..BP (constructions documented in the module docstring;
  zero tag collision proven mechanically) x 16 bases (8 crypto + 8 metals/FX,
  mechanical first-30-ids max-OOS selection) x 4 ks; frozen gates VERBATIM +
  shuffle 1234 + t-test + BH-FDR alpha 0.05 => **18 survivors >= target 10
  MET** (6 families BL/BP/BE/BJ/BA/BM x 10 bases; wr .37-.70, PF 1.63-5.36,
  cost2x PF 1.53-4.62, p_t 0-7.4e-4).
- FIRST CRYPTO-BASE SURVIVORS in campaign history: ADAUSDT (V10-001338 x3),
  BNBUSDT (V10-000195), BTCUSDT (V10-000582), DOTUSDT (V10-000202 x3),
  LINKUSDT (V10-000119 x3) — the crypto d1/h4 resample derivation made the
  registry crypto bases battery-computable (declared BEFORE run).
- Staged INERT: data/preregistration/trackas_cells_v51.json sha16
  c8939121535e2e80 (18 cells, mechanical enumeration order; predicates =
  scripts/v51_families_q.py SHARED module, parity by construction).
- R125 rider disclosed: SPA/ADA defense for AS/AT runs at the NEXT defense
  cycle BEFORE any binding (same discipline as AO/AQ).

## YF3 ER-REGIME REFINEMENT — HONEST ZERO
- Kaufman efficiency-ratio(20) terciles x dwell N=96 (NEW state variable vs
  WH3 adx-pctile): 0 gate-passers / 0 BH survivors (genuine zero — states
  computed on all bases; disclosed).

## YF4 FUNDING GATES — HONEST ZERO (+ honest computability note)
- FA/FB/FC/FD (bottom/top tercile, sign, |z|) x 2 ks x 6 funding-covered
  registry bases N=48: **0 BH survivors** (funding state computed from
  funding_history_v10.json; genuine gate-failure zero — funding gates do NOT
  improve these bases at the frozen bar).
- OBI/depth/term-structure: NOT-COMPUTABLE (R45 carried; no data).
- Taker: data/altdata/taker covers BTC/ETH m5 2024-01..2025-06 ONLY — the
  battery OOS window (2026H2) is outside the taker coverage => taker gates
  NOT-COMPUTABLE on the OOS rows (honest, no surrogate).

## YF5 CROSS-ASSET + SEASONALITY + EVENT — HONEST ZERO
- Cross BTC-lead (9 crypto bases x 2 ks = 18) + seasonality (16 bases x 6
  bands x 2 dow = 192) + funding-flip events (6 x 2 = 12) => N=222,
  **0 BH survivors** (honest zeros; bases/bands mechanically distinct from
  WH5).

## YF6 ML META-LABEL (R118) — GATE PASS => Track AU STAGED (pinned weights)
- Triple-barrier labels on V10-000827 (DOGEUSDT, max-OOS crypto base per
  mechanical rule) OOS rows: n=2,061 usable; purged 5-fold CV (2-slot embargo)
  AUC **0.6470**, folds [0.6643, 0.6407, 0.5516, 0.7201, 0.6585] — 5/5 folds
  >= 0.55 => prereg gate (AUC>=0.60 AND >=3/5 folds) **PASS**.
- Staged INERT: data/preregistration/trackau_cells_v51.json sha16
  2ecb5b40d776eafe — LR weights PINNED (deterministic full-batch fit on all
  usable rows; Track G/K no-on-device-fit precedent), features frozen
  (6 features, all device-computable), entry rule prob>=0.5.
- Caveat VERBATIM: the model fit uses the same OOS rows it filters
  (in-sample fit disclosed; the purged-CV AUC is the OOS-honest metric).

## YF7 ENSEMBLE VALIDATED-ONLY (R148) — PASS => RESEARCH ARTIFACT ONLY
- Members = confirmatory-validated only: TRACKAQ-001 (S1 perm_p 0.0000) +
  TRACKAD-001/002 pooled (S3 perm_p 0.0000) + TRACKAK-008 (WH8 perm_p 0.0000);
  pooled OOS rows deduped by (ts,side) => **n=211 PF 11.3955 p_t 0.0, frozen
  gates ALL PASS + BH(1) survivor**.
- DISPOSITION VERBATIM: RESEARCH ARTIFACT ONLY — AP stays HELD (owner word);
  no new information beyond the members (R118 caveat carried); binding =
  owner word.

## YF8 CONFIRMATORY CARRY OWN-ALPHA (R113) — HONEST ZERO (gates FAIL)
- Single pre-registered hypothesis (funding-tercile carry, 6 symbols, 24h
  horizon, carry accrued, 0.10% cost, 1R:=1%): **n=8,782 trades; PF 0.9195;
  expR -0.1007%/trade; DD 73.11%; perm_p 0.0083** (sign-flip 10k seed 20261224).
- VERDICT: **FAIL** — the frozen descriptive gates (PF>=1.5, expR>0, DD<=15%)
  all FAIL despite the low perm_p (small negative mean, huge n => the perm
  test rejects zero-mean but the EDGE IS NEGATIVE-NET-OF-COSTS and untradeable
  at this bar). Disclosed verbatim; NO enqueue; no bar movement; the funding
  timestamp unit fix (epoch-ms -> epoch-s) was made BEFORE the first
  successful YF8 evaluation (the initial n=0 pass was a computability bug,
  fixed pre-verdict; disclosed).

## Honesty
- Honest zeros: YF3, YF4, YF5, YF8 — disclosed verbatim.
- Staging INERT everywhere; NO executor patches; composition UNCHANGED 299;
  binding = owner word; counters untouched; no orders.
- Determinism: the whole batch re-ran twice with identical results
  (453s/458s; survivors identical).
