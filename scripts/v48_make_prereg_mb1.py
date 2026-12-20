#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MB1 PREREG GENERATOR (R13: JSON committed BEFORE run).

Builds docs/preregistration/v48_mining_prereg_mb1.json:
  - N=576 = 6 registry metals bases x 24 NEW families (TA..TZ minus TF/TG) x 4 ks
  - gates VERBATIM frozen set (R10; identity asserted again inside the miner)
  - BH-FDR alpha 0.05 across ALL 576; shuffle seed 1234; IS 0.75 (oos r[13]==1)
  - C1/C2 conventions identical to 3M IA1 / 3L IB1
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
import v48_families as ff  # noqa: E402

OUT = ROOT / "docs" / "preregistration" / "v48_mining_prereg_mb1.json"
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209",
         "V10-005713", "V10-016567"]  # SAME 6 registry metals bases as 3M IA1 / 3L IB1

NOVELTY = {
    "TA": "rsi14 SLOPE over 3 h1 bars (levels used by RG h1-band/SD h4-OSOB; slope is new)",
    "TB": "h1 e50 SLOPE over 5 bars (RE is e21-slope on h4; different TF+ema)",
    "TC": "h1 20/40-bar RSI DIVERGENCE at new window extreme (no prior divergence family)",
    "TD": "h1 macd LINE sign-3 / zero-cross (RY used hist SLOPE; line-sign+cross is new)",
    "TE": "h1 %B position vs bollinger(20,2) bands (SW used bb WIDTH pct-rank on d1; price-position vs bands is new)",
    "TH": "d1 atr14 SLOPE over 5 bars (RD used atr LEVEL pctile; slope is new)",
    "TI": "h4 bullish-body FRACTION over last 10 bars (RH was single-bar body ratio)",
    "TJ": "h1 6-bar ATR-normalized momentum with/against side (RQ 20-bar pctile/SQ 24-bar sign; 6-bar ATR-normalized is new)",
    "TK": "h1 cumulative 5-bar wick asymmetry 2x/4x (RI was single-bar 2x; cumulative is new)",
    "TL": "d1 inside-bar RUNS in1/in2/in3/out2 (no prior inside-bar family)",
    "TM": "h1 5-bar range sum vs trailing 20-bar average (RB was single-bar vs median; multi-bar ratio is new)",
    "TN": "h1 close BEYOND prior-47-bar extreme by 0.25/1.0 ATR (SS was proximity<=0.25 ATR INSIDE the range; breakout-beyond is the distinct predicate)",
    "TO": "d1 3-day cumulative return thresholds (RW was 2 consecutive direction closes; threshold returns are new)",
    "TP": "d1 ema200 SLOPE over 5 bars (SB/RX were price-vs-e200 LEVEL h1/h4; d1 slope is new)",
    "TQ": "h4 macd hist zero-cross / sign-3 (RY was h1 hist slope; h4 cross+sign is new)",
    "TR": "UTC session bands asia[0,3)/ldn_am[7,10)/lull[15,18)/far_ny[21,24) (RS 12-15 and SY 18-21 are DIFFERENT bands; disjoint by construction)",
    "TS": "h1 rolling 24-return std pctile in trailing 300 (RD/SV/IC2 used ATR pctile or frozen GMM states; return-std estimator is new; adjacency disclosed)",
    "TT": "d1 overnight gap vs d1 atr with/against side (SC was h1 gap; d1 TF is new)",
    "TU": "h1 14-bar range position incl. mid-bands (SO was h4 40-bar; RK d1 20-bar; h1 14-bar + mid-bands is new)",
    "TV": "h1 adx14 regime bands 40+/15-/50+/10- (RU was h1 20-30 band; extreme bands are new)",
    "TW": "h4 6-bar range sum vs trailing 30-bar average (TM is h1; SW is d1 bb-width; h4 multi-bar is new)",
    "TX": "h1 drive-bar: range>=1.5/2.0 ATR AND close-position>=0.75/<=0.25 (RZ was range-only shock, no close conditioning)",
    "TY": "h1 2/3-bar consecutive hh+ll runs (SG was d1 2-bar; h1 3-bar is new)",
    "TZ": "h1 retest-of-e21/e50 from a >=3-bar established side within 0.25 ATR (SN was e21 cross; retest-after-establishment is new)",
}

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

families = [{"tag": t, "ks": list(ff.TAG2KS[t]), "desc": NOVELTY[t]}
            for t in ff.TAGS]  # fixed order = TAGS order
n = sum(1 for _ in BASES for f in families for _ in f["ks"])
assert n == 576, n

prereg = {
    "schema": "v48-3Mv38-MB1-mining-prereg",
    "phase": "PHASE 3M (v38) cycle-1 — 3M_MB1 MASSIVE MINING (owner word MASSIVE MINING 500+ candidates)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T11:05:00Z",
    "n_declared": n,
    "bases_registry": BASES,
    "bases_note": "SAME 6 registry metals bases as 3M IA1/3L IB1 (mechanical carry; 016567 base oos n=49<50 disclosed honest => its variants CANNOT reach filt_n_min=50; kept in grid for verbatim mechanical enumeration)",
    "conventions": "C1 completed-bar filters (v33_conventions.fidx_bisect; windows end at C1); C2 bias-at-entry rows for bias-d1 base V10-005713 via cc.corrected_bias_rows (identical to 3L IB1); IS 0.75 oos split r[13]==1 (unchanged)",
    "gates": GATES,
    "families_fixed_order": families,
    "grid_note": "mechanical enumeration: bases (fixed order above) x families (TAGS order) x ks (declared order); NO selection either direction; survivors = BH-FDR over ALL N",
    "novelty_disclosure": NOVELTY,
    "novelty_rule": "R10 no gate re-shop: every family is a NEW predicate surface (new TF/window/estimator/conditioning combination vs ALL prior preregs, table above); prior tag collisions TF/TG EXCLUDED from the tag range (disclosed)",
    "computability_disclosure": "R45: all predicates use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/rsi14/adx14/ema subsets + bollinger(20,2) bands + macd(12,26,9) ONLY (v33_conventions.ensure_x superset + v10_battery.indicators) — ALL device-computable from bridge M1 aggregates; metals volume ABSENT (v=0) — no volume predicate; no funding/taker/OBI/depth anywhere",
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True,
                "enqueue": "if BH-FDR survivors exist AND device-computable: Track AA staging SEPARATE commit ONLY (mechanical order, UNBOUND, lesson-26 FWD_START=None)"},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", prereg["n_declared"])
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
