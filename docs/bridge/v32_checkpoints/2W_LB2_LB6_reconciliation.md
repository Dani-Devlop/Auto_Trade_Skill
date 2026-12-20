# 2W LB2-LB6 RECONCILIATION (verified against ACTUAL HEAD, no re-run inflation)

Generated: 2026-12-20T08:40Z. Rule: where a v32.1 LB item is already delivered at
HEAD by a later-committed phase, this cycle VERIFIES the committed artifact and
cites it (R54 no-inflation); no duplicate run is manufactured. Gaps disclosed.

## LB2 REGIME-CONDITIONAL VARIANTS — DELIVERED AT HEAD (3M IA2, honest zero)

- Owner words v32.1: "HMM/GMM regime clustering (dwell-time+transition) on corrected
  data; regime-conditional expectancy for ALL families; regime-aware variants that
  pass gates => enqueue; target 1-2".
- HEAD evidence: prereg 95b3c4d (BEFORE run R13) + run df5d533 =
  data/battery/v33_ia2_atlas_results.json:
  - NEW dwell-age gating class (fresh <5d / mature >=5d, k=5 zero-dof) on the FROZEN
    XAUUSD_d1 GMM+HMM reference states (sha16 asserted, NO refit), grid 2x2x3x2 = N=24
    pooled POOLEDMETALS, gates VERBATIM (G1/G2/G3/G4/G5 perm 1000 + BH q=0.10 over ALL 24).
  - VERDICT: 0 BH-FDR survivors (honest zero allowed by the prereg enqueue rule;
    tracks X/Y NOT consumed; fail-stage breakdown committed: 18 per_symbol_base_or_min_symbols
    + 6 pooled_n — the age-class split thins slices below G1 n>=50 / pooled n>=200).
  - DESCRIPTIVES delivered: dwell/transition refresh (GMM mean dwell 15.6d / median 6.0 /
    p90 51.6, run shares .154/.506/.302; HMM mean 2.5d near-iid) + regime-conditional
    expectancy for ALL families = 591,793 rows joined across 27 family ledgers vs BOTH
    models' states fresh/mature (committed in the same artifact).
- 2W verdict: LB2 target "1-2 enqueued" NOT met — HONEST ZERO stands (sample-size
  consequence of a finer slice under an already-strict gate, disclosed verbatim at 3M;
  no spin, no bar movement). Further regime-variant mining requires NEW hypothesis
  authorization (owner word) — not self-granted.

## LB3 MICROSTRUCTURE V2 — DELIVERED AT HEAD (3M IB1, Track X enqueued)

- HEAD evidence: prereg 49fc4fb (BEFORE run R13) + run fb26465 =
  data/battery/v33_ib1_micro.json:
  - 24 crypto bases (BTCUSDT/ETHUSDT h1 first-12-by-id mechanical) x 5 device-computable
    families = N=240 eligible + BH alpha 0.05 => 2 BH-FDR survivors (MC funding-bottom-
    tercile on BTCUSDT h1 atr_trail_trend__p1__R3__short: LOSING base PF 0.9536 -> filtered
    PF 1.8371 expR +0.5564 cost2x 1.521 p_t 9.7e-05) => TRACK X ENQUEUED (2 cells, spec
    sha16 eb83f02dc71769c5, executor _track_x_keep funding-file-based, parity EXACT).
  - Computability disclosure verbatim: device stores 6 cols (NO taker) => taker/OBI
    families RESEARCH-ONLY never staged; TRUE multi-tenor funding term structure NOT
    computable in-repo (single-series 3-obs slope proxy MD).
- 2W verdict: LB3 target met (2 enqueued, at the threshold); taker/OBI depth stays
  device-gated (disclosed).

## LB4 PARALLEL EXECUTION — DELIVERED AT HEAD (v36k HB2)

- HEAD evidence: scripts/v36k_parallel_mine.py + data/battery/v36k_parallel_bench.json:
  1.40x on 2-vCPU sandbox (grid N=150, sequential 4.72s vs parallel 3.38s), parity
  sequential==parallel==committed-HB1 TRUE, verdict assembly not repeated.
- Owner target "2-4x on 8-core": the sandbox has 2 cores — 8-core verification is
  PENDING_DEVICE_RUN (bench committed with --workers 8 path). Honest, disclosed.

## LB5 MEMORY OPTIMIZATION — DELIVERED AT HEAD (3K IA5)

- HEAD evidence: scripts/v313k_engine.py (npy-cache + memmap lazy loading: parse ONCE
  via v10 semantics, later loads = np.load(mmap_mode='r') views) +
  data/battery/v313k_engine_bench.json (B1 parse-load serial vs parallel-parse vs warm
  memmap; B2 replay parity metrics EXACT; B3 GMM-EM; 2 reps reported verbatim, no
  min/median selection; machine nproc=2 honest ceiling).
- 2W verdict: delivered (lazy loading + memory-mapped arrays + committed benchmarks).

## LB6 ACCURACY HARDENING — DELIVERED AT HEAD, RE-VERIFIED THIS CYCLE

- Owner target ">=400 tests": canonical suite = 463 passed / 0 failed THIS CYCLE
  (458 at 3M FINAL + 5 new test_v321_trackag.py from LB1 staging), plus paths suite
  7/7 and merge suite 16/17 (same disclosed skip: t6 context dir is device-fetch-only).
- Edge-case coverage present in-repo: test_v313k_edge.py, floating-point/NaN guards in
  engine primitives, fail-closed patterns throughout (None => drop), exact-stamp asserts,
  np.bool_ truthiness lesson carried in every filter call-site.
- Secret scan CLEAN (1941 tracked files) this cycle.

## GAPS / DEVICE-GATED (disclosed)

- LB2 honest zero (no enqueued regime variants) — NEW variant classes need owner
  authorization (AUTHORIZE NEW HYPOTHESIS) to avoid p-hacking via re-mining.
- LB3 taker/OBI persistence + term-structure slope: device-computability blocked
  (6-col store, single funding series) — disclosed at 3M, unchanged.
- LB4 8-core 2-4x benchmark: PENDING_DEVICE_RUN.
- LB1 G/T/H34 full-depth variants: PENDING_DEVICE_SYNC (prereg disclosure verbatim).
