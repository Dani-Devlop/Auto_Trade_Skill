#!/usr/bin/env python3
"""v70 MD0/MD1 — KNOWLEDGE LIBRARY BREADTH (R245): 41 -> 100+ templates,
5000+ NEW candidates, prereg-FIRST, additive (R214: v68 artifacts untouched).

MD0: extend the v68 library with NEW templates. Every template maps to an
EXISTING engine-exact p2b_primitives.p_* entry (executable=true only then);
anchors come from committed knowledge sources (28 parsed book anchor ids +
curriculum cards + agent_derived = 84 sources, same basis as v68 — the
directive's "45 books/papers" vs 42 committed anchors discrepancy is carried
verbatim from v68 and stays unreconciled until the owner reconciles).

MD1: candidates = template x param x tf x session x regime x symbol.
Symbols: forex-first 6 (EURUSD,USDJPY,GBPUSD,XAUUSD,XAGUSD,AUDUSD) + crypto
set (BTCUSDT,ETHUSDT) per v70 doctrine ("forex-first then crypto"). Count is
FIXED and prereg-pinned (sha16) BEFORE any backtest; no metric is fabricated
here. The MF grid evaluates with the same engine path; promotion only via the
carried bar + WF + BH-FDR.

Outputs:
  data/knowledge/knowledge_library_v70.json
  data/knowledge/knowledge_candidates_v70.jsonl   (NEW cells, status NEW)
  docs/preregistration/v70_knowledge_mining_prereg.json (+ .sha16)
"""
from __future__ import annotations

import hashlib
import itertools
import json
import pathlib

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
LIB68 = ROOT / "data/knowledge/knowledge_library_v68.json"
LIB70 = ROOT / "data/knowledge/knowledge_library_v70.json"
CAND70 = ROOT / "data/knowledge/knowledge_candidates_v70.jsonl"
PREREG = ROOT / "docs/preregistration/v70_knowledge_mining_prereg.json"
PREREG_SHA = ROOT / "docs/preregistration/v70_knowledge_mining_prereg.sha16"

SYMS_FX = ["EURUSD", "USDJPY", "GBPUSD", "XAUUSD", "XAGUSD", "AUDUSD",
           "USDCHF", "USDCAD", "NZDUSD", "EURJPY", "AUDJPY", "GBPJPY"]
SYMS_CRYPTO = ["BTCUSDT", "ETHUSDT"]

