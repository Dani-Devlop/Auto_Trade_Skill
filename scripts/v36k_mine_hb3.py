#!/usr/bin/env python3
"""PHASE 3K (v36) HB3 CANDIDATE EXPANSION — second mining batch (AA/AB/AC/AD).

Prereg (committed BEFORE this run): docs/preregistration/v36k_mining_prereg_hb3.json
Runs the pre-declared 120-variant grid through the UNCHANGED v10 engine.
New conditioning dimensions vs the same-cycle HB1 batch (V2/W2/X2/Y/Z):
  AA d1-trend-confirmed pullback (closed-bar d1 EMA gate, lookahead-controlled)
  AB quiet-regime squeeze (ADX14 < thr, entry-side)
  AC momentum-k-confirmed pullback (signal-bar close vs close[k] sign)
  AD vol-spike squeeze (ATR14/price floor via the existing vol_thr path)
Deterministic (seed 20261219). Gates VERBATIM v45 GB3 ladder G1-G5 + BH-FDR
q=0.10 family-wide over ALL 120 variants. NO enqueue happens here (R45) — the
enqueue decision is documented in the HB3 checkpoint.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
from v36k_mine_hb1 import bh_fdr, ema, permutation_p, reg_of  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v36k_mining_prereg_hb3.json"
OUT = ROOT / "data" / "battery" / "v36k_hb3_results.json"
SEED = 20261219
N_SHUF = 1000
Q = 0.10
D1_S = 86400.0


def d1_trend_at(d1: dict, ema_d: np.ndarray, ts: float, warmup: int):
    """Direction of last CLOSED d1 bar vs its EMA. Bar i is usable iff it
    CLOSED at/before ts_in: close time = d1_ts[i] + 86400 <= ts_in. Same
    closed-bar semantics as the HB1 h1 gate (no lookahead, R48)."""
    i = int(np.searchsorted(d1["ts"], ts - D1_S, side="right")) - 1
    if i < warmup:
        return None
    d = float(d1["c"][i] - ema_d[i])
    if d > 0:
        return 1
    if d < 0:
        return -1
    return 0


def run_variant_hb3(vid, scen, sym, tf, s, ind, ce, vol_thr=None, adx_max=None,
                    mom_k=None, d1g=None):
    """One variant on one symbol. Same body as v36k_mine_hb1.run_variant with
    three additional ENTRY-SIDE filters (adx_max, mom_k applied on the signal
    grid BEFORE replay; d1g applied per-trade AFTER replay, closed-bar)."""
    sc = dict(scen)
    sc["symbol"] = sym
    P = dict(scen["params"])
    P["_tf"] = tf
    fn = vb.prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        return {"error": "unknown_primitive"}
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"error": "%s: %s" % (type(exc).__name__, exc)}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, sc, sig, ind, ce, None)
    if vol_thr is not None:
        ratio = np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
        dirr = np.where(ratio >= vol_thr, dirr, 0)
    if adx_max is not None:
        adx = ind["adx14"]
        quiet = np.nan_to_num(adx, nan=np.inf) < adx_max
        dirr = np.where(quiet, dirr, 0)
    if mom_k is not None:
        idx = np.where(dirr != 0)[0]
        idx = idx[idx >= mom_k]
        if len(idx):
            ratio = s["c"][idx] / s["c"][idx - mom_k]
            keep = ((dirr[idx] == 1) & (ratio > 1.0)) | \
                   ((dirr[idx] == -1) & (ratio < 1.0))
            drop = idx[~keep]
            dirr[drop] = 0
        else:
            dirr[:] = 0
    mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sc["exit_family"], ind, mm)
    trades = vb.gate_filter(ce, sc, trades)
    if d1g is not None:
        kept = []
        for t in trades:
            td = d1_trend_at(d1g["d1"], d1g["ema"], t[0], d1g["len"])
            if td is not None and td == t[1]:
                kept.append(t)
        trades = kept
    rows = []
    adx = ind["adx14"]
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, \
            ts_out, skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out)
        net = gross - c
        i_at = min(int(np.searchsorted(s["ts"], ts_in, side="left")), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else \
            (2 if (np.isfinite(a) and a < 20) else 0)
        rows.append((ts_in, net / risk_ret if risk_ret > 0 else 0.0, reg))
    n = len(rows)
    out = {"n": n}
    if n:
        rs = np.array([r[1] for r in rows], dtype=np.float64)
        gw = rs[rs > 0].sum()
        gl = abs(rs[rs <= 0].sum())
        eq = np.empty(n + 1)
        eq[0] = 10000.0
        for i in range(n):
            eq[i + 1] = eq[i] * (1 + vb.RISK * rs[i])
        peak = np.maximum.accumulate(eq)
        dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
        out.update({
            "win_rate": round(float((rs > 0).mean()), 6),
            "profit_factor": round(float(gw / gl), 6) if gl > 0 else
                             (999.0 if gw > 0 else 0.0),
            "expectancy_R": round(float(rs.mean()), 6),
            "max_dd_pct": round(dd, 4),
            "reg_counts": {0: sum(1 for r in rows if r[2] == 0),
                           1: sum(1 for r in rows if r[2] == 1),
                           2: sum(1 for r in rows if r[2] == 2)},
        })
        out["_rows"] = rows  # memory only; stripped before serialization
    return out


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    ce = vb.CostEngine()
    variants = []
    cache: dict = {}

    def series_of(sym, tf):
        key = (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            cache[key] = (s, vb.indicators(s)) if s is not None else None
        return cache[key]

    pb_l = reg_of("pullback_ma__p1__be1r_t__long")
    pb_s = reg_of("pullback_ma__p1__be1r_t__short")
    sq_l = reg_of("squeeze_break__p1__mm__long")
    sq_s = reg_of("squeeze_break__p1__mm__short")

    H = prereg["hypotheses"]
    SYMS = prereg["disclosure"]["universe_symbols"]

    # ---- Track AA: d1-trend-confirmed pullback (24) ------------------------
    aa = H["AA_d1_trend_confirmed_pullback"]
    for ln in aa["d1_ema_lens"]:
        for d in aa["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in SYMS:
                variants.append({
                    "id": "AA-%d-%s-%s" % (ln, sym, d),
                    "cfg": "AACFG-%d-%s" % (ln, d),
                    "track": "track_aa", "scen": scen, "sym": sym, "tf": "h1",
                    "vol_thr": None, "adx_max": None, "mom_k": None,
                    "d1g_len": ln})

    # ---- Track AB: quiet-regime squeeze (48) -------------------------------
    ab = H["AB_quiet_regime_squeeze"]
    for thr in ab["adx_max_thresholds"]:
        for tf in ab["tfs"]:
            for d in ab["dirs"]:
                scen = sq_l if d == "long" else sq_s
                for sym in SYMS:
                    variants.append({
                        "id": "AB-%d-%s-%s-%s" % (thr, tf, sym, d),
                        "cfg": "ABCFG-%d-%s-%s" % (thr, tf, d),
                        "track": "track_ab", "scen": scen, "sym": sym,
                        "tf": tf, "vol_thr": None, "adx_max": thr,
                        "mom_k": None, "d1g_len": None})

    # ---- Track AC: momentum-k-confirmed pullback (24) ----------------------
    ac = H["AC_momentum_k_confirmed_pullback"]
    for tf in ac["tfs"]:
        for d in ac["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in SYMS:
                variants.append({
                    "id": "AC-%s-%s-%s" % (tf, sym, d),
                    "cfg": "ACCFG-%s-%s" % (tf, d),
                    "track": "track_ac", "scen": scen, "sym": sym, "tf": tf,
                    "vol_thr": None, "adx_max": None, "mom_k": ac["k"][0],
                    "d1g_len": None})

    # ---- Track AD: vol-spike squeeze (24) ----------------------------------
    ad = H["AD_vol_spike_squeeze"]
    for tf, thrs in ad["tfs_thresholds"].items():
        for thr in thrs:
            for d in ad["dirs"]:
                scen = sq_l if d == "long" else sq_s
                for sym in SYMS:
                    variants.append({
                        "id": "AD-%s-%s-%.4f-%s" % (tf, sym, thr, d),
                        "cfg": "ADCFG-%s-%.4f-%s" % (tf, thr, d),
                        "track": "track_ad", "scen": scen, "sym": sym,
                        "tf": tf, "vol_thr": thr, "adx_max": None,
                        "mom_k": None, "d1g_len": None})

    assert len(variants) == prereg["disclosure"]["N_total_variants"], \
        "grid drifted from prereg: %d != %d" % (
            len(variants), prereg["disclosure"]["N_total_variants"])
    print("grid: %d variants (prereg N=%d) OK" % (
        len(variants), prereg["disclosure"]["N_total_variants"]))

    # resolve AA d1 trend gates (d1 series + EMA per len, shared per symbol)
    aa_trend = {}
    for sym in SYMS:
        s = series_of(sym, "d1")
        if s is None:
            continue
        d1s, _ = s
        for ln in aa["d1_ema_lens"]:
            aa_trend[(sym, ln)] = {"d1": d1s, "ema": ema(d1s["c"], ln),
                                   "len": ln}

    runs = {}
    for i, v in enumerate(variants):
        s_ind = series_of(v["sym"], v["tf"])
        if s_ind is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        s, ind = s_ind
        d1g = None
        if v.get("d1g_len"):
            d1g = aa_trend.get((v["sym"], v["d1g_len"]))
            if d1g is None:
                runs[v["id"]] = {"error": "no_d1_data"}
                continue
        res = run_variant_hb3(v["id"], v["scen"], v["sym"], v["tf"], s, ind,
                              ce, vol_thr=v["vol_thr"], adx_max=v["adx_max"],
                              mom_k=v["mom_k"], d1g=d1g)
        runs[v["id"]] = res
        if (i + 1) % 30 == 0:
            print("  %d/%d variants (%.0fs)" % (
                i + 1, len(variants), time.time() - t0), flush=True)

    # serialize variants (rows stripped) + config pooling (HB1 tail verbatim)
    g = prereg["gates"]
    base, cfg_g, oos_g = g["per_symbol_base_G1"], g["config_level_G2"], g["oos_G4"]
    variant_rows = []
    cfg_syms: dict = {}
    cfg_pools: dict = {}
    cfg_regs: dict = {}
    for v in variants:
        r = runs[v["id"]]
        rec = {"id": v["id"], "cfg": v["cfg"], "track": v["track"],
               "symbol": v["sym"], "tf": v["tf"],
               "vol_thr": v["vol_thr"], "adx_max": v["adx_max"],
               "mom_k": v["mom_k"], "d1_ema_len": v.get("d1g_len")}
        if "error" in r:
            rec["error"] = r["error"]
        else:
            rec.update({k: r.get(k) for k in ("n", "win_rate", "profit_factor",
                                              "expectancy_R", "max_dd_pct",
                                              "reg_counts")})
            cfg_syms.setdefault(v["cfg"], {})[v["sym"]] = rec
            rows = r.get("_rows") or []
            if rows:
                arr = np.array(rows, dtype=np.float64)
                cfg_pools.setdefault(v["cfg"], []).append(arr)
                rc_ = r.get("reg_counts", {})
                cfg_regs.setdefault(v["cfg"], [0, 0, 0])
                for j in range(3):
                    cfg_regs[v["cfg"]][j] += rc_.get(j, 0)
        variant_rows.append(rec)

    rng = np.random.RandomState(SEED)
    verdicts = []
    for cfg_id, syms in sorted(cfg_syms.items()):
        v0 = next(v for v in variants if v["cfg"] == cfg_id)
        verdict = {"cfg": cfg_id, "track": v0["track"],
                   "symbols": {s: {k: d.get(k) for k in ("n", "win_rate",
                                                         "profit_factor",
                                                         "max_dd_pct")}
                               for s, d in syms.items()},
                   "verdict": "FAIL"}
        base_pass = [s for s, d in syms.items()
                     if d.get("n", 0) >= base["min_n_per_symbol"]
                     and d.get("win_rate") is not None
                     and d["win_rate"] >= base["win_rate_min"]
                     and d.get("profit_factor") is not None
                     and d["profit_factor"] >= base["profit_factor_min"]
                     and d.get("max_dd_pct") is not None
                     and d["max_dd_pct"] <= base["max_dd_pct_max"]]
        verdict["base_pass_symbols"] = base_pass
        regs = cfg_regs.get(cfg_id, [0, 0, 0])
        verdict["reg_counts_pooled"] = regs
        if len(base_pass) < cfg_g["min_symbols"]:
            verdict["fail_stage"] = "per_symbol_base_or_min_symbols"
            verdicts.append(verdict)
            continue
        pool = np.vstack(cfg_pools.get(cfg_id, [np.zeros((0, 3))]))
        rs = pool[:, 1]
        pn = len(rs)
        verdict["pooled_n"] = pn
        if pn < cfg_g["min_pooled_n"]:
            verdict["fail_stage"] = "pooled_n"
            verdicts.append(verdict)
            continue
        wr = float((rs > 0).mean())
        gw = rs[rs > 0].sum()
        gl = abs(rs[rs <= 0].sum())
        pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
        verdict["pooled_wr"] = round(wr, 6)
        verdict["pooled_pf"] = round(pf, 6)
        regimes_ok = regs[1] >= 25 and regs[2] >= 25
        verdict["regimes_ok"] = regimes_ok
        if not (wr >= base["win_rate_min"] and pf >= base["profit_factor_min"]
                and regimes_ok):
            verdict["fail_stage"] = "pooled_gates"
            verdicts.append(verdict)
            continue
        ts_sorted = np.sort(pool[:, 0])
        t_split = ts_sorted[0] + oos_g["t_split_frac"] * (ts_sorted[-1] - ts_sorted[0])
        oos = rs[pool[:, 0] >= t_split]
        ins = rs[pool[:, 0] < t_split]
        verdict["oos_n"] = int(len(oos))
        if len(oos) < oos_g["oos_min_n"] or len(ins) < 5:
            verdict["fail_stage"] = "oos_min_n"
            verdicts.append(verdict)
            continue
        ogw = oos[oos > 0].sum()
        ogl = abs(oos[oos <= 0].sum())
        opf = float(ogw / ogl) if ogl > 0 else (999.0 if ogw > 0 else 0.0)
        owr = float((oos > 0).mean())
        verdict["oos_pf"] = round(opf, 6)
        verdict["oos_wr"] = round(owr, 6)
        if not (opf >= oos_g["oos_pf_min"] and owr >= oos_g["oos_wr_min"]):
            verdict["fail_stage"] = "oos_gates"
            verdicts.append(verdict)
            continue
        p = permutation_p(rs, rng)
        verdict["p_value"] = round(p, 6)
        verdict["verdict"] = "CANDIDATE"
        verdicts.append(verdict)

    all_p = [v.get("p_value", 1.0) for v in verdicts]
    reject = bh_fdr(all_p, Q)
    survivors = []
    for v, rej in zip(verdicts, reject):
        v["bh_fdr_reject"] = bool(rej)
        if v["verdict"] == "CANDIDATE" and rej:
            v["verdict"] = "ENQUEUE"
            survivors.append(v)
        elif v["verdict"] == "CANDIDATE":
            v["verdict"] = "CANDIDATE_FDR_FAIL"

    for v in variants:
        runs.get(v["id"], {}).pop("_rows", None)

    out = {
        "schema": "v36k-HB3-mining-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v36k_mining_prereg_hb3.json",
        "disclosed_N": len(variants), "run_variants": len(variant_rows),
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED, "n_shuffles": N_SHUF, "bh_fdr_q": Q,
        "survivors": [v["cfg"] for v in survivors],
        "candidates": [v["cfg"] for v in verdicts
                       if v["verdict"].startswith("CANDIDATE")],
        "variants": variant_rows,
        "verdicts": verdicts,
        "honesty": {"engine_unchanged": True, "costs_included": True,
                    "never_summed": True, "no_enqueue_in_this_script": True,
                    "device_full_data_unavailable": "device down 23h+ (HB0); "
                    "batch runs on the committed histdata universe, disclosed "
                    "in prereg", "gates_identical_to_v45_GB3": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("results: %d variants, %d candidates, %d BH-FDR survivors"
          % (len(variant_rows), len(out["candidates"]), len(survivors)))
    print("survivors:", out["survivors"])
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
