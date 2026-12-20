#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IB1 PREREG GENERATOR (R13: JSON committed BEFORE run).

Builds docs/preregistration/v49_mining_prereg_nib1.json:
  - N=576 = 6 registry metals bases x 24 NEW families (UA..UX) x 4 ks
  - gates VERBATIM frozen set (R10; identity asserted again inside the miner)
  - BH-FDR alpha 0.05 across ALL 576; shuffle seed 1234; IS 0.75 (oos r[13]==1)
  - C1/C2 conventions identical to 3M IA1 / 3L IB1 / 3M MB1
  - per-family novelty table vs prior preregs (no gate re-shop, R10)
  - R45 computability disclosure up front
Deterministic; exits non-zero on any inconsistency.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v49_families as ff  # noqa: E402

OUT = ROOT / "docs" / "preregistration" / "v49_mining_prereg_nib1.json"
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209",
         "V10-005713", "V10-016567"]  # SAME 6 registry metals bases as 3M IA1/3L IB1/3M MB1

NOVELTY = {
    "UA": "h1 stoch %K(14) bands 0.2/0.8 + mid-bands 0.4-0.5/0.5-0.6 (cc.stoch_k closed-bar; NO prior stochastic family in ANY prereg)",
    "UB": "h1 CCI(14) bands +/-100/+/-200 (cc.cci closed-bar; NO prior CCI family in ANY prereg)",
    "UC": "h1 rsi14 vs its OWN 5-bar SMA cross/state (TA was rsi SLOPE, RG rsi LEVEL bands, UW-rsi-50-cross different surface; rsi-vs-own-mean is new)",
    "UD": "h1 14-bar range-POSITION SLOPE over 5 bars (TU was position LEVEL; slope of position is new)",
    "UE": "h4 adx14 SLOPE over 3 bars (TV was adx LEVEL bands h1, RU h1 20-30 band; h4 adx slope is new)",
    "UF": "h4 bollinger(20,2) WIDTH percentile of trailing 300 (SW was d1 bb-width pct-rank; h4 TF + width/bmid normalization is a distinct surface, adjacency disclosed)",
    "UG": "h1 e21-e50 ribbon spread normalized by atr14 (TB was e50 slope, TP d1 e200 slope, TZ retest; ribbon SPREAD magnitude is new)",
    "UH": "h1 count of closes above e21 over last 12 bars (10/8 up, 2/4 dn) (TZ was retest-after-establishment with distance; pure persistence COUNT is new)",
    "UI": "d1 consecutive higher-highs / lower-lows runs 3/5 (TY was h1 hh+ll CONJOINED runs 2/3; SG d1 2-bar conjoined; d1 one-sided high-only/low-only runs are new)",
    "UJ": "h1 macd hist SECOND DIFFERENCE (acceleration) with 0.5x rolling-24-std big legs (RY was hist SLOPE; acceleration is new)",
    "UK": "h1 12-bar return percentile within trailing 300 completed returns (TS was return-STD percentile; return-LEVEL percentile is a distinct estimator, adjacency disclosed)",
    "UL": "d1 atr14/atr100 RATIO bands 1.3/0.8 + 1.6/0.6 (TH was atr slope, RD atr level pctile; vol REGIME RATIO estimator is new)",
    "UM": "h1 single-bar wick-RATIO >=0.6 of range CONDITIONED on range>=1.2/2.0 atr (RI was 2x dominance no expansion condition; TK was 5-bar cumulative; single-bar ratio+expansion is new)",
    "UN": "h1 3/5 consecutive same-color BODIES (TI was h4 10-bar bullish FRACTION; candle-color streak count is new)",
    "UO": "d1 close vs e21 LEVEL +/- 0.5 atr wide legs (TZ was h1 e21 retest, SB/RX price-vs-e200 LEVEL h1/h4; d1 e21 level is a new TF+ema combination)",
    "UP": "h4 8-bar ATR-normalized momentum +/-1/+2 (TJ was h1 6-bar; RQ 20-bar pctile h1; h4 8-bar is a new TF+window)",
    "UQ": "h1 adx14 vs its OWN 24-bar mean cross with strong/weak conditioning (TV was adx LEVEL bands; adx-vs-own-mean is new)",
    "UR": "d1 5-bar ATR-normalized momentum +/-1/+2 (TJ h1 6-bar, UP h4 8-bar; d1 5-bar is a new TF+window)",
    "US": "h1 bollinger %B SLOPE over 3 bars (TE was %B LEVEL position; slope of %B is new)",
    "UT": "h1 24-bar Kaufman EFFICIENCY RATIO |net|/|path| bands (NO prior efficiency-ratio family in ANY prereg)",
    "UU": "h4 8-bar Kaufman EFFICIENCY RATIO bands (h4 TF; UT is h1 24-bar — same estimator family, different TF+window, disclosed)",
    "UV": "h1 squeeze-RELEASE TRANSITION: prior 20-bar range-sum ratio <=0.6 THEN current bar range >=1.8/2.2x median of prior 24 with direction (TM was range-ratio LEVEL state; transition event is new)",
    "UW": "h4 e50-e200 ribbon spread normalized by h4 atr (UG is h1 e21-e50; TP was d1 e200 SLOPE; h4 50/200 ribbon magnitude is new)",
    "UX": "h1 NR7 narrowest-range-of-7 with direction/inside variants (NO prior NR7 family; TM was 5-vs-20 sum ratio, UT UU efficiency — NR7 single-bar identity is new)",
}

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1/MB1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

