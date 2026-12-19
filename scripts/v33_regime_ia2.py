#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA2 — REGIME ATLAS v4 RUN (prereg committed BEFORE run, R13).

NEW hypothesis class: DWELL-AGE gating on the SAME frozen reference states
(XAUUSD_d1 gmm/hmm from v313k_ia1_states.npz sha16 2db0980e7130ae1f, NOT refit).
Grid = 2 models x 2 cfgs (base, hc126) x 3 states x 2 age-classes (fresh <5d,
mature >=5d) = N=24 pooled variants. Gates = v383j ladder VERBATIM (asserts).
Reference-state semantics = 3L IE1 VERBATIM (signal bar day-D gated by day-D state;
entry at D+1 00:00 when day-D is completed — verified leak-free in 3M IA0).
Descriptive: dwell/transition refresh from the frozen sequences + regime-conditional
expectancy for ALL families in the committed mining row ledgers. Survivors => Track X
(gmm leg) / Track Y (hmm leg) staging SEPARATE commits ONLY. No orders; counters
untouched; honest zero allowed.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import time
import zlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v383j_mine_ib1 as m1  # noqa: E402  (reg_of / permutation_p / bh_fdr)
import v313k_engine as en  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v33_regime_prereg_ia2.json"
STATES_NPZ = ROOT / "data" / "battery" / "v313k_ia1_states.npz"
STATES_SHA16 = "2db0980e7130ae1f"
OUT = ROOT / "data" / "battery" / "v33_ia2_atlas_results.json"
SEED = 20261219
SYMS = ("XAUUSD", "XAGUSD")
TF = "d1"
AGE_K = 5