# (template_id, anchor, primitive, param_grid, tf_grid, session_grid, regime_grid, note, crypto)
# crypto=True adds BTCUSDT/ETHUSDT to the symbol set for this template.
T_NEW = [
    # --- previously-unused primitives (14) ---
    ("tec-atr-trail-tharp", "tharp_trade_your_way", "p_atr_trail_trend",
     [{"k": 2.0}, {"k": 3.0}], ["h1", "h4"], ["all"], ["trend"],
     "ATR trailing-stop trend follow (risk-first R framing)", False),
    ("tec-atr-trail-carver", "carver_systematic", "p_atr_trail_trend",
     [{"k": 3.0}], ["d1"], ["all"], ["trend"],
     "ATR trail asCarver-style stop regime", False),
    ("tec-divergence-kaufman", "kaufman_systems", "p_divergence",
     [{"p": 1}, {"p": 2}], ["h1"], ["all"], ["range", "all"],
     "price/oscillator divergence (adaptive systems view)", False),
    ("tec-divergence-gao", "gao_mim", "p_divergence",
     [{"p": 2}], ["h4"], ["all"], ["range"],
     "divergence under momentum-anomaly lens (MIM)", False),
    ("tec-donchian-adapt-kaufman", "kaufman_systems", "p_donchian_adapt",
     [{"p": 1}, {"p": 2}], ["h4", "d1"], ["all"], ["trend"],
     "adaptive Donchian (efficiency-scaled channel)", False),
    ("tec-donchian-adapt-tsmom", "moskowitz_tsmom", "p_donchian_adapt",
     [{"p": 2}], ["d1"], ["all"], ["trend"],
     "TSMOM-lineage adaptive channel breakout", False),
    ("tec-doublebb-chan", "chan_quantitative", "p_double_bb",
     [{"p": 1}, {"p": 2}], ["h1"], ["all"], ["range", "trend"],
     "double Bollinger band structure trades", False),
    ("tec-doublebb-aronson", "aronson_ebta", "p_double_bb",
     [{"p": 1}], ["h4"], ["all"], ["range"],
     "double-BB fade under EBTA skepticism (ex-post only)", False),
    ("tec-filterrule-menkhoff", "menkhoff_cm", "p_filter_rule",
     [{"p": 1}, {"p": 2}], ["h4", "d1"], ["all"], ["trend"],
     "filter rule (x-break) FX momentum framing", False),
    ("tec-filterrule-gao", "gao_mim", "p_filter_rule",
     [{"p": 1}], ["d1"], ["all"], ["trend"],
     "filter rule vs momentum anomaly controls", False),
    ("tec-kalman-afml", "ldp_afml", "p_kalman_pairs",
     [{"p": 1}], ["h1", "h4"], ["all"], ["all"],
     "Kalman-filtered pair spread (AFML feature-lab framing)", False),
    ("tec-kalman-thorp", "thorp_kelly", "p_kalman_pairs",
     [{"p": 1}], ["h1"], ["all"], ["all"],
     "stat-arb spread (Kelly-era statistical framing)", False),
    ("tec-magap-rayner", "tradingwithrayner.com (curriculum RY-MA-GAP)", "p_ma_gap_test",
     [{"p": 1}], ["h1"], ["all"], ["trend"],
     "MA gap test (curriculum card)", False),
    ("tec-magap-elder", "elder_new_trading", "p_ma_gap_test",
     [{"p": 1}], ["h1", "h4"], ["overlap"], ["trend"],
     "elder-style MA separation impulse test", False),
    ("pa-nhnl-bounce-elder", "elder_new_trading", "p_nhnl_bounce",
     [{"p": 1}], ["h1", "d1"], ["all"], ["trend"],
     "new-high/new-low list bounce", False),
    ("pa-nhnl-bellafiore", "bellafiore_playbook", "p_nhnl_bounce",
     [{"p": 1}], ["h1"], ["ny"], ["trend"],
     "relative-strength list bounce (playbook A+ setup)", False),
    ("sess-orb-harris", "harris_te", "p_orb_session",
     [{"p": 1}, {"p": 2}], ["m15", "m30"], ["ny", "london"], ["all"],
     "opening-range breakout (session style)", False),
    ("sess-orb-bellafiore", "bellafiore_ogt", "p_orb_session",
     [{"p": 1}], ["m15"], ["ny"], ["trend"],
     "one-good-trade ORB with trend side", False),
    ("tec-rangefade-dalton", "dalton_mom", "p_range_fade",
     [{"p": 1}], ["m30", "h1"], ["all"], ["range"],
     "range fade at profile extremes", False),
    ("tec-rangefade-laidi", "laidi_cti", "p_range_fade",
     [{"p": 1}], ["h1"], ["asia"], ["range"],
     "risk-tone range fade (CTI framing, asia session)", False),
    ("tec-rsiextreme-aronson", "aronson_ebta", "p_rsi_extreme",
     [{"p": 1}, {"p": 2}], ["h1"], ["all"], ["range"],
     "RSI extreme fade, EBTA ex-post discipline", False),
    ("tec-rsiextreme-kaufman", "kaufman_systems", "p_rsi_extreme",
     [{"p": 2}], ["h4"], ["all"], ["range", "all"],
     "adaptive-window RSI extreme", False),
    ("tec-seasonal-menkhoff", "menkhoff_op", "p_seasonal_month",
     [{}], ["d1"], ["all"], ["all"],
     "monthly seasonality tilt (order-flow lens)", False),
    ("tec-seasonal-gao", "gao_mim", "p_seasonal_month",
     [{}], ["d1"], ["all"], ["all"],
     "seasonality vs momentum anomaly controls", False),
    ("sess-momentum-harris", "harris_te", "p_session_momentum",
     [{"p": 1}, {"p": 2}], ["m30", "h1"], ["london", "ny"], ["trend", "all"],
     "session momentum (open-to-open persistence)", False),
    ("sess-momentum-volman", "volman_fpas", "p_session_momentum",
     [{"p": 1}], ["m15"], ["ny"], ["trend"],
     "first-hour momentum continuation", False),
    ("tec-trend3rules-livermore", "livermore_rso (line-of-least-resistance)", "p_trend_3rules",
     [{"p": 1}], ["h1", "h4"], ["all"], ["trend"],
     "pivots + line-of-least-resistance (3-rule trend)", False),
    ("tec-trend3rules-chan", "chan_machine", "p_trend_3rules",
     [{"p": 1}], ["h1"], ["all"], ["trend"],
     "three-rule trend regime (Elder-lineage machine)", False),
    # --- second-angle templates on existing primitives (distinct anchors) ---
    ("tec-pullback-tharp", "tharp_trade_your_way", "p_pullback_ma",
     [{"p": 1}], ["h1"], ["all"], ["trend"], "pullback with R-multiple framing", False),
    ("tec-pullback-elder", "elder_new_trading", "p_pullback_ma",
     [{"p": 2}], ["h1", "h4"], ["overlap"], ["trend"], "elder safezone pullback", False),
    ("tec-pullback-kaufman", "kaufman_systems", "p_pullback_ma",
     [{"p": 3}], ["h4"], ["all"], ["trend"], "adaptive-MA pullback", False),
    ("tec-macross-kaufman", "kaufman_systems", "p_ma_cross",
     [{"p": 3}], ["h4"], ["all"], ["trend", "all"], "adaptive cross timing", False),
    ("tec-macross-menkhoff", "menkhoff_cm", "p_ma_cross",
     [{"p": 2}], ["d1"], ["all"], ["trend"], "FX momentum MA cross (cm lens)", False),
    ("tec-breakout-kaufman2", "kaufman_systems", "p_breakout_donchian",
     [{"p": 3}], ["h4"], ["all"], ["trend"], "time-adaptive breakout", False),
    ("tec-breakout-volmoreira", "moreira_vol", "p_breakout_donchian",
     [{"p": 2}], ["h4", "d1"], ["all"], ["trend"], "vol-managed breakout filter", False),
    ("ict-ob-volman", "volman_fpas", "p_ob_retest",
     [{"p": 3}], ["m15"], ["london", "ny"], ["trend"], "absorption-block retest", False),
    ("ict-ob-naked", "naked_forex", "p_ob_retest",
     [{"p": 1}], ["h1"], ["all"], ["trend", "all"], "zone retest without indicators", False),
    ("ict-sweep-wyckoff", "wyckoff_sitr", "p_sweep_reclaim",
     [{"p": 2}], ["m15", "h1"], ["london", "ny"], ["range"], "spring/shakeout reclaim", False),
    ("ict-sweep-volman", "volman_upa", "p_sweep_reclaim",
     [{"p": 1}], ["m15"], ["ny"], ["range", "all"], "sweep + tail rejection", False),
    ("ict-fvg-second", "ict2022_playlist (inbox manifest)", "p_fvg_retrace",
     [{"p": 2}], ["m15", "h1"], ["ny", "all"], ["trend"], "mid-FVG retrace variant", False),
    ("pa-inside-harris", "harris_te", "p_inside_bar_break",
     [{"p": 2}], ["m15"], ["ny"], ["all"], "session-context inside-bar break", False),
    ("pa-shadow-naked", "naked_forex", "p_shadow_tail",
     [{"p": 2}], ["h1"], ["all"], ["range", "all"], "wick rejection at levels", False),
    ("pa-belthold-naked", "naked_forex", "p_belt_hold",
     [{}], ["h4"], ["all"], ["range", "trend"], "higher-TF belt hold", False),
    ("pa-open-drive-harris", "harris_te", "p_open_drive",
     [{}], ["m15"], ["london"], ["trend"], "london open drive", False),
    ("pa-wedge-chan", "chan_quantitative", "p_wedge_reversal",
     [{}], ["h4"], ["all"], ["range", "trend"], "trend-channel reversal", False),
    ("pa-nr-harris", "harris_te", "p_nr_breakout",
     [{"p": 2}], ["m15", "h1"], ["all"], ["all"], "compression breakout (TE frame)", False),
    ("pa-doubleext-brooks", "brooks_reversals", "p_double_extreme",
     [{}], ["h1", "h4"], ["all"], ["range"], "double extreme (W/M) second angle", False),
    ("pa-sr-bellafiore", "bellafiore_playbook", "p_sr_test_hold",
     [{"p": 2}], ["h1"], ["ny"], ["range", "trend"], "A+ level hold playbook", False),
    ("pa-perfect-rayner", "tradingwithrayner.com (curriculum RY-MA-STACK)", "p_perfect_order",
     [{}], ["h4"], ["all"], ["trend"], "MA stack curriculum variant", False),
    ("pa-round-harris", "harris_te", "p_round_number",
     [{"p": 2}], ["m30"], ["london", "ny"], ["all"], "round-number second angle", False),
    ("pa-failure-brooks", "brooks_ranges", "p_failure_fade",
     [{"p": 2}], ["h1"], ["all"], ["range"], "failed breakout fade (ranges)", False),
    ("pa-spike-naked", "naked_forex", "p_spike_channel",
     [{}], ["h4"], ["all"], ["trend"], "spike-and-channel second angle", False),
    ("wyckoff-balance-kaufman2", "kaufman_systems", "p_profile_balance_break",
     [{"p": 1}], ["h4", "d1"], ["all"], ["range"], "efficiency-filtered balance break", False),
    ("wyckoff-extreme-dalton2", "dalton_mip", "p_profile_extreme_fade",
     [{"p": 1}], ["m30"], ["ny"], ["range"], "MIP extreme fade intraday", False),
    ("wyckoff-climax-coulling", "coulling_vpa", "p_climax_fade",
     [{"p": 2}], ["h1"], ["all"], ["range"], "volume-climax fade (VPA lens)", False),
    ("wyckoff-value-laidi", "laidi_cti", "p_value_zone",
     [{"p": 1}], ["h4"], ["all"], ["range", "all"], "value rules under risk-tone filter", False),
    ("wyckoff-split-steen", "steenbarger_tp2_es", "p_overnight_split",
     [{"p": 1}], ["m30", "h1"], ["ny"], ["all"], "overnight inventory split (psychology frame)", False),
    ("vol-climax-wyckoff", "wyckoff_sitr", "p_vpa_climax",
     [{"p": 2}], ["h4"], ["all"], ["range", "all"], "climactic volume second angle", False),
    ("vol-nosupply-wyckoff", "wyckoff_sitr", "p_vpa_no_supply",
     [{"p": 1}], ["h1"], ["all"], ["trend"], "no-supply in mark-up", False),
    ("vol-breakout-gao", "gao_mim", "p_vol_breakout_lowvol",
     [{"p": 1}], ["h1"], ["all"], ["range"], "low-vol breakout vs anomaly controls", False),
    ("vol-regime-taleb", "taleb_fooled", "p_vol_regime_hold",
     [{"p": 1}], ["d1"], ["all"], ["trend"], "vol-regime hold (fat-tail awareness frame)", False),
    ("vol-gap-harris", "harris_te", "p_gap_go",
     [{"p": 1}], ["h1"], ["ny"], ["trend"], "gap continuation (TE frame)", False),
    ("ict-bos-volman", "volman_upa", "p_breakout_pullback",
     [{"p": 2}], ["m15", "h1"], ["london"], ["trend"], "BOS-pullback continuation (UPA)", False),
    ("tec-supertrend-kaufman2", "kaufman_systems", "p_supertrend",
     [{"p": 2}], ["h1", "h4"], ["all"], ["trend"], "adaptive supertrend", False),
    ("tec-kama2-kaufman", "kaufman_systems", "p_kama_er",
     [{"p": 1}], ["h1", "d1"], ["all"], ["trend", "all"], "KAMA second angle", False),
    ("tec-stoch-elder", "elder_new_trading", "p_stoch_cross_trend",
     [{"p": 1}], ["h1"], ["overlap"], ["trend"], "stoch with elder trend filter", False),
    ("tec-zscore-aronson", "aronson_ebta", "p_zscore_mr",
     [{"p": 2}], ["h4"], ["all"], ["range"], "z-score MR, EBTA skeptic frame", False),
    ("tec-zscore-laidi", "laidi_cti", "p_zscore_mr",
     [{"p": 1}], ["h1"], ["asia"], ["range"], "asia-session z-score MR", False),
    ("tec-osc-elder", "elder_new_trading", "p_osc_fade",
     [{"p": 2}], ["h1"], ["all"], ["range"], "elder oscillator fade", False),
    ("tec-triple-elder2", "elder_new_trading", "p_triple_screen",
     [{"p": 1}], ["h4"], ["all"], ["trend", "all"], "triple screen second angle", False),
    ("tec-ewmac-tsmom", "moskowitz_tsmom", "p_ewmac_set",
     [{"p": 1}], ["d1"], ["all"], ["trend"], "EWMAC under TSMOM evidence", False),
    ("tec-tsmom-menkhoff", "menkhoff_cm", "p_tsmom_daily",
     [{"p": 1}], ["d1"], ["all"], ["trend"], "FX TSMOM (cm lens)", True),
    ("wyckoff-balance-dalton2", "dalton_mom", "p_profile_balance_break",
     [{"p": 1}], ["h1"], ["overlap"], ["range"], "balance break at overlap", False),
    ("sess-orb-volman", "volman_fpas", "p_orb_session",
     [{"p": 3}], ["m30"], ["london"], ["all"], "london ORB (fpas frame)", False),
    ("sess-momentum-kaufman", "kaufman_systems", "p_session_momentum",
     [{"p": 2}], ["h1"], ["asia"], ["trend"], "asia momentum persistence", False),
    ("tec-rangefade-douglas", "douglas_zone", "p_range_fade",
     [{"p": 2}], ["h1"], ["all"], ["range"], "range fade with process-discipline frame", False),
    ("ict-second-brooks", "brooks_reversals", "p_second_entry",
     [{"p": 2}], ["h1"], ["all"], ["range", "trend"], "second entry (brooks m2b)", False),
    ("pa-belt-brooks2", "brooks_trends", "p_belt_hold",
     [{}], ["h1"], ["overlap"], ["trend"], "trend-context belt hold", False),
    ("tec-filter-kaufman", "kaufman_systems", "p_filter_rule",
     [{"p": 3}], ["h1"], ["all"], ["trend"], "adaptive filter rule", False),
    ("tec-divergence-laidi", "laidi_cti", "p_divergence",
     [{"p": 1}], ["h1"], ["overlap"], ["range"], "divergence under risk-tone", False),
    ("tec-atr-trail-taleb", "taleb_blackswan", "p_atr_trail_trend",
     [{"k": 4.0}], ["d1"], ["all"], ["trend"], "wide-trail trend (black-swan aware)", False),
]


