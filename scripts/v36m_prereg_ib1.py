#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB1 — PREREG GENERATOR (commits BEFORE the mining run).

Enumerates the pre-declared 500-variant grid (12 new families CA..CM, zero
overlap with v45 GB3 / v36k HB1 V2-W2-X2-Y-Z / v36k HB3 AA-AB-AC-AD), writes
docs/preregistration/v36m_mining_prereg_ib1.json, and asserts the disclosed N.

NO mining happens here. The run itself is scripts/v36m_mine_ib1.py which reads
this file and re-asserts the grid shape against it.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "preregistration" / "v36m_mining_prereg_ib1.json"

CORE6 = ["EURUSD", "USDJPY", "AUDJPY", "XAUUSD", "SPXUSD", "GBPJPY"]
WIDE8 = CORE6 + ["EURJPY", "XAGUSD"]

GRID: dict = {}

# CA rsi_extreme mean-reversion: 3 paramsets x tf{h1,h4} x dir{long,short} x Core6 = 72
GRID["CA_rsi_extreme_reversion"] = {
    "base_family_long": "rsi_extreme__p0__be1r_t__long",
    "base_family_short": "rsi_extreme__p0__be1r_t__short",
    "override_params": [{"rsi_n": 14, "buy": 30, "sell": 70},
                        {"rsi_n": 21, "buy": 25, "sell": 75},
                        {"rsi_n": 14, "buy": 25, "sell": 75}],
    "tfs": ["h1", "h4"], "symbols": CORE6, "filter": "none",
    "rationale": "hypothesis that 2-sigma RSI exhaustion entries with a 200-EMA "
                 "context generalize across FX majors/crosses, gold and the SPX "
                 "CFD on h1/h4 with costs included",
}

# CB zscore_mr: 4 paramsets x dir x Core6 = 48
GRID["CB_zscore_meanreversion"] = {
    "base_family_long": "zscore_mr__p0__be1r_t__long",
    "base_family_short": "zscore_mr__p0__be1r_t__short",
    "override_params": [{"z_n": 20, "entry_z": 2.0, "exit_z": 0.5},
                        {"z_n": 40, "entry_z": 2.0, "exit_z": 0.5},
                        {"z_n": 20, "entry_z": 2.5, "exit_z": 0.5},
                        {"z_n": 40, "entry_z": 2.5, "exit_z": 0.5}],
    "tfs": ["h1"], "symbols": CORE6, "filter": "none",
    "rationale": "hypothesis that rolling z-score reversion at 2.0/2.5 sigma "
                 "with z-exit at 0.5 is a genuine cross-asset mean-reversion edge",
}

# CC donchian_adapt: 2 paramsets x tf{h1,h4} x dir x Core6 = 48
GRID["CC_donchian_adaptive_breakout"] = {
    "base_family_long": "donchian_adapt__p0__R3__long",
    "base_family_short": "donchian_adapt__p0__R3__short",
    "override_params": [{"n_break": 20, "exit_n": 20}, {"n_break": 55, "exit_n": 20}],
    "tfs": ["h1", "h4"], "symbols": CORE6, "filter": "none",
    "rationale": "hypothesis that adaptive Donchian breakouts (20/55) with "
                 "channel exits carry trend edge on FX/metals/index h1-h4",
}

# CD inside_bar_break: squeeze_gate{true,false} x tf{h1} x dir x Wide8 = 32
GRID["CD_inside_bar_break_squeeze"] = {
    "base_family_long": "inside_bar_break__p0__R3__long",
    "base_family_short": "inside_bar_break__p0__R3__short",
    "override_params": [{"squeeze_gate": True}, {"squeeze_gate": False}],
    "tfs": ["h1"], "symbols": WIDE8, "filter": "none",
    "rationale": "hypothesis that mother-bar breakouts with/without a squeeze "
                 "precondition differ measurably in win-rate on the 8-symbol set",
}

# CE failure_fade: range_n{20,30,40} x dir x Wide8 = 48
GRID["CE_failure_fade"] = {
    "base_family_long": "failure_fade__p0__be1r_t__long",
    "base_family_short": "failure_fade__p0__be1r_t__short",
    "override_params": [{"range_n": 20}, {"range_n": 30}, {"range_n": 40}],
    "tfs": ["h4"], "symbols": WIDE8, "filter": "none",
    "rationale": "hypothesis that failed head-and-shoulders / range breaks fade "
                 "profitably at 20/30/40-bar range definitions",
}

# CF sweep_reclaim: 4 paramsets x dir x Core6 = 48
GRID["CF_sweep_reclaim"] = {
    "base_family_long": "sweep_reclaim__p0__be1r_t__long",
    "base_family_short": "sweep_reclaim__p0__be1r_t__short",
    "override_params": [{"swing_n": 10, "buffer_atr": 0.25},
                        {"swing_n": 10, "buffer_atr": 0.5},
                        {"swing_n": 20, "buffer_atr": 0.25},
                        {"swing_n": 20, "buffer_atr": 0.5}],
    "tfs": ["h1"], "symbols": CORE6, "filter": "none",
    "rationale": "hypothesis that liquidity-sweep reclaim entries (ICT-2022 "
                 "lineage, B7 anchors) generalize with wider buffers",
}

