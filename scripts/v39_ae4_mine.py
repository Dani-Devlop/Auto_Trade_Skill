#!/usr/bin/env python3
"""v39.1 AE4 NEW-FEATURE MINER — executes the FROZEN pre-registration verbatim.

Reads data/preregistration/v39_mining_prereg.json (committed BEFORE this run,
sha16 ab0661bac577e3e2). Deterministic rules only; gate verbatim from v36;
shuffle seed 1234; BH-FDR within the 48 declared tests. Output:
data/battery/v39_ae4_mine.json. No executor changes, no orders (research only).
"""
import bisect
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402 (pool_metrics, rerow_cost, pvalue_t)
import v32_ghij_gates as vg         # noqa: E402 (base_scen_for, run_rows)
import v34_z2_mine as mz            # noqa: E402 (load_crypto, load_taker_ratio)
import v35_ab1_walkforward as ab1   # noqa: E402 (registry_rows)
import p2b_primitives as prim       # noqa: E402 (atr, ema)

PREREG = ROOT / "data" / "preregistration" / "v39_mining_prereg.json"
OUT = ROOT / "data" / "battery" / "v39_ae4_mine.json"
IS_FRAC = 0.75
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def ret_over(series_ts, series_c, ts, k):
    """Return c[t]/c[t-k]-1 with the h1 bar at/before ts."""
    j = bisect.bisect_right(series_ts, ts) - 1
    i = j - k
    if j < 0 or i < 0:
        return None
    c0, c1 = series_c[i], series_c[j]
    if c0 == 0:
        return None
    return float(c1 / c0 - 1.0)


def build_upx(cache):
    """UPX h1 from 5 local majors (prereg formula). Returns dict or None + missing list."""
    legs = {"EURUSD": ("EURUSD", -0.6089), "USDJPY": ("USDJPY", 0.1438),
            "GBPUSD": ("GBPUSD", -0.1258), "USDCAD": ("USDCAD", 0.0391),
            "USDCHF": ("USDCHF", 0.0380)}
    series = {}
    missing = []
    for sym in legs:
        s = vb.load_series(sym, "h1")
        if s is None or s["n"] < 1000:
            missing.append(sym)
        else:
            series[sym] = s
    if missing:
        return None, missing
    ref = series["EURUSD"]["ts"]
    cols = {}
    for sym, s in series.items():
        pos = np.searchsorted(s["ts"], ref)
        pos = np.clip(pos, 0, s["n"] - 1)
        ok = s["ts"][pos] == ref
        cols[sym] = (s["c"][pos], ok)
    upx = np.ones(len(ref))
    for sym, (_, expo) in legs.items():
        c, ok = cols[sym]
        upx = upx * np.where(ok, c, np.nan) ** expo
    valid = np.isfinite(upx) & cols["EURUSD"][1]
    ts = ref[valid]
    upx = upx[valid]
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    return {"ts": ts[keep], "c": upx[keep], "n": int(keep.sum())}, []


def feat_at(feature, ts):
    """feature = {'ts': int64 array, 'v': float array} -> value at/before ts or None."""
    j = bisect.bisect_right(feature["ts"], ts) - 1
    if j < 0:
        return None
    v = feature["v"][j]
    return None if not np.isfinite(v) else float(v)