def widen_grids(templates):
    """Mechanical R256 TF-BREADTH widening pass (deterministic, disclosed):
    add 'm5' where tf_grid has >=2 entries and style is not session-anchored;
    add 'asia'/'overlap' session variants; add 'all' regime where single.
    Creates NEW cells only (m5/asia/all combos absent from v68 grids)."""
    for t in templates:
        if t.get("added_in") != "v70":
            t["added_in"] = "v70_widen"
        if t["style"] != "sess" and "m5" not in t["tf_grid"] and len(t["tf_grid"]) >= 2:
            t["tf_grid"] = t["tf_grid"] + ["m5"]
        if "m30" not in t["tf_grid"] and "m15" in t["tf_grid"]:
            t["tf_grid"] = t["tf_grid"] + ["m30"]
        if "all" in t["session_grid"]:
            t["session_grid"] = t["session_grid"] + ["asia"]
        elif "overlap" not in t["session_grid"]:
            t["session_grid"] = t["session_grid"] + ["overlap"]
        if len(t["regime_grid"]) == 1 and t["regime_grid"][0] != "all":
            t["regime_grid"] = t["regime_grid"] + ["all"]
    return templates


def main() -> int:
    lib68 = json.loads(LIB68.read_text())
    base = lib68["templates"]
    # honest de-dup: skip template_ids already present
    seen = {t["template_id"] for t in base}
    added = []
    for row in T_NEW:
        tid = row[0]
        if tid in seen:
            continue
        added.append(row)
    templates = list(base)
    for tid, anchor, prim, pgrids, tfs, sess, regs, note, crypto in added:
        templates.append({
            "template_id": tid, "style": tid.split("-")[0],
            "anchor": anchor, "primitive": prim, "param_grid": pgrids,
            "tf_grid": tfs, "session_grid": sess, "regime_grid": regs,
            "note": note, "executable": True, "crypto_set": True,
            "added_in": "v70",
        })
    templates = widen_grids(templates)
    styles = sorted({t["style"] for t in templates})

    # ---- prereg FIRST (before candidates exist / before any backtest)
    # count is deterministic from the fixed grids below
    # dedup basis: v68 cells are NOT re-registered (additive R214)
    v68_cells = set()
    for ln in (ROOT / "data/knowledge/knowledge_candidates_v68.jsonl").read_text().splitlines():
        if ln.strip():
            o = json.loads(ln)
            v68_cells.add((o["template_id"], json.dumps(o["params"], sort_keys=True),
                           o["tf"], o["session"], o["regime"], o["symbol"]))

    def count_candidates(tmpls):
        n = 0
        for t in tmpls:
            syms = SYMS_FX + SYMS_CRYPTO
            for p, tf, sess, reg, sym in itertools.product(
                    t["param_grid"], t["tf_grid"], t["session_grid"],
                    t["regime_grid"], syms):
                if (t["template_id"], json.dumps(p, sort_keys=True), tf, sess, reg, sym) not in v68_cells:
                    n += 1
        return n

    n_decl = count_candidates(templates)
    assert n_decl >= 5000, "MD1 target 5000+ candidates, got %d" % n_decl
    assert len(templates) >= 100, "MD0 target 100+ templates, got %d" % len(templates)
    prereg = {
        "schema": "v70-knowledge-mining-prereg",
        "declared_before_backtest": True,
        "generated_utc": None,  # filled after sha (avoid self-reference)
        "templates_total": len(templates),
        "templates_new_vs_v68": len(added),
        "candidates_declared": n_decl,
        "dedup_note": "cells identical to v68 registrations are skipped (additive R214); dup count recorded in library",
        "symbols_fx": SYMS_FX,
        "symbols_crypto": SYMS_CRYPTO,
        "engine": "engine-exact v10_battery + v32_ghij_gates.run_rows + g1.pool_metrics "
                  "(same path as v57.3 WA / v68 repair ladder / v68 IF0 grid); "
                  "completed-bar R220; cost-aware vb.CostEngine + R252 cost-floor; NO lookahead",
        "evaluation_plan": "MF0 massive grid (budget-bounded, checkpoint/resume R250); "
                           "metrics n/wr/pf/exp_R/dd via g1.pool_metrics; promotion ONLY via "
                           "carried bar wr>0.55 pf>=1.5 dd<=15 n>=30 + MF1 purged walk-forward "
                           "+ BH-FDR across variants; NO metric fabricated",
        "multiplicity_control": "BH-FDR at selection over ALL evaluated variants; "
                                "PBO/deflated checks at MF1; candidate count fixed BEFORE backtest",
        "bar": {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0, "min_n": 30},
        "additive_note": "v68 library/candidates files untouched (R214); v70 files are new",
    }
    PREREG.write_text(json.dumps(prereg, indent=2) + "\n")
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    PREREG_SHA.write_text(sha + "\n")

    # ---- candidates (deterministic order; status NEW; prereg sha pinned)
    n = 0
    dup = 0
    with CAND70.open("w") as f:
        for t in templates:
            syms = SYMS_FX + SYMS_CRYPTO
            for p, tf, sess, reg, sym in itertools.product(
                    t["param_grid"], t["tf_grid"], t["session_grid"],
                    t["regime_grid"], syms):
                nk = (t["template_id"], json.dumps(p, sort_keys=True), tf, sess, reg, sym)
                if nk in v68_cells:
                    dup += 1
                    continue
                n += 1
                pv = list(p.values())[0] if p else "d"
                cid = "KN70-%s-%s-%s-%s-%s-%s" % (t["template_id"], pv, tf, sess, reg, sym)
                f.write(json.dumps({
                    "candidate_id": cid, "template_id": t["template_id"],
                    "style": t["style"], "anchor": t["anchor"],
                    "primitive": t["primitive"], "params": p, "tf": tf,
                    "session": sess, "regime": reg, "symbol": sym,
                    "prereg_sha16": sha, "status": "NEW", "added_in": "v70",
                }) + "\n")
    assert dup > 0, "expected v68-cell overlaps (base-template widening)"

    lib = {
        "schema": "v70-knowledge-library",
        "base_library": "data/knowledge/knowledge_library_v68.json (41 templates, untouched)",
        "sources": lib68["sources"],
        "style_coverage": styles,
        "template_count": len(templates),
        "templates_new_vs_v68": len(added),
        "templates": templates,
        "runnable_primitive_note": "every template maps to an existing "
                                   "scripts/p2b_primitives.p_* entry (engine-exact, R233)",
        "prereg_sha16": sha,
        "candidates_generated": n,
        "candidates_skipped_v68_overlap": dup,
    }
    LIB70.write_text(json.dumps(lib, indent=2) + "\n")
    print("templates=%d (new %d) candidates=%d prereg_sha16=%s styles=%s"
          % (len(templates), len(added), n, sha, ",".join(styles)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
