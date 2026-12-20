#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_ID DEEP MICROSTRUCTURE RESEARCH RUN N=288 (prereg
53422269ecfdf38d, committed BEFORE run, R13). 6 NEW families NK-NP on 24 crypto
h1 bases. Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 288 + seed 1234 +
IS 0.75. Survivors => Track AE staging SEPARATE commit ONLY. No orders; counters
untouched.
"""
from __future__ import annotations

import bisect
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
from v33_conventions import DUR     # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v49_micro_prereg_nd.json"
OUT = ROOT / "data" / "battery" / "v49_nd_micro.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def load_funding():
    d = json.loads((ROOT / "data" / "universe" / "funding_history_v10.json").read_text())
    out = {}
    for sym, v in d["symbols"].items():
        hist = v.get("series") or []
        if not hist:
            continue
        ts = np.asarray([int(h["t"]) // 1000 for h in hist], dtype=np.int64)
        rr = np.asarray([float(h["r"]) for h in hist], dtype=np.float64)
        order = np.argsort(ts)
        out[sym] = (ts[order], rr[order])
    return out


def load_series_singlefile(sym, tf):
    fp = ROOT / "data" / "historical" / ("%s_%s.csv.gz" % (sym, tf))
    if not fp.exists():
        return None
    arr = vb._read_csv_gz(fp)
    if arr is None or len(arr) == 0:
        return None
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    _, idx = np.unique(arr[:, 0], return_index=True)
    arr = arr[np.sort(idx)]
    return {"o": arr[:, 1], "h": arr[:, 2], "l": arr[:, 3], "c": arr[:, 4],
            "v": arr[:, 5], "ts": arr[:, 0].astype(np.int64), "n": len(arr),
            "_singlefile": fp.name}


_ORIG_LOAD = vb.load_series


def load_series_wrapped(sym, tf):
    """3M IB1 amendment-1 wrapper carried verbatim: try the standard loader first,
    fall back to the single-file crypto store (same parser, engine-paths unchanged)."""
    s0 = _ORIG_LOAD(sym, tf)
    if s0 is not None:
        return s0
    return load_series_singlefile(sym, tf)


def main() -> int:
    t0 = time.time()
    vb.load_series = load_series_wrapped  # amendment-1 loader gap (same as 3M IB1/MD/3L ID)
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    assert psha == "53422269ecfdf38d", "prereg drift: %s" % psha
    N = prereg["n_declared"]
    assert N == 288, "prereg N drift"
    log("prereg sha16 %s verified; N declared %d" % (psha, N))
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    ce = vb.CostEngine()
    for sym_, d_ in ce.funding.items():
        rates_ = d_[1]
        vb.FUND_P90[sym_] = float(np.percentile(np.abs(rates_), 90)) if len(rates_) else 0.0
    FUND = load_funding()

    by_sym = {"BTCUSDT": [], "ETHUSDT": []}
    for sid in sorted(ab1.SCENS):
        sc = ab1.SCENS[sid]
        if sc["symbol"] in by_sym and sc["tf"] == "h1":
            if len(by_sym[sc["symbol"]]) < 12:
                by_sym[sc["symbol"]].append(sid)
    bases = {}
    for sym, sids in sorted(by_sym.items()):
        assert len(sids) == 12, "base cap drift %s" % sym
        for sid in sids:
            rows_all = ab1.registry_rows(sid)
            bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                          "symbol": sym, "tf": "h1"}
    assert len(bases) == 24
    log("bases: 24 (12 BTCUSDT + 12 ETHUSDT)")

    S = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        s = load_series_wrapped(sym, "h1")
        assert s is not None and s["n"] > 1000
        s["_ind"] = vb.indicators(s)
        c, h, l = s["c"], s["h"], s["l"]
        n = s["n"]
        # per-bar Kaufman efficiency (24-bar), cached
        er = np.full(n, np.nan)
        # per-bar 12-bar shadow sums, cached
        usum = np.full(n, np.nan)
        lsum = np.full(n, np.nan)
        for i in range(24, n):
            chg = abs(float(c[i] - c[i - 24]))
            path = float(np.sum(np.abs(c[i - 23: i + 1] - c[i - 24: i])))
            if path > 0:
                er[i] = chg / path
            usum[i] = float(np.sum(h[i - 11: i + 1] - c[i - 11: i + 1]))
            lsum[i] = float(np.sum(c[i - 11: i + 1] - l[i - 11: i + 1]))
        s["_er24"] = er
        s["_usum12"] = usum
        s["_lsum12"] = lsum
        S["%s_h1" % sym] = s

    # funding z-series (trailing 90-obs EXCLUDING current), cached per symbol
    FZ = {}
    for sym, (fts, rr) in FUND.items():
        z = np.full(len(rr), np.nan)
        for k in range(90, len(rr)):
            w = rr[k - 90: k]
            sd = float(np.std(w))
            if sd > 0:
                z[k] = (rr[k] - float(np.mean(w))) / sd
        FZ[sym] = (fts, rr, z)

    def funding_state(sym, ts):
        f = FZ.get(sym)
        if not f:
            return None
        fts, rr, z = f
        j = bisect.bisect_right(fts, ts) - 1
        if j < 0:
            return None
        out = {"rate": float(rr[j])}
        if j >= 1:
            out["prev"] = float(rr[j - 1])
        if j >= 29:
            out["ma30"] = float(np.mean(rr[j - 29: j + 1]))
        if j >= 93:
            out["z"] = float(z[j])
            out["z3ago"] = float(z[j - 3])
        return out

    def eval_variant(v):
        b = bases[v["sid"]]
        sym = v["sym"]
        h1 = S["%s_h1" % sym]
        rows_oos = b["rows_oos"]
        kept = []
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts = r[0]
            side = 1 if r[1] == 1 else -1
            cond = None
            if tag in ("NK", "NL", "NP"):
                fs = funding_state(sym, ts)
                if fs is None:
                    continue
                if tag == "NK":
                    if "prev" in fs:
                        if k == "up_flip":
                            cond = bool(fs["prev"] <= 0 and fs["rate"] > 0)
                        else:
                            cond = bool(fs["prev"] >= 0 and fs["rate"] < 0)
                elif tag == "NL":
                    if "ma30" in fs:
                        cond = bool(fs["rate"] > fs["ma30"]) if k == "above" \
                            else bool(fs["rate"] < fs["ma30"])
                elif tag == "NP":
                    if "z" in fs:
                        d = fs["z"] - fs["z3ago"]
                        cond = bool(d >= 1.0) if k == "up" else bool(d <= -1.0)
            elif tag in ("NM", "NN", "NO"):
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if tag == "NM":
                    if j >= 240 and np.isfinite(h1["_er24"][j]):
                        w = h1["_er24"][j - 239: j + 1]
                        w = w[np.isfinite(w)]
                        if len(w) >= 100:
                            pct = float((w < h1["_er24"][j]).mean())
                            cond = bool(pct >= 2 / 3) if k == "hi" else bool(pct <= 1 / 3)
                elif tag == "NN":
                    if j >= 24 and np.isfinite(h1["_usum12"][j]) and np.isfinite(h1["_lsum12"][j]):
                        su, sl = float(h1["_usum12"][j]), float(h1["_lsum12"][j])
                        if su + sl > 0:
                            cond = bool(su >= 2.0 * max(sl, 1e-12)) if k == "up_dom" \
                                else bool(sl >= 2.0 * max(su, 1e-12))
                elif tag == "NO":
                    if j >= 3:
                        gaps_up = all(h1["o"][j - i] > h1["c"][j - i - 1] for i in (0, 1, 2))
                        gaps_dn = all(h1["o"][j - i] < h1["c"][j - i - 1] for i in (0, 1, 2))
                        cond = bool(gaps_up) if k == "up3" else bool(gaps_dn)
            if cond is None:
                continue
            if cond:
                kept.append(r)
        return kept

    variants = []
    for sid in sorted(bases):
        sym = bases[sid]["symbol"]
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                variants.append({"id": "F%s%s-%s" % (fam["tag"], k, sid),
                                 "sid": sid, "sym": sym, "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)

    results, near_miss, survivors = [], [], []
    for v in variants:
        b = bases[v["sid"]]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        kept = eval_variant(v)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(rows_oos))
            fake_ids = set(int(i) for i in m[:len(kept)])
            sh = [r for i, r in enumerate(rows_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl))
        legs["cost2x"] = c2x
        legs["shuffle"] = shuf
        legs["p_t"] = p_t
        fails = []
        if (f.get("n") or 0) < gf["filt_n_min"]:
            fails.append("filt.n<50")
        if (f.get("pf") or 0) < gf["filt_pf_min"]:
            fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < gf["filt_pf_vs_base"] * (base_m.get("pf") or 0):
            fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > gf["filt_dd_max"]:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < gf["cost2x_pf_min"]:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)):
            fails.append("shuffle>=filt")
        if p_t is None or p_t > gf["p_t_max"]:
            fails.append("p_t>0.05")
        rec = {"id": v["id"], "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": v["id"], "fails": fails})

    pvals = [r["legs"]["p_t"] if r["verdict"] == "PASS_pending_BH" else 1.0 for r in results]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")

    out = {
        "schema": "v49-3N-ND-micro",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v49_micro_prereg_nd.json",
        "prereg_commit": "BEFORE run (R13; sha16 53422269ecfdf38d asserted)",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar filters; funding obs = last 8h observation at/before entry (no lookahead); predicates in-script (crypto-only micro run, metals never touched)",
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track AE staging SEPARATE commit only (mechanical order, UNBOUND) IF survivors AND device-computable"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:16]))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