# CG nr_breakout: tf{h4,d1} x dir x Wide8 = 32
GRID["CG_nr_breakout"] = {
    "base_family_long": "nr_breakout__p0__R3__long",
    "base_family_short": "nr_breakout__p0__R3__short",
    "override_params": [{}],
    "tfs": ["h4", "d1"], "symbols": WIDE8, "filter": "none",
    "rationale": "hypothesis that NR7 narrow-range breakouts generalize on "
                 "h4/d1 bars across the wide universe",
}

# CH ma_cross: 2 paramsets x tf{h1,h4} x dir x Wide8 = 64
GRID["CH_ma_cross_trend"] = {
    "base_family_long": "ma_cross__p0__R3__long",
    "base_family_short": "ma_cross__p0__R3__short",
    "override_params": [{"fast": 10, "slow": 30}, {"fast": 20, "slow": 60}],
    "tfs": ["h1", "h4"], "symbols": WIDE8, "filter": "none",
    "rationale": "hypothesis that classic MA cross trend-following at 10/30 and "
                 "20/60 retains edge after costs on h1/h4",
}

# CI orb_session: buffer{0.1,0.25} x dir x Core6, tf m15 = 24
GRID["CI_orb_session"] = {
    "base_family_long": "orb_session__p0__R2__long",
    "base_family_short": "orb_session__p0__R2__short",
    "override_params": [{"buffer_atr": 0.1}, {"buffer_atr": 0.25}],
    "tfs": ["m15"], "symbols": CORE6, "filter": "none",
    "rationale": "hypothesis that opening-range breakout/reversal with small "
                 "ATR buffers carries intraday edge on m15",
}

# CJ lead-lag h4 comovement ext-2: 6 pairs x k{2,4} = 12 single-symbol variants
GRID["CJ_leadlag_h4_ext2"] = {
    "base_family_long": "pullback_ma__p1__be1r_t__long",
    "base_family_short": None,
    "pairs": [{"target": "XAGUSD", "lead": "XAUUSD"},
              {"target": "XAUUSD", "lead": "XAGUSD"},
              {"target": "SPXUSD", "lead": "JPXJPY"},
              {"target": "EURJPY", "lead": "EURUSD"},
              {"target": "AUDJPY", "lead": "AUDUSD"},
              {"target": "CHFJPY", "lead": "USDJPY"}],
    "k": [2, 4], "tfs": ["h4"],
    "rationale": "hypothesis that h4 lead-lag comovement between metal/index/"
                 "cross pairs gates pullback entries (extends W2 to h4 and new "
                 "pairs); SINGLE-SYMBOL BY CONSTRUCTION — G2 min_symbols=2 "
                 "cannot be met, metrics disclosed verbatim, verdicts FAIL "
                 "(same honest disclosure as W2)",
}

# CL vol-percentile squeeze: pctile{60,75} x tf{h1,h4} x dir x Core6 = 48
GRID["CL_volpercentile_squeeze"] = {
    "base_family_long": "squeeze_break__p1__mm__long",
    "base_family_short": "squeeze_break__p1__mm__short",
    "override_params": [],
    "tfs": ["h1", "h4"], "symbols": CORE6,
    "filter": {"type": "vol_pctile", "window": 500,
               "pctiles": [60, 75],
               "spec": "keep entries only when ATR14/price >= its own trailing "
                       "500-bar p60/p75 (rolling, current bar included — no "
                       "future data, R48); extends HB1 V2 fixed floors to a "
                       "scale-free adaptive gate"},
    "rationale": "hypothesis that squeeze breakouts need adaptive volatility "
                 "context, not fixed floors",
}

# CM dow pullback: dow_set{mon_wed,thu_fri} x dir x Core6 = 24
GRID["CM_dayofweek_pullback"] = {
    "base_family_long": "pullback_ma__p1__be1r_t__long",
    "base_family_short": "pullback_ma__p1__be1r_t__short",
    "override_params": [],
    "tfs": ["h1"], "symbols": CORE6,
    "filter": {"type": "dow", "sets": {"mon_wed": [0, 1, 2], "thu_fri": [3, 4]},
               "spec": "entries only on UTC weekdays in the set (entry-side "
                       "calendar filter on ts bar; no future data, R48)"},
    "rationale": "hypothesis that MA-pullback edge concentrates early vs late "
                 "week (positioning/flow seasonality)",
}