families = [{"tag": t, "ks": list(ff.TAG2KS[t]), "desc": NOVELTY[t]}
            for t in ff.TAGS]  # fixed order = TAGS order
n = sum(1 for _ in BASES for f in families for _ in f["ks"])
assert n == 576, n

prereg = {
    "schema": "v49-3N-MB1-mining-prereg",
    "phase": "PHASE 3N (v39) cycle-1 — 3N_IB1 MASSIVE MINING (owner word MASSIVE MINING 500+ candidates)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T12:25:00Z",
    "n_declared": n,
    "bases_registry": BASES,
    "bases_note": "SAME 6 registry metals bases as 3M IA1/3L IB1/3M MB1 (mechanical carry; 016567 base oos n=49<50 disclosed honest => its variants CANNOT reach filt_n_min=50; kept in grid for verbatim mechanical enumeration)",
    "conventions": "C1 completed-bar filters (v33_conventions.fidx_bisect; windows end at C1); C2 bias-at-entry rows for bias-d1 base V10-005713 via cc.corrected_bias_rows (identical to 3L IB1/3M MB1); IS 0.75 oos split r[13]==1 (unchanged)",
    "gates": GATES,
    "families_fixed_order": families,
    "grid_note": "mechanical enumeration: bases (fixed order above) x families (TAGS order) x ks (declared order); NO selection either direction; survivors = BH-FDR over ALL N",
    "novelty_disclosure": NOVELTY,
    "novelty_rule": "R10 no gate re-shop: every family is a NEW predicate surface (new TF/window/estimator/conditioning combination vs ALL prior preregs, table above); tag range UA..UX is the first 24 free tags in alphabetical order (zero collision vs ALL 138 prior tags — asserted at run time)",
    "computability_disclosure": "R45: all predicates use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr14/rsi14/adx14/ema subsets + bollinger(20,2) bands + macd(12,26,9) + cc.stoch_k/cc.cci (closed-bar C1 helpers) ONLY (v33_conventions.ensure_x superset + v10_battery.indicators) — ALL device-computable from bridge M1 aggregates; metals volume ABSENT (v=0) — no volume predicate; no funding/taker/OBI/depth anywhere",
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True,
                "enqueue": "if BH-FDR survivors exist AND device-computable: Track AC staging SEPARATE commit ONLY (mechanical order, UNBOUND, lesson-26 FWD_START=None)"},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", prereg["n_declared"])
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
