#!/usr/bin/env python3
"""PHASE 3L (v31) IE1 — DEEP REGIME ATLAS v3 RUN (prereg 13f14a6 + amendment c21b26b, R13).

Market-wide reference-state POOLED variants (new hypothesis class, attacks the 3K
honest-zero failure mode "per-symbol state slices cannot sustain BOTH-symbols gates"):
  reference state = XAUUSD_d1 GMM/HMM sequences from the FROZEN 3K artifact
  (v313k_ia1_states.npz, sha16 2db0980e7130ae1f — asserted, NOT refit);
  pool = {XAUUSD, XAGUSD} (exactly the 2 G1 base-pass symbols);
  grid = 2 models x 2 CRCFG configs x 3 states = N=12 pooled variants;
  gates = v383j/3K ladder VERBATIM (R10): per-symbol slice G1 (n>=50 WR>=0.55
  PF>=1.5 DD<=15) BOTH symbols -> pooled n>=200 -> pooled WR/PF + ADX classes
  (trend>=25 AND range>=25) -> OOS (pooled-rows 0.7 split, n>=60 PF>=1.3
  WR>=0.52) -> sign-flip permutation (1000, seed 20261219) -> BH-FDR q=0.10
  over ALL 12. F-3: 12/12 verdicts COMPLETE.
Descriptive: metals rows joined vs reference states (both models) + reference
dwell/transition carried from the frozen 3K atlas.
NO enqueue inside this script (prereg enqueue_rule: Track Y/Z staging is a
SEPARATE decision/commit; zero survivors => honest zero regime-v3).
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
import zlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v383j_mine_ib1 as m1  # noqa: E402  (reg_of / permutation_p / bh_fdr / N_SHUF)
import v383j_regime_ic1 as ic1  # noqa: E402  (features VERBATIM)
import v313k_engine as en  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v313l_regime_prereg_ie1.json"
STATES_NPZ = ROOT / "data" / "battery" / "v313k_ia1_states.npz"
STATES_SHA16 = "2db0980e7130ae1f"
ATLAS_3K = ROOT / "data" / "battery" / "v313k_ia1_atlas.json"
REF_ATLAS_OUT = ROOT / "data" / "battery" / "v313l_ie1_reference_atlas.json"
OUT = ROOT / "data" / "battery" / "v313l_ie1_pooled_results.json"
SEED = 20261219
K = 3
SYMS = ("XAUUSD", "XAGUSD")
TF = "d1"


def sha16(p: pathlib.Path) -> str:
    import hashlib
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def ref_state_at(ref_ts: np.ndarray, st_ref: np.ndarray, bar_ts: np.ndarray) -> np.ndarray:
    j = np.searchsorted(ref_ts, bar_ts, side="right") - 1
    out = np.full(len(bar_ts), -1, dtype=np.int64)
    okm = j >= 0
    out[okm] = st_ref[j[okm]].astype(np.int64)
    return out


def run_ref_state_gated(scen: dict, sym: str, s: dict, ind: dict, ce_: "vb.CostEngine",
                        ref_ts: np.ndarray, st_ref: np.ndarray, stt: int):
    """IC1 run_state_gated pattern VERBATIM, with reference-state mask + sym tag."""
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
    st_bar = ref_state_at(ref_ts, st_ref, s["ts"])
    dirr = np.where(st_bar == stt, dirr, 0)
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
        rows.append((ts_in, net / risk_ret if risk_ret > 0 else 0.0, reg, 0 if sym == "XAUUSD" else 1))
    return {"rows": rows}


def slice_metrics(rows: list) -> dict:
    """G1-style metrics for a symbol slice (3K pattern verbatim)."""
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


def variant_task(args):
    """One (model, cfg_tag, scen, state): pooled rows across metals symbols."""
    model, cfg_tag, scen, stt = args
    ce = vb.CostEngine()
    ref_ts = REF["ts"]
    st_ref = REF[model]
    pooled, per_sym = [], {}
    for sym in SYMS:
        s = vb.load_series(sym, TF)
        if s is None:
            per_sym[sym] = {"error": "no_data"}
            continue
        ind = vb.indicators(s)
        r = run_ref_state_gated(scen, sym, s, ind, ce, ref_ts, st_ref, stt)
        if "error" in r:
            per_sym[sym] = r
            continue
        per_sym[sym] = slice_metrics(r["rows"])
        pooled.extend(r["rows"])
    return {"id": "RG3-%s-%s-POOLEDMETALS-long-s%d" % (model.upper(), cfg_tag, stt),
            "model": model, "cfg_tag": cfg_tag, "state": stt,
            "per_symbol": per_sym, "pooled_rows": pooled}


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    assert prereg["disclosure"]["N_total_pooled_variants"] == 12
    # frozen artifact integrity (prereg-pinned)
    assert sha16(STATES_NPZ) == STATES_SHA16, "frozen 3K states artifact drifted"
    # gates: threshold identity vs v383j prereg (R10)
    g383j = json.loads((ROOT / "docs" / "preregistration" /
                        "v383j_regime_prereg_ic1.json").read_text())["gates"]
    b, c2, o = g383j["per_symbol_base_G1"], g383j["config_level_G2"], g383j["oos_G4"]
    assert (b["win_rate_min"], b["profit_factor_min"], b["max_dd_pct_max"],
            b["min_n_per_symbol"]) == (0.55, 1.5, 15.0, 50)
    assert (c2["min_pooled_n"], c2["min_symbols"]) == (200, 2)
    assert (o["t_split_frac"], o["oos_min_n"], o["oos_pf_min"], o["oos_wr_min"]) == \
        (0.7, 60, 1.3, 0.52)
    assert g383j["multiplicity_G5"]["bh_fdr_q"] == 0.1

    # ---- 1. frozen reference states -----------------------------------------
    global REF
    z = np.load(STATES_NPZ, allow_pickle=True)
    REF = {"ts": z["XAUUSD_d1_ts"].astype(np.int64),
           "gmm": z["XAUUSD_d1_gmm"].astype(np.int64),
           "hmm": z["XAUUSD_d1_hmm"].astype(np.int64)}
    a3k = json.loads(ATLAS_3K.read_text())
    ref_atlas = {"reference": "XAUUSD_d1", "source": "v313k_ia1_atlas.json (frozen, carried verbatim)",
                 "dwell_gmm": a3k["series"]["XAUUSD_d1"]["gmm"]["dwell_stats"],
                 "dwell_hmm": a3k["series"]["XAUUSD_d1"]["hmm"]["dwell_stats"],
                 "trans_gmm": a3k["series"]["XAUUSD_d1"]["gmm"]["transition_probs_rownorm"],
                 "trans_hmm": a3k["series"]["XAUUSD_d1"]["hmm"]["transition_probs_rownorm"],
                 "state_shares_gmm": a3k["series"]["XAUUSD_d1"]["gmm"]["state_shares"],
                 "state_shares_hmm": a3k["series"]["XAUUSD_d1"]["hmm"]["state_shares"]}
    REF_ATLAS_OUT.write_text(json.dumps(ref_atlas, indent=1) + "\n")

    # ---- 2. descriptive expectancy: metals rows vs reference states ----------
    tbl = {}
    total_metals = 0
    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        zz = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = zz["ids"], zz["ts"], zz["net_r"]
        for i in range(len(ids)):
            fam, _tf, sym = m1_aware_parse(str(ids[i]))
            if sym not in SYMS:
                continue
            total_metals += 1
            j = int(np.searchsorted(REF["ts"], ts_[i], side="right")) - 1
            g = int(REF["gmm"][j]) if j >= 0 else -1
            h = int(REF["hmm"][j]) if j >= 0 else -1
            d = tbl.setdefault(fam, {})
            for tag, stv in (("gmm", g), ("hmm", h)):
                d2 = d.setdefault("%s_s%d" % (tag, stv), [0, 0.0])
                d2[0] += 1
                d2[1] += float(rs_[i])
    expectancy = {fam: {st: {"n": n, "expectancy_R": round(e / n, 6) if n else None}
                        for st, (n, e) in sorted(d.items())}
                  for fam, d in sorted(tbl.items())}

    # ---- 3. pooled variant grid N=12 -----------------------------------------
    cfgs = [("base", m1.reg_of("tsmom_daily__p0__R4__long", {})),
            ("hc126", m1.reg_of("tsmom_daily__p0__R4__long", {"horizon_cap": 126}))]
    tasks = [(model, tag, scen, stt)
             for model in ("hmm", "gmm") for tag, scen in cfgs for stt in (0, 1, 2)]
    assert len(tasks) == 12
    results = en.parallel_map(variant_task, tasks, workers=2)
    assert len(results) == 12, "F-3 grid incomplete"

    # ---- 4. gate ladder (v383j VERBATIM, pooled unit = variant) --------------
    variant_verdicts = []
    pvals = []
    for r in sorted(results, key=lambda x: x["id"]):
        per = r["per_symbol"]
        v = {"id": r["id"], "model": r["model"], "cfg_tag": r["cfg_tag"],
             "state": r["state"], "per_symbol": {k: {kk: vv.get(kk) for kk in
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
    assert len(pvals) == 12 and len(variant_verdicts) == 12, "F-3 completeness fail"
    reject = m1.bh_fdr(pvals, g383j["multiplicity_G5"]["bh_fdr_q"])
    survivors = []
    for v, rej in zip(variant_verdicts, reject):
        v["bh_reject_q010"] = bool(rej)
        if rej and v.get("verdict") == "PASS_pending_BH":
            v["verdict"] = "PASS_BH_FDR"
            survivors.append(v["id"])
        elif v.get("verdict") == "PASS_pending_BH":
            v["verdict"] = "FAIL_BH_FDR"

    out = {
        "schema": "v313l-IE1-regime-v3",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v313l_regime_prereg_ie1.json",
        "prereg_commits": ["13f14a6", "c21b26b (amendment 1, pre-run)"],
        "reference_frozen_sha16": STATES_SHA16,
        "f3_completeness": {"grid": 12, "verdicts": len(variant_verdicts),
                            "complete": len(variant_verdicts) == 12},
        "grid_note": "2 models x 2 CRCFG configs x 3 states x POOLEDMETALS = N=12 (prereg)",
        "gates": "v383j ladder VERBATIM (asserts passed); pooled unit = variant",
        "expectancy_marketwide_descriptive": expectancy,
        "metals_rows_joined": total_metals,
        "reference_atlas_carried": REF_ATLAS_OUT.name,
        "variants": variant_verdicts,
        "survivors": survivors,
        "honest_zero_regime_v3": len(survivors) == 0,
        "enqueue": "NONE inside script (prereg enqueue_rule: Track Y/Z staging SEPARATE commit; zero survivors => honest zero documented, no tracks consumed)",
        "honesty": {"counters_untouched": True, "no_orders": True,
                    "bars_lowering": "none (threshold asserts passed)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("F-3: %d/12 verdicts complete" % len(variant_verdicts))
    print("survivors (G2+G3+G4+G5-BH): %d %s" % (len(survivors), survivors))
    stages = {}
    for v in variant_verdicts:
        stages[v.get("fail_stage", v["verdict"])] = stages.get(v.get("fail_stage", v["verdict"]), 0) + 1
    print("fail stages:", stages)
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


def m1_aware_parse(vid: str):
    """3K parse_meta verbatim (DC/CJ '<' scheme handled)."""
    parts = vid.split("-")
    fam = parts[0]
    if fam in ("DC", "CJ"):
        tgt = parts[1].split("<-")[0]
        tgt = tgt[:-1] if tgt.endswith("<") else tgt
        return fam, "h1", tgt
    tf = parts[1][:-1] if parts[1].endswith("<") else parts[1]
    sym = parts[2][:-1] if parts[2].endswith("<") else parts[2]
    return fam, tf, sym


if __name__ == "__main__":
    raise SystemExit(main())
