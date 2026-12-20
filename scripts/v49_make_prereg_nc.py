#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IC REGIME PREREG GENERATOR (R13: JSON committed
BEFORE run).

NEW regime-aware variant class (novelty disclosed, no gate re-shop R10):
  DETERMINISTIC ADX-STATE TRANSITION-TIMING GATING on the 6 SAME registry metals
  bases.
  - state(i) = +1 if rolling ADX14 pctile(300) >= 2/3 (trend), -1 if <= 1/3 (range),
    else 0 (neutral) — deterministic, device-computable (own h1 only).
  - age(i) = consecutive same-state bars ending at i (0-state resets age to 0).
  - variants: trade ONLY in {trend,range} state x {fresh: 1 <= age < F,
    stale: age >= F} x F in {4, 12} — motivated by 3L IC1 (transient h1 dwell) and
    3L IC3 (vol-break lead-lag lift 2.6-6.0x) and 3M MC (ATR-state transition-
    timing survivor).
  Grid: 6 bases x 2 states x 2 modes x 2 windows = 48 variants.
NOVELTY: 3M MC used DETERMINISTIC rolling-ATR-pctile states (volatility state);
THIS class uses DETERMINISTIC rolling-ADX-pctile states (TREND-STRENGTH state —
a different state variable answering a different question: when is trendiness
fRESH vs mature). Same estimator adjacency disclosed (pctile thresholds). 3M IA2
dwell-age on FROZEN GMM/HMM and 3L IC2 cross-TF confluence on FROZEN GMM/HMM are
NOT device-computable (model params uncommitted); THIS class is FULLY
DETERMINISTIC => any survivor IS device-computable and stageable.
Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 48 + shuffle seed 1234 +
IS 0.75.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "docs" / "preregistration" / "v49_regime_prereg_nc.json"
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209",
         "V10-005713", "V10-016567"]

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1/MB1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

variants = []
for sid in BASES:
    for state in ("trend", "range"):
        for mode in ("fresh", "stale"):
            for F in (4, 12):
                variants.append({"sid": sid, "state": state, "mode": mode, "F": F})
n = len(variants)
assert n == 48, n

prereg = {
    "schema": "v49-3N-NC-regime-prereg",
    "phase": "PHASE 3N (v39) cycle-1 — 3N_IC DEEP REGIME RESEARCH (owner word DEEP REGIME RESEARCH)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T12:55:00Z",
    "n_declared": n,
    "bases_registry": BASES,
    "class": "deterministic ADX-state transition-timing gating (state/age defined from own h1 rolling ADX14 pctile(300); thresholds 1/3 and 2/3 frozen; windows F in {4,12}; modes fresh/stale)",
    "state_def": "state(i)=+1 if pct>=2/3 (trend), -1 if pct<=1/3 (range), else 0; age(i)=consecutive same-state bars ending at i, 0-state resets age=0; pct from trailing 300 ADX14 values INCLUDING current bar; pct NaN (window incomplete or non-finite ADX) => state 0 (fail-closed)",
    "variant_rule": "keep row iff state matches declared state AND (fresh: 1<=age<F; stale: age>=F); None (drop) if j<299 or pctile unavailable (fail-closed)",
    "novelty_disclosure": {
        "vs_3M_MC": "MC = deterministic rolling-ATR-pctile states (VOLATILITY state, survivor RV3hi_fresh_F12); NC = deterministic rolling-ADX-pctile states (TREND-STRENGTH state) — same transition-timing CLASS, different state variable + different question (freshness of trendiness), no gate re-shop",
        "vs_3M_IA2": "IA2 = dwell-age gating on FROZEN GMM/HMM states (model params not committed => survivors RESEARCH-ONLY); NC = DETERMINISTIC states, computable, no gate re-shop",
        "vs_3L_IC2": "IC2 = cross-TF vol-semantics CONFLUENCE on frozen states (h1 x d1 pair); NC = single-TF h1 state + AGE-based timing — different predicate, no confluence",
        "vs_TV/TV-adjacent": "3M TV family = adx14 LEVEL bands (static filter at entry); NC = STATE + DWELL-AGE transition timing (temporal gate) — different mechanism",
    },
    "computability_disclosure": "R45: deterministic rolling ADX14 pctile(300) from own h1 ONLY — device-computable from bridge M1 aggregates (adx14 in v10_battery.indicators); NO model params, NO funding/taker/OBI/volume anywhere",
    "gates": GATES,
    "variants_fixed_order": variants,
    "grid_note": "mechanical enumeration: bases (fixed order above) x states x modes x F; NO selection either direction; survivors = BH-FDR over ALL 48",
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True,
                "enqueue": "if BH-FDR survivors exist: Track AD staging SEPARATE commit ONLY (mechanical order, UNBOUND, lesson-26 FWD_START=None)"},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", prereg["n_declared"])
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
