#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MC REGIME PREREG GENERATOR (R13: JSON committed BEFORE run).

NEW regime-aware variant class (novelty disclosed, no gate re-shop R10):
  DETERMINISTIC ATR-STATE TRANSITION-TIMING GATING on the 6 SAME registry metals bases.
  - state(i) = -1 if rolling ATR14 pctile(300) <= 1/3 (lo-vol), +1 if >= 2/3 (hi-vol),
    else 0 (neutral) — deterministic, device-computable (own h1 only).
  - age(i) = consecutive same-state bars ending at i (0-state resets age to 0).
  - variants: trade ONLY in {hi,lo} state x {fresh: 1 <= age < F, stale: age >= F}
    x F in {4, 12} — motivated by 3L IC1 (h1 dwell median 4 bars => transient) and
    3L IC3 (vol-break lead-lag lift 2.6-6.0x).
  Grid: 6 bases x 2 states x 2 modes x 2 windows = 48 variants.
NOVELTY: 3M IA2 used FROZEN GMM/HMM states (dwell-age gating); 3L IC2 used FROZEN
GMM/HMM cross-TF vol-semantics confluence; BOTH are NOT device-computable forward
(model params not committed — that is why their survivors were RESEARCH-ONLY).
THIS class is FULLY DETERMINISTIC (rolling ATR pctile thresholds) => any survivor IS
device-computable and stageable. Same estimator adjacency disclosed (ATR pctile vs
frozen unsupervised states — different state definition, no gate re-shop).
Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 48 + shuffle seed 1234 + IS 0.75.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "docs" / "preregistration" / "v48_regime_prereg_mc.json"
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209",
         "V10-005713", "V10-016567"]

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

variants = []
for sid in BASES:
    for state in ("hi", "lo"):
        for mode in ("fresh", "stale"):
            for F in (4, 12):
                variants.append({"sid": sid, "state": state, "mode": mode, "F": F})
n = len(variants)
assert n == 48, n

prereg = {
    "schema": "v48-3M-MC-regime-prereg",
    "phase": "PHASE 3M (v38) cycle-1 — 3M_MC DEEP REGIME RESEARCH (owner word DEEP REGIME RESEARCH)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T11:42:00Z",
    "n_declared": n,
    "bases_registry": BASES,
    "class": "deterministic ATR-state transition-timing gating (state/age defined from own h1 rolling ATR14 pctile(300); thresholds 1/3 and 2/3 frozen; windows F in {4,12}; modes fresh/stale)",
    "state_def": "state(i)=-1 if pct<=1/3, +1 if pct>=2/3, else 0; age(i)=consecutive same-state bars ending at i, 0-state resets age=0; pct from v33_conventions.pctile_lt over trailing 300 ATR values INCLUDING current bar (same convention as 3L RD/SW)",
    "variant_rule": "keep row iff state matches declared state AND (fresh: 1<=age<F; stale: age>=F); None (drop) if j<299 or pctile unavailable (fail-closed)",
    "novelty_disclosure": {
        "vs_3M_IA2": "IA2 = dwell-age gating on FROZEN GMM/HMM states (model params not committed => survivors RESEARCH-ONLY); MC = DETERMINISTIC rolling-ATR-pctile states with transition-timing windows — different state definition, computable, no gate re-shop",
        "vs_3L_IC2": "IC2 = cross-TF vol-semantics CONFLUENCE on frozen states (h1 x d1 pair); MC = single-TF h1 state + AGE-based timing (freshness) — different predicate, no confluence",
        "vs_ATR_pctile_families": "RD/SV/TS use ATR/std percentiles as LEVEL filters; MC uses percentile CLASS membership + dwell-AGE TIMING — the age dimension is the new surface (motivated by 3L IC1 transient-dwell finding + IC3 transition lift)",
    },
    "motivation": "3L IC1: XAUUSD h1 median dwell 4 bars, 0 long-lived states >=24 => h1 regimes TRANSIENT (timing matters); 3L IC3: vol-break lead-lag lift 2.6-6.0x => transition windows carry information",
    "computability_disclosure": "R45: own h1 OHLC + atr14 ONLY (v10_battery.indicators); deterministic; ALL device-computable from bridge M1 aggregates; no frozen model params anywhere",
    "gates": GATES,
    "variants_fixed_order": variants,
    "grid_note": "mechanical enumeration: bases x states x modes x F (order above); NO selection either direction; survivors = BH-FDR over ALL 48; if survivors: Track AB staging SEPARATE commit ONLY (UNBOUND lesson-26)",
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", n)
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