def sha16(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def state_ages(st: np.ndarray) -> np.ndarray:
    """Days the state has been unchanged ending at each index (>=1)."""
    n = len(st)
    age = np.ones(n, dtype=np.int64)
    for i in range(1, n):
        age[i] = age[i - 1] + 1 if st[i] == st[i - 1] else 1
    return age


def ref_map(ref_ts, values, bar_ts):
    j = np.searchsorted(ref_ts, bar_ts, side="right") - 1
    out = np.full(len(bar_ts), -1, dtype=np.int64)
    ok = j >= 0
    out[ok] = values[j[ok]]
    return out


def run_ref_state_gated(scen, sym, s, ind, ce_, ref_ts, st_ref, age_ref, stt, fresh):
    """3L IE1 run_state_gated pattern VERBATIM + dwell-age mask (new class)."""
    sc = dict(scen)
    sc["symbol"] = sym
    P = dict(scen["params"])
    P["_tf"] = TF
    fn = vb.prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        return {"error": "unknown_primitive"}
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"error": "%s: %s" % (type(exc).__name__, exc)}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, sc, sig, ind, ce_, None)
    st_bar = ref_map(ref_ts, st_ref, s["ts"])
    age_bar = ref_map(ref_ts, age_ref, s["ts"])
    mask = st_bar == stt
    mask &= (age_bar < AGE_K) if fresh else (age_bar >= AGE_K)
    dirr = np.where(mask, dirr, 0)
    mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sc["exit_family"], ind, mm)
    trades = vb.gate_filter(ce_, sc, trades)
    rows = []
    adx = ind["adx14"]
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, \
            hour_in, ts_out, skipped, _ = t
        c = ce_.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        net = gross - c
        i_at = min(int(np.searchsorted(s["ts"], ts_in, side="left")), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else \
            (2 if (np.isfinite(a) and a < 20) else 0)
        rows.append((ts_in, net / risk_ret if risk_ret > 0 else 0.0, reg,
                     0 if sym == "XAUUSD" else 1))
    return {"rows": rows}


def slice_metrics(rows):
    n = len(rows)
    out = {"n": n}
    if not n:
        return out
    rs = np.array([r[1] for r in rows], dtype=np.float64)
    gw = rs[rs > 0].sum()
    gl = abs(rs[rs <= 0].sum())
    eq = np.empty(n + 1)
    eq[0] = 10000.0
    for k in range(n):
        eq[k + 1] = eq[k] * (1 + vb.RISK * rs[k])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    out.update({
        "win_rate": round(float((rs > 0).mean()), 6),
        "profit_factor": round(float(gw / gl), 6) if gl > 0 else (999.0 if gw > 0 else 0.0),
        "expectancy_R": round(float(rs.mean()), 6),
        "max_dd_pct": round(dd, 4),
        "reg_counts": {0: sum(1 for r in rows if r[2] == 0),
                       1: sum(1 for r in rows if r[2] == 1),
                       2: sum(1 for r in rows if r[2] == 2)},
    })
    return out


REF = {}


def variant_task(args):
    model, cfg_tag, scen, stt, fresh = args
    ce = vb.CostEngine()
    ref_ts = REF["ts"]
    st_ref = REF[model]
    age_ref = REF["%s_age" % model]
    pooled, per_sym = [], {}
    for sym in SYMS:
        s = vb.load_series(sym, TF)
        if s is None:
            per_sym[sym] = {"error": "no_data"}
            continue
        ind = vb.indicators(s)
        r = run_ref_state_gated(scen, sym, s, ind, ce, ref_ts, st_ref, age_ref,
                                stt, fresh)
        if "error" in r:
            per_sym[sym] = r
            continue
        per_sym[sym] = slice_metrics(r["rows"])
        pooled.extend(r["rows"])
    ac = "FRESH" if fresh else "MATURE"
    return {"id": "RG4-%s-%s-POOLEDMETALS-long-s%d-%s" % (model.upper(), cfg_tag, stt, ac),
            "model": model, "cfg_tag": cfg_tag, "state": stt, "age_class": ac,
            "per_symbol": per_sym, "pooled_rows": pooled}


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    assert sha16(STATES_NPZ) == STATES_SHA16, "frozen 3K states artifact drifted"
    # gates: threshold identity vs v383j prereg (R10)
    g = json.loads((ROOT / "docs" / "preregistration" /
                    "v383j_regime_prereg_ic1.json").read_text())["gates"]
    b, c2, o = g["per_symbol_base_G1"], g["config_level_G2"], g["g4_oos"] if "g4_oos" in g else g["oos_G4"]
    assert (b["win_rate_min"], b["profit_factor_min"], b["max_dd_pct_max"],
            b["min_n_per_symbol"]) == (0.55, 1.5, 15.0, 50)
    assert (c2["min_pooled_n"], c2["min_symbols"]) == (200, 2)
    assert (o["t_split_frac"], o["oos_min_n"], o["oos_pf_min"], o["oos_wr_min"]) == \
        (0.7, 60, 1.3, 0.52)
    assert g["multiplicity_G5"]["bh_fdr_q"] == 0.1
    assert prereg["grid"]["n_total_pooled_variants"] == 24

    # ---- frozen reference states + ages ----------------------------------------
    global REF
    z = np.load(STATES_NPZ, allow_pickle=True)
    REF = {"ts": z["XAUUSD_d1_ts"].astype(np.int64),
           "gmm": z["XAUUSD_d1_gmm"].astype(np.int64),
           "hmm": z["XAUUSD_d1_hmm"].astype(np.int64)}
    REF["gmm_age"] = state_ages(REF["gmm"])
    REF["hmm_age"] = state_ages(REF["hmm"])

    # ---- descriptive: dwell/transition refresh (frozen sequences, no refit) ----
    def dwell_trans(st):
        changes = np.nonzero(np.diff(st) != 0)[0]
        runs = np.diff(np.concatenate([[-1], changes, [len(st) - 1]]))
        dwell = {"mean": round(float(runs.mean()), 4), "median": float(np.median(runs)),
                 "p90": float(np.percentile(runs, 90)), "n_runs": int(len(runs))}
        trans = np.zeros((3, 3), dtype=np.int64)
        for a, b_ in zip(st[:-1], st[1:]):
            if 0 <= a < 3 and 0 <= b_ < 3:
                trans[a, b_] += 1
        rs_ = trans.sum(1, keepdims=True)
        rs_[rs_ == 0] = 1
        shares = {int(k): round(float((st == k).mean()), 6) for k in range(3)}
        return {"dwell_stats": dwell, "transition_probs_rownorm":
                np.round(trans / rs_, 6).tolist(), "state_shares": shares}

    desc = {"gmm": dwell_trans(REF["gmm"]), "hmm": dwell_trans(REF["hmm"])}

    # ---- descriptive: regime-conditional expectancy ALL families ---------------
    tbl = {}
    total_rows = 0
    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        zz = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = zz["ids"], zz["ts"], zz["net_r"]
        for i in range(len(ids)):
            fam = str(ids[i]).split("-")[0]
            total_rows += 1
            j = int(np.searchsorted(REF["ts"], ts_[i], side="right")) - 1
            if j < 0:
                continue
            for tag in ("gmm", "hmm"):
                stv = int(REF[tag][j])
                av = int(REF["%s_age" % tag][j])
                ac = "fresh" if av < AGE_K else "mature"
                d = tbl.setdefault(fam, {}).setdefault("%s_s%d_%s" % (tag, stv, ac), [0, 0.0])
                d[0] += 1
                d[1] += float(rs_[i])
    expectancy = {fam: {k: {"n": n, "expectancy_R": round(e / n, 6) if n else None}
                        for k, (n, e) in sorted(d.items())}
                  for fam, d in sorted(tbl.items())}

    # ---- pooled variant grid N=24 ----------------------------------------------
    cfgs = [("base", m1.reg_of("tsmom_daily__p0__R4__long", {})),
            ("hc126", m1.reg_of("tsmom_daily__p0__R4__long", {"horizon_cap": 126}))]
    tasks = [(model, tag, scen, stt, fresh)
             for model in ("gmm", "hmm") for tag, scen in cfgs
             for stt in (0, 1, 2) for fresh in (True, False)]
    assert len(tasks) == 24
    results = en.parallel_map(variant_task, tasks, workers=2)
    assert len(results) == 24, "F-3 grid incomplete"

    # ---- gate ladder (v383j VERBATIM) -------------------------------------------
    variant_verdicts, pvals = [], []
    for r in sorted(results, key=lambda x: x["id"]):
        per = r["per_symbol"]
        v = {"id": r["id"], "model": r["model"], "cfg_tag": r["cfg_tag"],
             "state": r["state"], "age_class": r["age_class"],
             "per_symbol": {k: {kk: vv.get(kk) for kk in
                                ("n", "win_rate", "profit_factor",
                                 "expectancy_R", "max_dd_pct")}
                            for k, vv in per.items()},
             "verdict": "FAIL"}
        errs = [k for k, vv in per.items() if "error" in vv]
        if errs:
            v["fail_stage"] = "data_error:%s" % ",".join(errs)
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        base_pass = [sym for sym in SYMS
                     if per[sym].get("n", 0) >= b["min_n_per_symbol"]
                     and per[sym].get("win_rate") is not None
                     and per[sym]["win_rate"] >= b["win_rate_min"]
                     and per[sym].get("profit_factor") is not None
                     and per[sym]["profit_factor"] >= b["profit_factor_min"]
                     and per[sym].get("max_dd_pct") is not None
                     and per[sym]["max_dd_pct"] <= b["max_dd_pct_max"]]
        v["g1_base_pass_symbols"] = base_pass
        regs = [sum(1 for x in r["pooled_rows"] if x[2] == j) for j in range(3)]
        v["reg_counts_pooled"] = regs
        if len(base_pass) < c2["min_symbols"]:
            v["fail_stage"] = "per_symbol_base_or_min_symbols"
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        rows = r["pooled_rows"]
        rs = np.array([x[1] for x in rows], dtype=np.float64)
        v["pooled_n"] = int(len(rs))
        if len(rs) < c2["min_pooled_n"]:
            v["fail_stage"] = "pooled_n"
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        wr = float((rs > 0).mean())
        gw = rs[rs > 0].sum()
        gl = abs(rs[rs <= 0].sum())
        pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
        v["pooled_wr"] = round(wr, 6)
        v["pooled_pf"] = round(pf, 6)
        v["pooled_exp_R"] = round(float(rs.mean()), 6)
        regimes_ok = regs[1] >= 25 and regs[2] >= 25
        v["regimes_ok"] = regimes_ok
        if not (wr >= b["win_rate_min"] and pf >= b["profit_factor_min"] and regimes_ok):
            v["fail_stage"] = "pooled_gates"
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        ts_arr = np.array([x[0] for x in rows], dtype=np.float64)
        ts_sorted = np.sort(ts_arr)
        t_split = ts_sorted[0] + o["t_split_frac"] * (ts_sorted[-1] - ts_sorted[0])
        oos = rs[ts_arr >= t_split]
        ins = rs[ts_arr < t_split]
        v["oos_n"] = int(len(oos))
        if len(oos) < o["oos_min_n"] or len(ins) < 5:
            v["fail_stage"] = "oos_min_n"
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        ogw = oos[oos > 0].sum()
        ogl = abs(oos[oos <= 0].sum())
        opf = float(ogw / ogl) if ogl > 0 else (999.0 if ogw > 0 else 0.0)
        owr = float((oos > 0).mean())
        v["oos_pf"] = round(opf, 6)
        v["oos_wr"] = round(owr, 6)
        if not (opf >= o["oos_pf_min"] and owr >= o["oos_wr_min"]):
            v["fail_stage"] = "oos_gates"
            pvals.append(1.0)
            variant_verdicts.append(v)
            continue
        rng = np.random.RandomState((SEED + zlib.crc32(r["id"].encode())) % (2**31))
        p = m1.permutation_p(rs, rng)
        v["perm_p"] = p
        pvals.append(p)
        v["verdict"] = "PASS_pending_BH"
        variant_verdicts.append(v)
    assert len(pvals) == 24 and len(variant_verdicts) == 24, "F-3 completeness fail"
    reject = m1.bh_fdr(pvals, g["multiplicity_G5"]["bh_fdr_q"])
    survivors_x, survivors_y = [], []
    for v, rej in zip(variant_verdicts, reject):
        v["bh_reject_q010"] = bool(rej)
        if rej and v.get("verdict") == "PASS_pending_BH":
            v["verdict"] = "PASS_BH_FDR"
            (survivors_x if v["model"] == "gmm" else survivors_y).append(v["id"])
        elif v.get("verdict") == "PASS_pending_BH":
            v["verdict"] = "FAIL_BH_FDR"

    out = {
        "schema": "v33-IA2-atlas-v4",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v33_regime_prereg_ia2.json",
        "prereg_sha16": psha,
        "reference_frozen_sha16": STATES_SHA16,
        "f3_completeness": {"grid": 24, "verdicts": len(variant_verdicts),
                            "complete": len(variant_verdicts) == 24},
        "grid_note": "2 models x 2 cfgs x 3 states x 2 age-classes = N=24 (prereg)",
        "gates": "v383j ladder VERBATIM (asserts passed); pooled unit = variant",
        "dwell_transition_frozen_refresh": desc,
        "expectancy_all_families_descriptive": expectancy,
        "expectancy_rows_joined": total_rows,
        "variants": variant_verdicts,
        "survivors_track_x_gmm": survivors_x,
        "survivors_track_y_hmm": survivors_y,
        "honest_zero_atlas_v4": len(survivors_x) + len(survivors_y) == 0,
        "enqueue": "NONE inside script (prereg enqueue_rule: Track X/Y staging SEPARATE commits)",
        "honesty": {"counters_untouched": True, "no_orders": True,
                    "no_refit": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("F-3: %d/24 verdicts complete" % len(variant_verdicts))
    print("survivors Track X (gmm): %d %s" % (len(survivors_x), survivors_x))
    print("survivors Track Y (hmm): %d %s" % (len(survivors_y), survivors_y))
    stages = {}
    for v in variant_verdicts:
        stages[v.get("fail_stage", v["verdict"])] = stages.get(v.get("fail_stage", v["verdict"]), 0) + 1
    print("fail stages:", stages)
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
