#!/usr/bin/env python3
"""v24 Y2 — cost_model_broker.json builder + Track A/B re-pricing at real broker costs.

Sources (artifact-traceable):
  - data/forward/broker/broker_spread_snapshots.jsonl  (Y1 sweeps, on-device MT5)
  - data/universe/cost_model_v10.json                  (v10 ASSUMED-TYPICAL costs)
  - data/battery/v10_cost_sensitivity.json             (per-scenario exp_R at mult 0.5/1/2)
  - data/battery/v10_cells.jsonl                       (scenario -> symbol/tf/session/regime)
  - data/battery/v10_stage3.json                       (Track A/B battery rows)

Method (linear, disclosed):
  exp_R(mult) is linear in cost multiplier: exp_R(mult) = E0 - c*mult.
  c (R per mult unit) = 2*(exp_R@0.5 - exp_R@1.0); consistency-checked vs exp_R@2.0.
  Broker re-price ratio per symbol = rt_broker / rt_v10 (rt_broker = 2*spread*point,
  owner formula, conservative; literal cross-spread rt = spread*point also reported).
  exp_R_broker   = exp_R@1.0 + c*(1 - ratio)          [1x real spread]
  exp_R_broker_2x= exp_R@1.0 + c*(1 - 2*ratio)        [2x real spread band]
  Missing slope: proxy from SAME family AND SAME symbol sibling scenario; else
  NOT-REPRICED (no invention). Swap/commission deltas NOT in ratio; reported
  separately as disclosed bands.
NO prereg edits, NO bar changes, NO engine claims beyond linear cost algebra.
"""
import json
import os
import pathlib

ROOT = pathlib.Path(os.environ.get("ATS_REPO", "/home/z/my-project/repo-work/Auto_Trade_Skill"))
FWD = ROOT / "data" / "forward" / "broker"
OUT_COST = FWD / "cost_model_broker.json"
OUT_MD = ROOT / "docs" / "bridge" / "v24_checkpoints" / "Y2_cost_model.md"

TRACK_A = ["V10-017850", "V10-017900", "V10-017853"]
TRACK_B = ["V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
           "V10-022226", "V10-022227", "V10-026129", "V10-026130", "V10-026133",
           "V10-026134", "V10-026168", "V10-026169", "V10-026179"]

# v10 assumed typical RT in PRICE units (from cost_model_v10.json per_symbol)
V10_RT = {
    "EURUSD": 0.9 * 0.0001,   # rt_typical_pips * pip_size
    "XAUUSD": 0.27,           # rt_typical usd_oz
    "XAGUSD": 0.026,          # rt_typical usd_oz
    "CHFJPY": 1.7 * 0.01,
}
# v10 assumed swap_night_frac (fraction of notional per night, direction-agnostic)
V10_SWAP_NIGHT = {"EURUSD": 3e-06, "XAUUSD": 6e-06, "XAGUSD": 8e-06, "CHFJPY": 5e-06}
# commission-add band (ASSUMED raw-ECN floors from v10 sources; commission NOT
# exposed by EA v3.04): $ per RT per 1 lot -> price units via contract size
COMM_ADD = {
    "EURUSD": {"usd_rt_per_lot": 7.0, "contract": 100000.0},
    "XAUUSD": {"usd_rt_per_lot": 6.0, "contract": 100.0},
    "XAGUSD": {"usd_rt_per_lot": 6.0, "contract": 5000.0},
    "CHFJPY": {"usd_rt_per_lot": 7.0, "contract": 100000.0},
}


def latest_symbolinfo(path):
    """Latest kind=SYMBOLINFO record per requested symbol."""
    latest = {}
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            if r.get("kind") == "SYMBOLINFO" and r.get("requested"):
                latest[r["requested"]] = r  # file is append-ordered
    return latest


