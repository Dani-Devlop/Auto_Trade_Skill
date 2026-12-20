# PHASE 3M (v38) cycle-1 — MC1-MC4 DEEP REGIME RESEARCH

- generated_utc: 2026-12-20T11:55:00Z
- owner word: DEEP REGIME RESEARCH — target 2-3 regime-aware enqueued

## MC1 REGIME ATLAS (deterministic addendum committed with the run)

- NEW class prereg e9110f2f757aeff3 (commit bcc63dd BEFORE run, R13): deterministic rolling ATR14 pctile(300) states on own h1 (state -1 lo / +1 hi / 0 neutral; age = consecutive same-state run).
- State atlas (descriptive, committed in `data/battery/v48_mc_regime.json` -> state_atlas_addendum): XAGUSD h1 hi-frac 0.361 / lo-frac 0.334 / neutral 0.305, median dwell hi 12 / lo 9, p90 dwell 67/40, max dwell 180; XAUUSD h1 hi 0.350 / lo 0.354 / neutral 0.296, median dwell hi 13 / lo 10, p90 81/49, max 242.
- NO refit of any frozen 3K GMM/HMM states (3L IC1 atlas remains frozen; this atlas is the NEW deterministic class — disclosed, no gate re-shop R10).

## MC2 REGIME-AWARE VARIANTS: 48 GATED => 1 BH-FDR SURVIVOR => TRACK AB STAGED

- Grid: 6 SAME metals bases x 2 states x 2 modes (fresh 1<=age<F / stale age>=F) x 2 windows F{4,12} = 48; gates VERBATIM frozen + BH alpha 0.05 across ALL 48 + seed 1234 + IS 0.75.
- **1 BH-FDR survivor: RV3hi_fresh_F12-V10-024378** (XAGUSD m30, hi-vol state, trade only within first 12 h1-bars of a fresh hi-vol state): filt n=85, PF 13.1810 (2.96x base 4.459), DD 0.50, cost2x PF 12.7719, expR +1.9167, shuffle PF 4.0408 < 13.18, p_t 0.00.
- 9 near-miss one-leg (directionally consistent hi-state family on 017850: fresh F4/F12 + stale F4/F12 all near-miss — pattern coherence noted, NOT survivors).
- **Track AB ENQUEUED**: spec `data/preregistration/trackab_cells_v48.json` sha16 c3b5d24f9694cada (1 cell TRACKAB-001, mechanical order, base VERBATIM id-only); executor patch mirrors Track V/Y/AA pattern exactly (spec load fail-closed / _track_ab_feature / _track_ab_keep via SHARED v48_regime_mc.state_age_cache+keep / scenarios / meta / composition log / cycle-loop UNBOUND bind lesson-26 / per-scen meta / shadow-track attribution / counters namespace track_ab_*); PINS (registry-sync track_ab=1, EXPECTED_TOTAL 200->201; rotate-verify 216->217; alerts counted-set; tg_daily AB line; production check composition:217; 7 test-file pins).
- **MC2 TARGET 2-3 => 1 ENQUEUED = HONEST SHORTFALL** (target NOT met; documented verbatim; no near-miss inflation; 9 near-miss listed in the artifact).
- KEY COMPUTABILITY DIFFERENCE vs prior regime classes: this class has NO model params (deterministic thresholds) — unlike 3M IA2 / 3L IC2 frozen GMM/HMM survivors that were RESEARCH-ONLY because device cannot assign states forward. Device-computable R45 => stageable.
- fail-closed hardening: unknown state/mode => None (script-only, prereg semantics unchanged; results-identity asserted post-fix: all 48 verdicts/legs + survivor identical).
- canonical pytest **478/0** (473 + 5 Track AB); paths 7/7; merge 16/17 (same disclosed skip).

## MC3 TRANSITION ANALYSIS (carried + fed)

- 3L IC3 vol-break lead-lag lift 2.6-6.0x carried verbatim as the committed transition model; THIS cycle's fresh-state survivor (trade only in the first 12 bars of a hi-vol state) is the first STAGED variant directly derived from the transition-timing finding.

## MC4 PERSISTENCE STUDY

- Deterministic-state dwell distributions committed (atlas above): median dwell 12-13 bars, p90 67-81, max 180-242 on h1 — consistent with 3L IC1's transiency finding (median 4 bars on GMM states; deterministic ATR-states persist longer but remain transient, p90 < 100). Informs future regime-conditional allocation (descriptive only; no allocation decision this cycle).

## Honesty

- Track AB UNBOUND n=0 — zero counted impact until device bind; counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; staging != promotion (R25); no orders.
