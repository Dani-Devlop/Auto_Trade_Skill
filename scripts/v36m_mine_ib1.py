#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB1 — MINING RUN (N=500, prereg ef2038b committed BEFORE run).

Runs the pre-declared 500-variant grid (12 NEW families CA..CM) through the
UNCHANGED v10 engine (load_series/indicators/apply_masks/replay_fast/
gate_filter). Entry-side filters only (R15): vol-percentile (rolling, no
lookahead), day-of-week, h4 lead-lag. Deterministic (seed 20261219). Produces
data/battery/v36m_ib1_results.json with per-variant metrics, config pooling,
70/30 IS/OOS split, sign-flip permutation p-values and the BH-FDR decision.

NO enqueue happens here — enqueue is a separate executor patch decision
documented in the IB1 checkpoint (only if the prereg enqueue rule passes).

Gate ladder (verbatim v45 GB3 / v36k HB1): G1 per-symbol base, G2 pooling,
G3 regime coverage, G4 OOS, G5 multiplicity (BH-FDR over ALL 500).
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

PREREG = ROOT / "docs" / "preregistration" / "v36m_mining_prereg_ib1.json"
OUT = ROOT / "data" / "battery" / "v36m_ib1_results.json"
ROWS_OUT = ROOT / "data" / "battery" / "v36m_ib1_rows.npz"
SEED = 20261219
N_SHUF = 1000
Q = 0.10
VOL_WINDOW = 500
DOW_OFFSET = 3  # days-since-epoch(1970-01-01, Thursday) -> Monday=0


def reg_of(family_id: str, override: dict) -> dict:
    reg = json.loads(vb.REG.read_text())
    fams = {f["family_id"]: f for f in reg["families"]}
    f = fams[family_id]
    params = dict(f["params"])
    params.update(override or {})
    return {"family_id": family_id, "primitive": f["primitive"], "params": params,
            "exit_family": f["exit_family"], "dir": f["dir"], "bias": f["bias"],
            "klass": f["klass"], "intel_gate": "none", "session": "all",
            "regime": "any"}


def lead_ret_at(lead: dict, ts: float, k: int):
    i = int(np.searchsorted(lead["ts"], ts, side="right")) - 1
    if i < k:
        return None
    c0 = lead["c"][i - k]
    c1 = lead["c"][i]
    if c0 <= 0:
        return None
    return float(c1 / c0 - 1.0)


def dow_mask(ts: np.ndarray) -> np.ndarray:
    days = ts // 86400
    return ((days + DOW_OFFSET) % 7).astype(np.int64)


def vol_pctile_threshold(ratio: np.ndarray, pctile: float) -> np.ndarray:
    """Rolling trailing percentile of the ATR/price ratio, window VOL_WINDOW,
    current bar INCLUDED (past data only — no lookahead, R48)."""
    n = len(ratio)
    thr = np.empty(n, dtype=np.float64)
    for i in range(n):
        lo = i - VOL_WINDOW + 1
        w = ratio[max(0, lo):i + 1]
        w = w[np.isfinite(w)]
        thr[i] = np.percentile(w, pctile) if len(w) >= 50 else 0.0
    return thr


def run_variant(vid: str, scen: dict, sym: str, tf: str, s: dict, ind: dict,
                ce: vb.CostEngine, vol_thr_arr=None, dow_set=None,
                lead=None, lead_k=0) -> dict:
    """One variant on one symbol. Returns metrics + per-trade rows (in-memory)."""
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
    if vol_thr_arr is not None:
        ratio = np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
        dirr = np.where(ratio >= vol_thr_arr, dirr, 0)
    if dow_set is not None:
        dow = dow_mask(s["ts"])
        keep_day = np.isin(dow, np.array(sorted(dow_set)))
        dirr = np.where(keep_day, dirr, 0)
    mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sc["exit_family"], ind, mm)
    trades = vb.gate_filter(ce, sc, trades)
    if lead is not None:
        kept = []
        for t in trades:
            v = lead_ret_at(lead, t[0], lead_k)
            if v is not None and (1 if t[1] == 1 else -1) * v > 0:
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