def main():
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert psha == "ab0661bac577e3e2", "prereg hash changed after commit - ABORT (R10)"
    log("prereg sha16 %s verified; N declared %d" % (psha, prereg["n_declared"]))
    ce = vb.CostEngine()

    # ---- features ----
    xau = vb.load_series("XAUUSD", "h1")
    xag = vb.load_series("XAGUSD", "h1")
    upx, upx_missing = build_upx({})
    log("features: xau=%s xag=%s upx=%s missing=%s" %
        (xau is not None and xau["n"], xag is not None and xag["n"],
         upx is not None and upx["n"], upx_missing))
    d1s = {sym: vb.load_series(sym, "d1") for sym in ("XAUUSD", "XAGUSD")}
    fund = {}
    fu = json.loads((ROOT / "data/universe/funding_history_v10.json").read_text())
    for sym in ("BTCUSDT", "ETHUSDT"):
        d = fu["symbols"].get(sym, {})
        rows_ = d.get("series", [])
        fund[sym] = {"ts": np.array([r["t"] // 1000 for r in rows_], dtype=np.int64),
                     "r": np.array([r["r"] for r in rows_], dtype=np.float64)}
        log("funding %s: %d obs %s..%s" % (sym, len(rows_),
            time.strftime("%Y-%m-%d", time.gmtime(fund[sym]["ts"][0])) if len(rows_) else "-",
            time.strftime("%Y-%m-%d", time.gmtime(fund[sym]["ts"][-1])) if len(rows_) else "-"))
    taker = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        taker[sym] = mz.load_taker_ratio(sym)
        log("taker %s: %d rows from %s" % (sym, len(taker[sym]["ts"]),
            time.strftime("%Y-%m-%d", time.gmtime(int(taker[sym]["covered_from"])))))

    # ---- bases ----
    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all = ab1.registry_rows(sid)
        oos = [r for r in rows_all if r[13] == 1]
        sc = ab1.SCENS[sid]
        s = vb.load_series_cached(sc["symbol"], sc["tf"], ab1._cache["series"])
        bases[sid] = {"rows_oos": oos, "symbol": sc["symbol"], "tf": sc["tf"], "s": s,
                      "is_end": int(s["ts"][0] + IS_FRAC * (s["ts"][-1] - s["ts"][0])),
                      "rows_all": rows_all, "constructed": False}
        log("base %s %s %s: rows_all=%d oos=%d" % (sid, sc["symbol"], sc["tf"], len(rows_all), len(oos)))
    for cb in prereg["bases_constructed_crypto"]:
        sym = cb["symbol"]
        s = mz.load_crypto(sym, "m15")
        if s is None or s["n"] < 5000:
            log("crypto base %s SKIPPED (no data)" % sym)
            continue
        scen = vg.base_scen_for(cb["family_id"], sym, "m15")
        ind = vb.indicators(s)
        rows, _, _, _ = vg.run_rows(s, scen, ce, ind)
        oos = [r for r in rows if r[13] == 1]
        key = "%s|%s" % (cb["family_id"], sym)
        bases[key] = {"rows_oos": oos, "symbol": sym, "tf": "m15", "s": s,
                      "is_end": int(s["ts"][0] + IS_FRAC * (s["ts"][-1] - s["ts"][0])),
                      "rows_all": rows, "constructed": True}
        log("base %s: rows_all=%d oos=%d" % (key, len(rows), len(oos)))

    # ---- shared static thresholds (IS = first 75% of feature series) ----
    def atr_ratio_series(sym):
        h1 = vb.load_series(sym, "h1")
        d1 = d1s[sym]
        ah = prim.atr(h1["h"], h1["l"], h1["c"], 14)
        ad = prim.atr(d1["h"], d1["l"], d1["c"], 14)
        pos = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        pos = np.clip(pos, 0, len(ad) - 1)
        ratio = np.where((ad[pos] > 0) & np.isfinite(ah), ah / ad[pos], np.nan)
        v = ratio[np.isfinite(ratio)]
        n_is = int(len(v) * IS_FRAC)
        return {"ts": h1["ts"], "v": ratio, "q60": float(np.percentile(v[:n_is], 60)),
                "n_is": n_is}

    def gap_series(sym):
        d1 = d1s[sym]
        op, cl = d1["o"], d1["c"]
        gp = np.full(d1["n"], np.nan)
        gp[1:] = (op[1:] - cl[:-1]) / cl[:-1] * 100.0
        v = np.abs(gp[np.isfinite(gp)])
        n_is = int(len(v) * IS_FRAC)
        return {"ts": d1["ts"], "v": gp, "q70": float(np.percentile(v[:n_is], 70)),
                "n_is": n_is}

    atrq = {sym: atr_ratio_series(sym) for sym in ("XAUUSD", "XAGUSD")}
    gapq = {sym: gap_series(sym) for sym in ("XAUUSD", "XAGUSD")}
    log("static thresholds: ATR q60 XAU %.4f XAG %.4f | gap q70 XAU %.4f%% XAG %.4f%%"
        % (atrq["XAUUSD"]["q60"], atrq["XAGUSD"]["q60"],
           gapq["XAUUSD"]["q70"], gapq["XAGUSD"]["q70"]))

    # F6 DOW mapping computed pre-OOS from TRAIN folds only
    dow_map = {}
    for key, b in bases.items():
        tr = [r for r in b["rows_all"] if r[0] < b["is_end"]]
        stats = {}
        for i, r in enumerate(tr):
            d = time.gmtime(r[0]).tm_wday
            stats.setdefault(d, []).append(r[7])
        ranked = [(d, float(np.mean(v))) for d, v in stats.items() if len(v) >= 5]
        ranked.sort(key=lambda x: -x[1])
        dow_map[key] = {"top2": [d for d, _ in ranked[:2]],
                        "train_expR_by_dow": {DOW[d]: round(e, 4) for d, e in ranked}}
        log("F6 %s top2=%s" % (key, dow_map[key]["top2"]))

    # ---- build the 48 hypotheses ----
    hyps = []
    for base in ("V10-024378", "V10-017850"):
        for k in (4, 12, 24):
            hyps.append({"id": "F1-%s-k%d" % (base, k), "fam": "F1", "base": base, "k": k})
    for base in ("V10-017853", "V10-002209", "V10-005713", "V10-016567"):
        for k in (4, 12, 24):
            hyps.append({"id": "F2-%s-k%d" % (base, k), "fam": "F2", "base": base, "k": k})
    for base in ("V10-017853", "V10-024378"):
        for k in (4, 12, 24):
            hyps.append({"id": "F3-%s-k%d" % (base, k), "fam": "F3", "base": base, "k": k})
    for base, mode in (("V10-017853", "a"), ("V10-024378", "a"), ("V10-002209", "a"),
                       ("V10-017850", "a"), ("V10-005713", "b"), ("V10-016567", "b")):
        hyps.append({"id": "F4-%s-%s" % (base, mode), "fam": "F4", "base": base, "mode": mode})
    for base, mode in (("V10-017853", "a"), ("V10-024378", "a"), ("V10-002209", "a"),
                       ("V10-017850", "a"), ("V10-005713", "b"), ("V10-016567", "b")):
        hyps.append({"id": "F5-%s-%s" % (base, mode), "fam": "F5", "base": base, "mode": mode})
    for base in list(bases.keys()):
        hyps.append({"id": "F6-%s" % base, "fam": "F6", "base": base})
    for cb in prereg["bases_constructed_crypto"]:
        key = "%s|%s" % (cb["family_id"], cb["symbol"])
        if key in bases:
            hyps.append({"id": "F7-%s" % cb["symbol"], "fam": "F7", "base": key})
            hyps.append({"id": "F8-%s" % cb["symbol"], "fam": "F8", "base": key})
    log("hypotheses built: %d (declared %d)" % (len(hyps), prereg["n_declared"]))
    dropped = []
    if upx is None:
        dropped = [h["id"] for h in hyps if h["fam"] == "F3"]
        hyps = [h for h in hyps if h["fam"] != "F3"]
        log("F3 DROPPED (UPX unavailable, missing=%s) - N reduced, disclosed" % upx_missing)

    # ---- evaluate ----
    trials = []
    for h in hyps:
        b = bases[h["base"]]
        base_oos = b["rows_oos"]
        base_m = mm(base_oos)
        if not base_oos:
            trials.append({"id": h["id"], "error": "base_oos_empty"}); continue
        keep = []
        drops = {"no_feature": 0}
        for r in base_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            ok = False
            if h["fam"] in ("F1", "F2"):
                src = xau if h["fam"] == "F1" else xag
                v = ret_over(src["ts"], src["c"], ts, h["k"])
                ok = v is not None and side * v > 0
            elif h["fam"] == "F3":
                v = ret_over(upx["ts"], upx["c"], ts, h["k"])
                ok = v is not None and side * v < 0
            elif h["fam"] == "F4":
                f = feat_at(atrq[b["symbol"]], ts)
                ok = f is not None and ((f <= atrq[b["symbol"]]["q60"]) if h["mode"] == "a"
                                        else (f > atrq[b["symbol"]]["q60"]))
            elif h["fam"] == "F5":
                g = feat_at(gapq[b["symbol"]], ts)
                if g is None:
                    ok = False
                elif h["mode"] == "a":
                    ok = abs(g) <= gapq[b["symbol"]]["q70"]
                else:
                    ok = np.sign(g) == side
            elif h["fam"] == "F6":
                ok = time.gmtime(ts).tm_wday in dow_map[h["base"]]["top2"]
            elif h["fam"] == "F7":
                v = feat_at({"ts": fund[b["symbol"]]["ts"], "v": fund[b["symbol"]]["r"]}, ts)
                j = bisect.bisect_right(fund[b["symbol"]]["ts"], ts) - 1
                v3 = fund[b["symbol"]]["r"][j - 3] if j >= 3 else None
                ok = (v is not None and v3 is not None and side * (v - v3) < 0)
            elif h["fam"] == "F8":
                v = feat_at({"ts": taker[b["symbol"]]["ts"], "v": taker[b["symbol"]]["ratio"]}, ts)
                ok = v is not None and ((v > 0.55 and side == 1) or (v < 0.45 and side == -1))
            if v is None and h["fam"] not in ("F6",):
                drops["no_feature"] += 1
            if ok:
                keep.append(r)
        filt = keep
        fm = mm(filt)
        t = {"id": h["id"], "fam": h["fam"], "base": h["base"],
             "base_symbol": b["symbol"], "tf": b["tf"], "constructed_base": b["constructed"],
             "base_oos": base_m, "filt_oos": fm, "feature_drops": drops["no_feature"]}
        legs = {}
        if fm.get("n"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt]
            legs["cost2x"] = mm(rows_2x)
            idx = np.nonzero(np.ones(len(base_oos), dtype=bool))[0]
            rng = np.random.default_rng(prereg["shuffle_seed"])
            perm = rng.permutation(len(base_oos))
            fake = np.zeros(len(base_oos), dtype=bool)
            fake[perm[:len(filt)]] = True
            sh = [r for r, f in zip(base_oos, fake) if f]
            legs["shuffle"] = mm(sh)
            pnl = np.array([r[7] for r in filt], dtype=np.float64)
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
        t["legs"] = legs
        # frozen gate (verbatim)
        f, bs = fm, base_m
        c2x, shuf = legs.get("cost2x", {}), legs.get("shuffle", {})
        gate = False
        if (f.get("n", 0) and bs.get("pf") not in (None, 0)):
            gate = (f["n"] >= 50 and (f.get("pf") or 0) >= 1.5
                    and (f.get("pf") or 0) >= 1.2 * bs["pf"]
                    and (f.get("dd_pct_at_rung") or 99) <= 15.0
                    and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
                    and ((shuf.get("pf") or 9) < (f.get("pf") or 0))
                    and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
        t["gate_pass"] = bool(gate)
        fails = []
        if f.get("n", 0) and bs.get("pf"):
            if f["n"] < 50: fails.append("n<50")
            if (f.get("pf") or 0) < 1.5: fails.append("pf<1.5")
            if (f.get("pf") or 0) < 1.2 * bs["pf"]: fails.append("pf<1.2x_base")
            if (f.get("dd_pct_at_rung") or 99) > 15.0: fails.append("dd>15")
            if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
            if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
            if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)): fails.append("shuffle>=filt")
            if t.get("pvalue_t") is None: fails.append("p_t:none")
            elif t["pvalue_t"] > 0.05: fails.append("p_t>0.05")
        t["failing_legs"] = fails
        trials.append(t)
        log("%-28s filt n=%-4s pf=%-8s base pf=%-8s p=%-10s pass=%s %s"
            % (h["id"], fm.get("n"), fm.get("pf"), bs.get("pf"), t.get("pvalue_t"),
               t["gate_pass"], ",".join(fails[:3])))

    # ---- BH-FDR within valid tests ----
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    m = len(valid)
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(m, 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = bool(i <= k)
        t["bh_rank"] = i
    for t in trials:
        if t.get("pvalue_t") is None:
            t["bh_reject"] = False
    survivors = [t for t in trials if t["gate_pass"] and t["bh_reject"]]
    near = [t for t in trials if (not t["gate_pass"]) and len(t.get("failing_legs", [])) == 1]
    log("BH: %d valid, k=%d, survivors=%d, near-miss(1 leg)=%d" % (m, k, len(survivors), len(near)))

    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "v39.1 AE4 NEW-FEATURE MINING (frozen prereg ab0661bac577e3e2)",
           "prereg_sha16": psha, "n_declared": prereg["n_declared"],
           "n_evaluated": len(trials), "n_dropped_contingency": dropped,
           "bh": {"n_valid": m, "bh_rejected_rank": k},
           "survivors": survivors, "near_misses_one_leg": near, "trials": trials,
           "dow_map": dow_map,
           "usd_proxy_built": upx is not None,
           "conclusion": None}
    out["conclusion"] = ("survivors=%d of %d evaluated (N declared 48, dropped %d by declared "
                         "contingency); near-misses(1 leg)=%d; honest result recorded; NO enqueue "
                         "unless survivor exists; P1 SPRT is forward-only (documented)."
                         % (len(survivors), len(trials), len(dropped), len(near)))
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s" % OUT)
    for t in survivors:
        log("SURVIVOR: %s filt n=%s pf=%s" % (t["id"], t["filt_oos"].get("n"), t["filt_oos"].get("pf")))


if __name__ == "__main__":
    main()
