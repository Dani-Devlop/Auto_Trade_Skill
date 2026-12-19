#!/usr/bin/env python3
"""PHASE 3K (v36) HB1 LARGE-SCALE MINING + VALIDATION — Tracks V2/W2/X2/Y/Z.

Prereg (committed BEFORE this run): docs/preregistration/v36k_mining_prereg_hb1.json
Runs the pre-declared 150-variant grid through the UNCHANGED v10 engine
(load_series / indicators / apply_masks / replay_fast / gate_filter). Entry-side
filters only (R15). Deterministic (seed 20261219). Produces
data/battery/v36k_hb1_results.json with per-variant metrics, config pooling,
70/30 IS/OOS split, sign-flip permutation p-values and the BH-FDR decision.

NO enqueue happens here — enqueue is a separate executor patch decision
documented in the HB1 checkpoint (and only if the prereg enqueue rule passes).

Gate ladder mapping (disclosed in prereg): G1 per-symbol base, G2 pooling,
G3 regime coverage, G4 OOS, G5 multiplicity (BH-FDR). Forward promotion gates
P1 SPRT / P5 FULL-B6 are untouched (R10).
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

PREREG = ROOT / "docs" / "preregistration" / "v36k_mining_prereg_hb1.json"
OUT = ROOT / "data" / "battery" / "v36k_hb1_results.json"
SEED = 20261219
N_SHUF = 1000
Q = 0.10


def reg_of(rid: str) -> dict:
    reg = json.loads(vb.REG.read_text())
    fams = {f["family_id"]: f for f in reg["families"]}
    f = fams[rid]
    return {"family_id": rid, "primitive": f["primitive"], "params": f["params"],
            "exit_family": f["exit_family"], "dir": f["dir"], "bias": f["bias"],
            "klass": f["klass"], "intel_gate": "none", "session": "all",
            "regime": "any"}


def lead_ret_at(lead: dict, ts: float):
    i = int(np.searchsorted(lead["ts"], ts, side="right")) - 1
    if i < lead["k"]:
        return None
    c0 = lead["c"][i - lead["k"]]
    c1 = lead["c"][i]
    if c0 <= 0:
        return None
    return float(c1 / c0 - 1.0)


def h1_trend_at(h1: dict, ema: np.ndarray, ts: float, warmup: int):
    """Direction of last CLOSED h1 bar vs its EMA. Usable iff the bar CLOSED
    at/before ts_in: bar i spans [h1_ts[i], h1_ts[i]+3600) so its close info
    exists at h1_ts[i]+3600 <= ts_in. No lookahead (R48)."""
    i = int(np.searchsorted(h1["ts"], ts - 3600.0, side="right")) - 1
    if i < warmup:
        return None
    d = float(h1["c"][i] - ema[i])
    if d > 0:
        return 1
    if d < 0:
        return -1
    return 0


def run_variant(vid: str, scen: dict, sym: str, tf: str, s: dict, ind: dict,
                ce: vb.CostEngine, vol_thr=None, session=None, lead=None,
                h1g=None) -> dict:
    """One variant on one symbol. Returns metrics + per-trade (ts_in, net_r, reg).

    h1g: {"h1": series, "ema": np.ndarray, "len": int} — MTF trend gate (Track Z).
    """
    sc = dict(scen)
    sc["symbol"] = sym
    if session:
        sc["session"] = session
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
    mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sc["exit_family"], ind, mm)
    trades = vb.gate_filter(ce, sc, trades)
    if lead is not None:
        kept = []
        for t in trades:
            v = lead_ret_at(lead, t[0])
            if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                kept.append(t)
        trades = kept
    if h1g is not None:
        kept = []
        for t in trades:
            td = h1_trend_at(h1g["h1"], h1g["ema"], t[0], h1g["len"])
            if td is not None and td == t[1]:
                kept.append(t)
        trades = kept
    rows = []
    adx = ind["adx14"]
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, \
            skipped, _ = t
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
        rs = np.array([(r[1]) for r in rows], dtype=np.float64)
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
        out["_rows"] = rows  # kept in memory only; not serialized
    return out


def permutation_p(rs: np.ndarray, rng: np.random.RandomState) -> float:
    if len(rs) < 5:
        return 1.0
    obs = float(rs.mean())
    signs = rng.choice(np.array([-1.0, 1.0]), size=(N_SHUF, len(rs)))
    null = (signs * rs).mean(axis=1)
    return float((1.0 + float((null >= obs).sum())) / (1.0 + N_SHUF))


def bh_fdr(pvals: list, q: float) -> list:
    """BH step-up. Returns boolean reject list."""
    n = len(pvals)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / n) * q:
            kmax = rank
    reject = [False] * n
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    return reject


def ema(x: np.ndarray, n: int) -> np.ndarray:
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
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

    # ---- Track V2: vol-regime pullback, extended (36) ----------------------
    v2 = H["V2_vol_regime_pullback_ext"]
    for tf, thrs in v2["tfs_thresholds"].items():
        for thr in thrs:
            for d in v2["dirs"]:
                scen = pb_l if d == "long" else pb_s
                for sym in v2["symbols"]:
                    variants.append({
                        "id": "V2-%s-%s-%s-%.4f" % (tf, sym, d, thr),
                        "cfg": "V2CFG-%s-%s-%.4f" % (tf, d, thr),
                        "track": "track_v2", "scen": scen, "sym": sym, "tf": tf,
                        "vol_thr": thr, "session": None, "lead": None,
                        "h1g": None})

    # ---- Track W2: lead-lag comovement extended (12) -----------------------
    w2 = H["W2_leadlag_comovement_ext"]
    for pair in w2["pairs"]:
        for k in w2["k"]:
            variants.append({
                "id": "W2-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                "cfg": "W2CFG-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                "track": "track_w2", "scen": pb_l, "sym": pair["target"],
                "tf": "h1", "vol_thr": None, "session": None,
                "lead_pair": pair, "k": k, "h1g": None})

    # ---- Track X2: session squeeze extended (48) ---------------------------
    x2 = H["X2_session_squeeze_ext"]
    for sess in x2["sessions"]:
        for tf in x2["tfs"]:
            for d in x2["dirs"]:
                scen = sq_l if d == "long" else sq_s
                for sym in x2["symbols"]:
                    variants.append({
                        "id": "X2-%s-%s-%s-%s" % (sess, tf, sym, d),
                        "cfg": "X2CFG-%s-%s-%s" % (sess, tf, d),
                        "track": "track_x2", "scen": scen, "sym": sym, "tf": tf,
                        "vol_thr": None, "session": sess, "lead": None,
                        "h1g": None})

    # ---- Track Y: hour-bucket meta-label pullback (24) ---------------------
    y = H["Y_hourbucket_metalabel_pullback"]
    for bucket in y["session_buckets"]:
        for d in y["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in y["symbols"]:
                variants.append({
                    "id": "Y-%s-%s-%s" % (bucket, sym, d),
                    "cfg": "YCFG-%s-%s" % (bucket, d),
                    "track": "track_y", "scen": scen, "sym": sym, "tf": y["tf"],
                    "vol_thr": None, "session": bucket, "lead": None,
                    "h1g": None})

    # ---- Track Z: MTF h1-trend-confirmed pullback (30) ---------------------
    z = H["Z_mtf_h1_trend_confirmed_pullback"]
    for tl in z["h1_trend_lens"]:
        for d in z["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in z["symbols"]:
                variants.append({
                    "id": "Z-%d-%s-%s" % (tl, sym, d),
                    "cfg": "ZCFG-%d-%s" % (tl, d),
                    "track": "track_z", "scen": scen, "sym": sym, "tf": z["tf"],
                    "vol_thr": None, "session": None, "lead": None,
                    "h1g_len": tl})

    assert len(variants) == prereg["disclosure"]["N_total_variants"], \
        "grid drifted from prereg: %d != %d" % (
            len(variants), prereg["disclosure"]["N_total_variants"])
    print("grid: %d variants (prereg N=%d) OK" % (
        len(variants), prereg["disclosure"]["N_total_variants"]))

    # resolve Z trend gates (h1 series + EMA per len, shared)
    z_syms = sorted({v["sym"] for v in variants if v.get("h1g_len")})
    z_trend = {}
    for sym in z_syms:
        s = series_of(sym, "h1")
        if s is None:
            continue
        h1s, _ = s
        for tl in z["h1_trend_lens"]:
            z_trend[(sym, tl)] = {"h1": h1s, "ema": ema(h1s["c"], tl), "len": tl}

    # lead series (h1) for W2
    need_lead = sorted({(v["lead_pair"]["lead"], "h1")
                        for v in variants if v.get("lead_pair")})

    # run all variants
    runs = {}
    for i, v in enumerate(variants):
        s_ind = series_of(v["sym"], v["tf"])
        if s_ind is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        s, ind = s_ind
        lead = None
        if v.get("lead_pair"):
            ls = series_of(v["lead_pair"]["lead"], "h1")
            if ls is None:
                runs[v["id"]] = {"error": "no_lead_data"}
                continue
            lead = {"ts": ls[0]["ts"], "c": ls[0]["c"], "k": v["k"]}
        h1g = None
        if v.get("h1g_len"):
            h1g = z_trend.get((v["sym"], v["h1g_len"]))
            if h1g is None:
                runs[v["id"]] = {"error": "no_h1_data"}
                continue
        res = run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce,
                          vol_thr=v["vol_thr"], session=v["session"],
                          lead=lead, h1g=h1g)
        runs[v["id"]] = res
        if (i + 1) % 25 == 0:
            print("  %d/%d variants (%.0fs)" % (
                i + 1, len(variants), time.time() - t0), flush=True)

    # serialize variants (rows stripped) + config pooling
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
               "vol_thr": v["vol_thr"], "session": v["session"],
               "lead_pair": v.get("lead_pair"), "k": v.get("k"),
               "h1_trend_len": v.get("h1g_len")}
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
                   "kind": cfg_id.split("CFG")[0],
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

    for v in variants:  # strip rows before exit (memory only anyway)
        runs.get(v["id"], {}).pop("_rows", None)

    out = {
        "schema": "v36k-HB1-mining-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v36k_mining_prereg_hb1.json",
        "disclosed_N": len(variants), "run_variants": len(variant_rows),
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED, "n_shuffles": N_SHUF, "bh_fdr_q": Q,
        "survivors": [v["cfg"] for v in survivors],
        "candidates": [v["cfg"] for v in verdicts if v["verdict"].startswith("CANDIDATE")],
        "variants": variant_rows,
        "verdicts": verdicts,
        "honesty": {"engine_unchanged": True, "costs_included": True,
                    "never_summed": True, "no_enqueue_in_this_script": True,
                    "w2_single_symbol_disclosure": "W2 configs are single-symbol "
                    "by construction; the committed prereg config gate (>=2 "
                    "symbols) cannot be met by W2 — metrics disclosed verbatim, "
                    "verdicts FAIL; no weakening applied",
                    "gates_identical_to_v45_GB3": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("results: %d variants, %d candidates, %d BH-FDR survivors"
          % (len(variant_rows), len(out["candidates"]), len(survivors)))
    print("survivors:", out["survivors"])
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