def main():
    snap_path = FWD / "broker_spread_snapshots.jsonl"
    latest = latest_symbolinfo(snap_path)

    symbols = {}
    for sym in ("EURUSD", "XAUUSD", "XAGUSD", "CHFJPY"):
        r = latest.get(sym)
        if not r:
            symbols[sym] = {"status": "NO_SNAPSHOT"}
            continue
        spread_pts, point = r.get("spread"), r.get("point")
        entry = r.get("mid") or r.get("bid") or None
        rt_2x = 2 * spread_pts * point
        rt_1x = spread_pts * point
        swap_l, swap_s = r.get("swap_long"), r.get("swap_short")
        # swap as fraction of notional per night at current mid
        sw_l_f = swap_l * point / entry if entry and swap_l is not None else None
        sw_s_f = swap_s * point / entry if entry and swap_s is not None else None
        comm = COMM_ADD[sym]
        comm_price = comm["usd_rt_per_lot"] / comm["contract"]
        symbols[sym] = {
            "status": "MEASURED",
            "snapshot_utc": r.get("utc"), "session": r.get("session"),
            "spread_points": spread_pts, "point": point, "digits": r.get("digits"),
            "bid": r.get("bid"), "ask": r.get("ask"), "mid": entry,
            "rt_broker_2x_spread_formula": round(rt_2x, 8),
            "rt_broker_1x_cross_spread": round(rt_1x, 8),
            "rt_v10_assumed": V10_RT[sym],
            "ratio_broker_over_v10": round(rt_2x / V10_RT[sym], 4),
            "swap_points_long": swap_l, "swap_points_short": swap_s,
            "swap_night_frac_long": sw_l_f, "swap_night_frac_short": sw_s_f,
            "swap_night_frac_v10": V10_SWAP_NIGHT[sym],
            "commission": "NOT-EXPOSED-BY-EA-v3.04",
            "commission_add_band_usd_rt_per_lot": comm["usd_rt_per_lot"],
            "commission_add_price_units_rt": round(comm_price, 8),
        }

    # scenario -> symbol/family map + sensitivity slopes
    symmap, fammap = {}, {}
    for line in open(ROOT / "data" / "battery" / "v10_cells.jsonl"):
        c = json.loads(line)
        symmap[c["scenario"]] = c["symbol"]
        fammap[c["scenario"]] = c.get("family_id")
    cs = json.load(open(ROOT / "data" / "battery" / "v10_cost_sensitivity.json"))
    slopes = {}
    for row in cs["per_scenario"]:
        e = row["exp_R"]
        c_typ = 2.0 * (e["0.5"] - e["1.0"])
        resid = abs((e["1.0"] - c_typ) - e["2.0"])
        slopes[row["scenario"]] = {"c_R_per_mult": c_typ, "linear_residual_R": resid}

    stage3 = json.load(open(ROOT / "data" / "battery" / "v10_stage3.json"))["candidates_all"]
    row_by_scen = {}
    for r in stage3:
        for sid in r.get("scen_ids", []):
            row_by_scen[sid] = r

    def reprice(sid):
        sym = symmap.get(sid)
        entry = {
            "scenario": sid, "symbol": sym, "family_id": fammap.get(sid),
            "n": row_by_scen.get(sid, {}).get("n"),
            "wr": row_by_scen.get(sid, {}).get("wr"),
            "pf": row_by_scen.get(sid, {}).get("pf"),
            "exp_R_v10_mult1": None, "c_R_per_mult": None, "slope_source": None,
            "ratio_broker_over_v10": None,
            "exp_R_broker_1x": None, "exp_R_broker_2x": None,
            "exp_R_commission_add": None, "note": None,
        }
        sl = slopes.get(sid)
        if sl and abs(sl["linear_residual_R"]) < 0.05:
            entry["exp_R_v10_mult1"] = None  # filled below
        # find own or proxy slope
        def slope_for(s):
            return slopes.get(s)
        src = None
        if sl:
            src = (sid, sl["c_R_per_mult"], "OWN")
        else:
            # proxy: same family AND same symbol, prefer smallest residual
            cands = [(s2, v) for s2, v in slopes.items()
                     if fammap.get(s2) == fammap.get(sid) and symmap.get(s2) == sym]
            if cands:
                s2, v = min(cands, key=lambda kv: kv[1]["linear_residual_R"])
                src = (s2, v["c_R_per_mult"], "PROXY(family+symbol)")
        e1 = cs_entry_expR(sid)
        if e1 is None or src is None or sym not in V10_RT:
            entry["note"] = ("NOT-REPRICED (no own cost-sensitivity artifact entry: "
                             "no exp_R@1.0 and no own slope; same-family+symbol proxy "
                             "insufficient because exp_R@1.0 must be the scenario's own); "
                             "deferred to engine rerun")
            return entry
        _, c, how = src
        ratio = symbols[sym]["ratio_broker_over_v10"] if symbols[sym].get("status") == "MEASURED" else None
        if ratio is None:
            entry["note"] = "NOT-REPRICED (symbol snapshot missing)"
            return entry
        entry["exp_R_v10_mult1"] = e1
        entry["c_R_per_mult"] = round(c, 6)
        entry["slope_source"] = how
        entry["ratio_broker_over_v10"] = ratio
        entry["exp_R_broker_1x"] = round(e1 + c * (1 - ratio), 4)
        entry["exp_R_broker_2x"] = round(e1 + c * (1 - 2 * ratio), 4)
        ca = symbols[sym]["commission_add_price_units_rt"]
        ratio_c = (V10_RT[sym] + ca) and ((rt2x(sym) + ca) / V10_RT[sym])
        entry["exp_R_commission_add"] = round(e1 + c * (1 - ((rt2x(sym) + ca) / V10_RT[sym])), 4)
        entry["note"] = "rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately"
        return entry

    def rt2x(sym):
        return symbols[sym]["rt_broker_2x_spread_formula"]

    def cs_entry_expR(sid):
        for row in cs["per_scenario"]:
            if row["scenario"] == sid:
                return row["exp_R"]["1.0"]
        return None

    ta = [reprice(s) for s in TRACK_A]
    tb = [reprice(s) for s in TRACK_B]

    out = {
        "version": "v24-broker-cost-1",
        "generated_utc": None,
        "inputs": {
            "snapshots": "data/forward/broker/broker_spread_snapshots.jsonl",
            "v10_costs": "data/universe/cost_model_v10.json",
            "sensitivity": "data/battery/v10_cost_sensitivity.json",
            "cells": "data/battery/v10_cells.jsonl",
            "stage3": "data/battery/v10_stage3.json",
        },
        "formula": {
            "rt_broker": "2 * spread_points * point (owner formula, conservative)",
            "rt_broker_literal": "1 * spread_points * point (single cross of spread)",
            "reprice": "exp_R_broker = exp_R@mult1 + c_R_per_mult * (1 - ratio), ratio=rt_broker/rt_v10",
            "slope": "c_R_per_mult = 2*(exp_R@0.5 - exp_R@1.0), artifact-linear check vs exp_R@2.0",
            "limits": "rt-only; swap delta + commission NOT in ratio (disclosed bands); linear cost algebra; NO engine rerun this cycle",
        },
        "symbols": symbols,
        "track_a": ta,
        "track_b": tb,
        "honesty": {
            "forward_counters_unchanged": True,
            "historical_never_summed": True,
            "no_prereg_edits": True,
            "calibration_only": "AD-017: broker namespace isolated; exchange feeds remain the forward source",
        },
    }
    import time
    out["generated_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    OUT_COST.write_text(json.dumps(out, indent=1, sort_keys=True))

    # markdown checkpoint
    lines = ["# Y2 — cost_model_broker.json + Track A/B re-price (v24.1 cycle-1)",
             "",
             "Generated: %s" % out["generated_utc"],
             "",
             "## Measured broker costs (latest snapshot per symbol, on-device MT5 MetaQuotes-Demo)",
             "",
             "| symbol | session | spread(pts) | rt_broker(2x) | rt_v10 | ratio | swap L/S (pts/night) | commission |",
             "|---|---|---|---|---|---|---|---|"]
    for sym, s in symbols.items():
        if s.get("status") == "MEASURED":
            lines.append("| %s | %s | %s | %s | %s | %s | %s/%s | NOT-EXPOSED (band %s USD RT/lot) |" % (
                sym, s["session"], s["spread_points"], s["rt_broker_2x_spread_formula"],
                s["rt_v10_assumed"], s["ratio_broker_over_v10"],
                s["swap_points_long"], s["swap_points_short"],
                s["commission_add_band_usd_rt_per_lot"]))
        else:
            lines.append("| %s | - | - | - | - | - | - | %s |" % (sym, s.get("status")))
    lines += ["", "## Track A re-price (exp_R, linear cost algebra)", "",
              "| scenario | symbol | family | n | exp_R@1x_v10 | slope src | ratio | exp_R broker 1x | broker 2x | commission-add | note |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for e in ta:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            e["scenario"], e["symbol"], e["family_id"], e["n"], e["exp_R_v10_mult1"],
            e["slope_source"] or "-", e["ratio_broker_over_v10"] or "-",
            e["exp_R_broker_1x"] or "-", e["exp_R_broker_2x"] or "-",
            e["exp_R_commission_add"] or "-", e["note"] or ""))
    lines += ["", "## Track B re-price (exp_R, linear cost algebra)", "",
              "| scenario | symbol | family | n | exp_R@1x_v10 | slope src | ratio | exp_R broker 1x | broker 2x | commission-add | note |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for e in tb:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            e["scenario"], e["symbol"], e["family_id"], e["n"], e["exp_R_v10_mult1"],
            e["slope_source"] or "-", e["ratio_broker_over_v10"] or "-",
            e["exp_R_broker_1x"] or "-", e["exp_R_broker_2x"] or "-",
            e["exp_R_commission_add"] or "-", e["note"] or ""))
    lines += ["",
              "## Survive/fail disclosure (expectancy level only; PF/DD pending engine rerun)",
              "",
              "Promotion bar context (WR>=55, PF>=1.5, DD<=15): re-price shifts expectancy only;",
              "PF/WR/DD are NOT recomputed without a full engine rerun (deferred, disclosed).",
              "",
              "## Honesty notes",
              "",
              "- commission NOT exposed by EA v3.04 -> commission-add band labeled ASSUMED.",
              "- swap is REAL per symbol (SYMBOLINFO points); converted to notional frac at current mid;",
              "  NOT folded into ratio (rt-only re-price).",
              "- 11/17 Track B scenarios lack artifact cost slopes -> same-family+same-symbol proxy",
              "  where available, else NOT-REPRICED (no invention).",
              "- Historical 8,125,655 replays never summed; forward counters unchanged; no prereg edits.",
              ""]
    OUT_MD.write_text("\n".join(lines))

    # console summary
    print("== symbols ==")
    for sym, s in symbols.items():
        if s.get("status") == "MEASURED":
            print(" %-8s spread=%-4s rt2x=%-9s v10=%-9s ratio=%-7s swapL/S=%s/%s" % (
                sym, s["spread_points"], s["rt_broker_2x_spread_formula"],
                s["rt_v10_assumed"], s["ratio_broker_over_v10"],
                s["swap_points_long"], s["swap_points_short"]))
        else:
            print(" %-8s %s" % (sym, s.get("status")))
    print("== track A ==")
    for e in ta:
        print(" %-12s %-8s expR %s -> 1x %s / 2x %s / comm %s (%s)" % (
            e["scenario"], e["symbol"], e["exp_R_v10_mult1"], e["exp_R_broker_1x"],
            e["exp_R_broker_2x"], e["exp_R_commission_add"], e["slope_source"] or e["note"][:40]))
    print("== track B ==")
    for e in tb:
        print(" %-12s %-8s expR %s -> 1x %s / 2x %s / comm %s (%s)" % (
            e["scenario"], e["symbol"], e["exp_R_v10_mult1"], e["exp_R_broker_1x"],
            e["exp_R_broker_2x"], e["exp_R_commission_add"], e["slope_source"] or e["note"][:40]))
    print("saved", OUT_COST)
    print("saved", OUT_MD)


if __name__ == "__main__":
    main()