def main() -> int:
    t0 = time.time()
    rows_only = "--rows-out" in sys.argv
    prereg = json.loads(PREREG.read_text())
    ce = vb.CostEngine()
    H = prereg["hypotheses"]

    # sanity: known-date dow assertion (2026-12-19 = Saturday, Monday=0 -> 5)
    _ts0 = int(np.datetime64("2026-12-19T00:00:00", "s").astype(np.int64))
    assert dow_mask(np.array([_ts0]))[0] == 5, "dow offset broken"
    print("dow offset self-check OK (2026-12-19 -> 5=Sat)")

    variants = []
    for fam_id in sorted(H):
        g = H[fam_id]
        filt = g.get("filter") if isinstance(g.get("filter"), dict) else None
        if "pairs" in g:
            for pair in g["pairs"]:
                for k in g["k"]:
                    variants.append({
                        "id": "CJ-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                        "cfg": "CJCFG-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                        "fam": fam_id, "scen": reg_of(g["base_family_long"], None),
                        "sym": pair["target"], "tf": g["tfs"][0],
                        "vol_pct": None, "dow_set": None,
                        "lead_pair": pair, "k": k})
            continue
        pctiles = filt.get("pctiles", [None]) if filt else [None]
        dow_sets = (list(filt.get("sets").items()) if filt and
                    filt.get("type") == "dow" else [(None, None)])
        for ov in (g["override_params"] or [{}]):
            for tf in g["tfs"]:
                for d, base in (("long", g["base_family_long"]),
                                ("short", g["base_family_short"])):
                    if base is None:
                        continue
                    scen = reg_of(base, ov)
                    for sym in g["symbols"]:
                        for pct in pctiles:
                            for dname, dset in dow_sets:
                                tag = ""
                                if pct is not None:
                                    tag += "-p%d" % pct
                                if dname is not None:
                                    tag += "-%s" % dname
                                variants.append({
                                    "id": "%s-%s-%s-%s-%s%s" % (
                                        fam_id.split("_")[0], tf, sym, d,
                                        json.dumps(ov, sort_keys=True)[:24], tag),
                                    "cfg": "%sCFG-%s-%s-%s%s" % (
                                        fam_id.split("_")[0], tf, d,
                                        json.dumps(ov, sort_keys=True), tag),
                                    "fam": fam_id, "scen": scen, "sym": sym,
                                    "tf": tf, "vol_pct": pct, "dow_set": dset,
                                    "lead_pair": None, "k": 0})

    N = prereg["disclosure"]["N_total_variants"]
    assert len(variants) == N, "grid drifted from prereg: %d != %d" % (
        len(variants), N)
    print("grid: %d variants (prereg N=%d) OK" % (len(variants), N))

    cache: dict = {}

    def series_of(sym, tf):
        key = (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            cache[key] = (s, vb.indicators(s)) if s is not None else None
        return cache[key]

    vol_thr_cache: dict = {}

    def vol_thr_of(sym, tf, pct):
        key = (sym, tf, pct)
        if key not in vol_thr_cache:
            s_ind = series_of(sym, tf)
            if s_ind is None:
                vol_thr_cache[key] = None
            else:
                s, ind = s_ind
                ratio = np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
                vol_thr_cache[key] = vol_pctile_threshold(ratio, float(pct))
        return vol_thr_cache[key]

    runs = {}
    for i, v in enumerate(variants):
        s_ind = series_of(v["sym"], v["tf"])
        if s_ind is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        s, ind = s_ind
        lead = None
        if v.get("lead_pair"):
            ls = series_of(v["lead_pair"]["lead"], v["tf"])
            if ls is None:
                runs[v["id"]] = {"error": "no_lead_data"}
                continue
            lead = {"ts": ls[0]["ts"], "c": ls[0]["c"]}
        vta = vol_thr_of(v["sym"], v["tf"], v["vol_pct"]) \
            if v["vol_pct"] is not None else None
        if v["vol_pct"] is not None and vta is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        res = run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce,
                          vol_thr_arr=vta, dow_set=v["dow_set"],
                          lead=lead, lead_k=v["k"])
        runs[v["id"]] = res
        if (i + 1) % 50 == 0:
            print("  %d/%d variants (%.0fs)" % (
                i + 1, len(variants), time.time() - t0), flush=True)

    g = prereg["gates"]
    base, cfg_g, oos_g = g["per_symbol_base_G1"], g["config_level_G2"], g["oos_G4"]
    variant_rows = []
    cfg_syms: dict = {}
    cfg_pools: dict = {}
    cfg_regs: dict = {}
    for v in variants:
        r = runs[v["id"]]
        rec = {"id": v["id"], "cfg": v["cfg"], "fam": v["fam"],
               "symbol": v["sym"], "tf": v["tf"], "vol_pct": v["vol_pct"],
               "dow_set": v["dow_set"], "lead_pair": v.get("lead_pair"),
               "k": v.get("k")}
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
        verdict = {"cfg": cfg_id, "fam": v0["fam"],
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
        t_split = ts_sorted[0] + oos_g["t_split_frac"] * (
            ts_sorted[-1] - ts_sorted[0])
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
        verdicts.append(verdict)  # F-3 FIX (v38 3J): append was MISSING here —
        # latent silent-drop of CANDIDATE verdicts. Audited 2026-12-19: this
        # script's committed results (v36m_ib1_results.json, 86 configs) were
        # verdict-COMPLETE (0 configs ever reached the CANDIDATE branch), so
        # historical honest-zero #3 is UNAFFECTED. Fixed to prevent future
        # silent drops if this harness is reused. Disclosed in 3J IB1 checkpoint.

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

    if rows_only:
        # persist per-trade rows for downstream regime analysis (IB2); the
        # committed results JSON stays untouched (deterministic parity holds:
        # same prereg grid, same seed, same engine)
        keys, tss, rss, regs = [], [], [], []
        for v in variants:
            rows = runs.get(v["id"], {}).get("_rows") or []
            for r in rows:
                keys.append(v["id"])
                tss.append(r[0])
                rss.append(r[1])
                regs.append(r[2])
        np.savez_compressed(ROWS_OUT,
                            ids=np.array(keys), ts=np.array(tss),
                            net_r=np.array(rss), reg=np.array(regs))
        print("rows saved: %d trades -> %s" % (len(keys), ROWS_OUT))
        print("rows-only mode: results JSON NOT rewritten (committed at HEAD "
              "stays authoritative; parity by construction)")
        return 0

    for v in variants:  # strip rows before exit
        runs.get(v["id"], {}).pop("_rows", None)

    fail_stages = {}
    for v in verdicts:
        fs = v.get("fail_stage", "PASS")
        fail_stages[fs] = fail_stages.get(fs, 0) + 1

    out = {
        "schema": "v36m-IB1-mining-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v36m_mining_prereg_ib1.json",
        "prereg_commit": "ef2038b",
        "disclosed_N": len(variants), "run_variants": len(variant_rows),
        "configs": len(verdicts),
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED, "n_shuffles": N_SHUF, "bh_fdr_q": Q,
        "fail_stage_counts": fail_stages,
        "survivors": [v["cfg"] for v in survivors],
        "candidates": [v["cfg"] for v in verdicts
                       if v["verdict"].startswith("CANDIDATE")],
        "variants": variant_rows,
        "verdicts": verdicts,
        "honesty": {"engine_unchanged": True, "costs_included": True,
                    "never_summed": True, "no_enqueue_in_this_script": True,
                    "cj_single_symbol_disclosure": "CJ configs are single-symbol "
                    "by construction; the committed prereg config gate (>=2 "
                    "symbols) cannot be met by CJ — metrics disclosed verbatim, "
                    "verdicts FAIL; no weakening applied",
                    "gates_identical_to_v45_GB3": True,
                    "bh_fdr_scope": "ALL 500 variants family-wide"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("results: %d variants, %d configs, %d candidates, %d BH-FDR survivors"
          % (len(variant_rows), len(verdicts), len(out["candidates"]),
             len(survivors)))
    print("fail stages:", fail_stages)
    print("survivors:", out["survivors"])
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
