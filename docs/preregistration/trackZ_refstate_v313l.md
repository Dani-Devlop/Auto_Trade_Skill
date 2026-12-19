# Track Z — GMM reference-state metals (v313l IE1 STAGING SPEC, frozen)

Status: STAGED+ENQUEUED (R45: gate-passing + computable). Prereg:
docs/preregistration/v313l_regime_prereg_ie1.json (commits 13f14a6 + amendment c21b26b,
committed BEFORE run R13). Run output: data/battery/v313l_ie1_pooled_results.json.
Owner word: DEEP RESEARCH (REGIME + PORTFOLIO + MINING), PHASE 3L v31.

## Cells (2)
| id | symbol | tf | family | gate |
|---|---|---|---|---|
| TRACKZ-001-GS2-XAUUSD | XAUUSD | d1 | tsmom_daily__p0__R4__long | ref-state==2 |
| TRACKZ-002-GS2-XAGUSD | XAGUSD | d1 | tsmom_daily__p0__R4__long | ref-state==2 |

## What fired (research evidence, staging rationale ONLY)
- NEW hypothesis class v3 (addresses the 3K honest-zero failure mode "per-symbol state
  slices cannot sustain BOTH-symbols gates"): ONE market-wide reference state series
  (XAUUSD_d1) gating a POOLED evaluation across the two G1 base-pass metal symbols.
- Grid N=12 (2 models x 2 CRCFG configs x 3 states x POOLEDMETALS), F-3 12/12 complete.
- Gates v383j ladder VERBATIM (R10 asserts passed): both survivors' per-symbol slices pass
  G1 (XAUUSD n=120 WR .7333 PF 10.1796 DD 6.81 / XAGUSD n=108 WR .8333 PF 23.6509 DD 7.77),
  pooled n=228 WR .7807 PF 15.0630 exp_R +2.3795, ADX classes trend 156 / range 53,
  OOS n=127 PF 8.5452 WR .7008, sign-flip p=0.000999, BH-FDR q=0.10 reject over ALL 12.
- Survivors: RG3-GMM-base-POOLEDMETALS-long-s2 + RG3-GMM-hc126-POOLEDMETALS-long-s2.
  LINEAGE DISCLOSED: both are ONE underlying strategy (tsmom d1 long metals + GMM
  ref-state s2) with two exit variants => staged as ONE candidate family (2 cells),
  NO inflation. HMM leg: zero survivors (Track Y NOT consumed).

## Frozen entry gate (computable, no on-device refit, no lookahead)
- Params PINNED: data/scenarios/trackz_gmm_ref_v313l.json (sha16 a7b30f6e7a85f0df):
  features [atr/c, adx14, |ret24|], normalization mu/sd (IS 2024-25 XAUUSD_d1), GMM
  weights/means/vars (z-space), state remap (vol-ordered), keep_state=2.
- Assignment formula = argmax DiagGMM._log_resp EXACTLY (per-component log-det REQUIRED;
  in-cycle self-catch disclosed: dropping it mismatches predict on 48/601 finite bars —
  caught by parity test BEFORE any counted trade existed).
- Provenance: refit reproduces the frozen 3K artifact v313k_ia1_states.npz
  (sha16 2db0980e7130ae1f) 625/625 — deterministic (seed 20261219), re-verified by
  tests/test_v313l_trackz.py::test_state_sequence_parity_vs_frozen.
- Reference series on device = XAUUSD d1 forward store (load_forward_series); entry-bar
  mapping = searchsorted right-1 (state at-or-before entry ts; XAGUSD entries map to the
  XAU state at-or-before); state -1/missing = entry dropped (conservative, disclosed;
  fail-closed on missing reference series).
- KNOWN variance (disclosed): broker d1 bar boundaries are server-time based while the
  params were fit on the histdata 2024-25 store — the model is pinned but feature grids
  may differ slightly at boundaries; assignment remains deterministic and trailing (no
  lookahead). Same variance class as every track computed on device features.

## Governance (unchanged, verbatim)
- Own forward_start UNBOUND (lesson-26 mechanical bind): TRACK_Z_FORWARD_START_UTC=None;
  binds at the FIRST post-patch device cycle observed verbatim in executor.log; nothing
  before that ts counts; never retroactive.
- Per-cell verdict gate n>=30 + FULL B6 bar + C3 PBO-aware gate + R14 rider UNCHANGED
  (R10; the pooled research numbers were the STAGING rationale — forward accrual and
  verdicts are PER-CELL).
- Entry-side only (R15); exits unchanged; no learned weights on device (pinned params
  only); never summed with the historical 8,125,655 replays; counters namespace
  track_z_* (cells/trades/bound/note).
- Composition: executor 59 scenarios total (43 counted-family set incl. Z 2 + 16
  staging t/t2/u2); registry-sync EXPECTED updated; alerts counted-set + Z label;
  integrity monotonic baseline track_z 0; rotate-verify harness composition 55 counted
  tail (53 pre-3L + 2 Z).
- NOT a promotion (R25): staging != promotion; CONNECT MT5 remains gated by pass-set>0;
  R50 fire-on-live-cross only; no orders (R1); rc=7 LOCKED.