def main() -> int:
    counts = {}
    total = 0
    for fam_id, g in GRID.items():
        filt = g.get("filter") if isinstance(g.get("filter"), dict) else None
        if "pairs" in g:
            n = len(g["pairs"]) * len(g["k"])
        elif filt and filt.get("type") == "vol_pctile":
            n = len(filt["pctiles"]) * len(g["tfs"]) * 2 * len(g["symbols"])
        elif filt and filt.get("type") == "dow":
            n = len(filt["sets"]) * 2 * len(g["symbols"])
        else:
            n = len(g["override_params"]) * len(g["tfs"]) * \
                (2 if g.get("base_family_short") else 1) * len(g["symbols"])
        counts[fam_id] = n
        total += n
    assert total == 500, "grid N drifted: %d != 500" % total

    prereg = {
        "schema": "v36m-IB1-mining-prereg",
        "created_utc": "2026-12-19T11:10:00Z",
        "author": "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>",
        "owner_words": "PHASE 3K (v36) MASSIVE: AUTHORIZE MASSIVE MINING (500+ "
                       "candidates); disclose N+BH-FDR; target >=50 enqueued if "
                       "gates pass. KEEP BAR. No REAL orders; no bar lowering; no "
                       "fabrication; no auto-promotion; shadow rc=7.",
        "commit_before_run": True,
        "supersedes_note": "extends v45 GB3 (Tracks V/W/X), v36k HB1 "
                           "(V2/W2/X2/Y/Z, N=150) and v36k HB3 (AA/AB/AC/AD, "
                           "N=120); all CA..CM families are NEW — zero grid-cell "
                           "overlap with any prior cycle (verified by family/"
                           "primitive/param/tf/filter enumeration)",
        "disclosure": {
            "N_total_variants": total,
            "N_per_family": counts,
            "cycle_mining_history": "v45 GB3 + v36k HB1 (150) + v36k HB3 (120) "
                                    "= 270 prior variants, all honest zero; "
                                    "this cycle adds 500 (running total 770)",
            "data_window": "data/universe/histdata committed store, years "
                           "2024-2025 (FX/metals/index CFD M1-derived bars)",
            "engine": "scripts/v10_battery.py UNCHANGED "
                      "(load_series/indicators/apply_masks/replay_fast/"
                      "gate_filter); entry-side filters only (R15)",
            "costs": "v10 CostEngine verbatim (spread+commission+slip+swap); "
                     "costs INCLUDED in every metric (net_r)",
            "crypto_note": "Crypto series not wired to load_series in this "
                           "environment (binance_vision manifest store only) — "
                           "FX/metals/index universe substituted, in writing, "
                           "as in v45 GB3 and v36k HB1/HB3 (disclosed, not "
                           "silent)",
            "device_data_note": "device full data remains unavailable (device "
                                "down 24h29m per IA1-IA5 checkpoint a681fdb) — "
                                "runs on the committed histdata universe, same "
                                "as HB1/HB3 (disclosed)",
            "shuffle_attribution_map": "shuffle-attribution := pre-declared "
                                       "sign-flip permutation test on pooled "
                                       "mean net_r (v45 GB3 verbatim: 1000 "
                                       "shuffles, seed 20261219, one-sided); "
                                       "P1-P5 mapping := five pre-declared gate "
                                       "stages G1-G5 below; forward promotion "
                                       "gates P1 SPRT / P5 FULL-B6 NOT touched "
                                       "(R10)",
        },
        "hypotheses": GRID,
        "gates": {
            "per_symbol_base_G1": {"win_rate_min": 0.55, "profit_factor_min": 1.5,
                                   "max_dd_pct_max": 15.0,
                                   "min_n_per_symbol": 50},
            "config_level_G2": {"min_pooled_n": 200, "min_symbols": 2},
            "regime_G3": "pooled ADX classes: trend (ADX>=25) >= 25 trades AND "
                         "range (ADX<20) >= 25 trades (v45 operationalization "
                         "verbatim)",
            "oos_G4": {"t_split_frac": 0.7, "oos_min_n": 60, "oos_pf_min": 1.3,
                       "oos_wr_min": 0.52},
            "multiplicity_G5": {"method": "sign-flip permutation test on pooled "
                                "mean net_r (one-sided, 1000 shuffles, seed "
                                "20261219); non-passing configs assigned p=1.0 "
                                "(whole family included)",
                                "bh_fdr_q": 0.10,
                                "scope": "ALL 500 tested variants family-wide "
                                "(not only passers)"},
        },
        "enqueue_rule": "config passes G1 on EVERY symbol in its grid AND G2 AND "
                        "G3 AND G4 AND BH-FDR reject; else NO enqueue (R45); "
                        "enqueue cap 50 per owner R55 target (>=50 enqueued if "
                        "gates pass) — enqueue is a separate executor patch "
                        "decision documented in the IB1 checkpoint, only if "
                        "survivors exist",
        "determinism": "seed 20261219 for permutation; variant enumeration order "
                       "fixed by this file; parallel execution (if used) must "
                       "produce metric-parity with sequential (v36k HB2 parity "
                       "harness)",
        "honesty": "honest zero allowed and NOT a failure of the mission; no "
                   "bar lowering (R10); no gate weakening; results serialized "
                   "verbatim including all failing metrics",
    }
    OUT.write_text(json.dumps(prereg, indent=1) + "\n")
    print("prereg written: %s (N=%d)" % (OUT, total))
    for k, v in counts.items():
        print("  %-32s %4d" % (k, v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
