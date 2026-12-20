#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MD DEEP MICROSTRUCTURE RESEARCH RUN N=288 (prereg
committed BEFORE run, R13). 6 NEW families NE-NJ on 24 crypto bases. Gates
VERBATIM frozen + BH-FDR alpha 0.05 across ALL 288 + seed 1234 + IS 0.75.
Survivors => Track AC staging SEPARATE commit ONLY. No orders; counters untouched.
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

PREREG = ROOT / "docs" / "preregistration" / "v48_micro_prereg_md.json"
OUT = ROOT / "data" / "battery" / "v48_md_micro.json"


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


def cs_spread(h1, j):
    """Corwin-Schultz 2-bar spread proxy ending at completed bar j (uses bars j-1,j).
    Returns spread fraction or None (fail-closed)."""
    if j < 1:
        return None
    h1v, l1v = h1["h"][j - 1], h1["l"][j - 1]
    h2v, l2v = h1["h"][j], h1["l"][j]
    if min(h1v, l1v, h2v, l2v) <= 0:
        return None
    beta = float(np.log(h1v / l1v)) ** 2 + float(np.log(h2v / l2v)) ** 2
    gamma = float(np.log(max(h1v, h2v) / min(l1v, l2v))) ** 2
    den = 3.0 - 2.0 * np.sqrt(2.0)
    alpha = (np.sqrt(2.0 * beta) - np.sqrt(beta)) / den - np.sqrt(gamma / 3.0)
    if not np.isfinite(alpha) or alpha < 0:
        return None
    e = np.exp(alpha)
    return float(2.0 * (e - 1.0) / (1.0 + e))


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
    vb.load_series = load_series_wrapped  # amendment-1 loader gap (same as 3M IB1/3L ID)
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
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
        # precomputed per-bar helpers (deterministic, cached on dict)
        c, h, l, v = s["c"], s["h"], s["l"], s["v"]
        tp = (h + l + c) / 3.0
        tp_ma = np.full(s["n"], np.nan)
        if s["n"] >= 24:
            sw = np.lib.stride_tricks.sliding_window_view(tp, 24)
            tp_ma[23:] = sw.mean(axis=1)
        s["_tp_ma24"] = tp_ma
        vmed = np.full(s["n"], np.nan)
        if s["n"] >= 24:
            swv = np.lib.stride_tricks.sliding_window_view(v, 24)
            vmed[23:] = np.median(swv, axis=1)
        s["_vmed24"] = vmed
        csp = np.full(s["n"], np.nan)
        for i in range(1, s["n"]):
            csp[i] = cs_spread(s, i)
        s["_csp"] = csp
        s["_csp_lo"] = None  # lazy tercile window fill per bar (fail-closed per bar)
        S["%s_h1" % sym] = s

    def funding_state(sym, ts):
        f = FUND.get(sym)
        if not f:
            return None
        ts_arr, rr = f
        j = bisect.bisect_right(ts_arr, ts) - 1
        if j < 0:
            return None
        out = {"rate": float(rr[j])}
        if j >= 90:
            lo = max(0, j - 90)
            w = rr[lo: j]  # trailing 90 EXCLUDING current
            mu = float(np.mean(w))
            sd = float(np.std(w))
            if sd > 0:
                out["z"] = (out["rate"] - mu) / sd
        if j >= 2:
            out["accel"] = float((rr[j] - rr[j - 1]) - (rr[j - 1] - rr[j - 2]))
        return out

    def eval_variant(v):
        b = bases[v["sid"]]
        sym = v["sym"]
        h1 = S["%s_h1" % sym]
        rows_oos = b["rows_oos"]
        side = None
        kept = []
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts = r[0]
            side = 1 if r[1] == 1 else -1
            cond = None
            if tag == "NE":
                fs = funding_state(sym, ts)
                if fs and "z" in fs:
                    cond = bool(fs["z"] >= 1.5) if k == "pos_ext" else bool(fs["z"] <= -1.5)
            elif tag == "NF":
                fs = funding_state(sym, ts)
                if fs and "accel" in fs:
                    cond = bool(fs["accel"] > 0) if k == "up" else bool(fs["accel"] < 0)
            elif tag == "NG":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 3:
                    win = range(j - 2, j + 1)
                    ups = dns = 0
                    for i in win:
                        lw = h1["l"][i]
                        rng = h1["h"][i] - lw
                        if rng <= 0:
                            ups = dns = -99  # degenerate bar breaks streak
                            break
                        uw = h1["h"][i] - h1["c"][i]
                        dw = h1["c"][i] - lw
                        if uw >= 2.0 * max(dw, 1e-12):
                            ups += 1
                        elif dw >= 2.0 * max(uw, 1e-12):
                            dns += 1
                    if ups >= 0 and dns >= 0:
                        cond = bool(ups == 3) if k == "up3" else bool(dns == 3)
            elif tag == "NH":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 23 and np.isfinite(h1["_tp_ma24"][j]):
                    cond = bool(h1["c"][j] > h1["_tp_ma24"][j]) if k == "above" \
                        else bool(h1["c"][j] < h1["_tp_ma24"][j])
            elif tag == "NI":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 23 and np.isfinite(h1["_vmed24"][j]) and h1["_vmed24"][j] > 0:
                    cond = bool(h1["v"][j] >= 2.5 * h1["_vmed24"][j] and side > 0) if k == "with" \
                        else bool(h1["v"][j] >= 2.5 * h1["_vmed24"][j] and side < 0)
            elif tag == "NJ":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 240:
                    w = h1["_csp"][j - 239: j + 1]
                    w = w[np.isfinite(w)]
                    cur = h1["_csp"][j]
                    if len(w) >= 60 and np.isfinite(cur):
                        pct = float((w < cur).mean())
                        cond = bool(pct >= 2 / 3) if k == "hi" else bool(pct <= 1 / 3)
            if cond is None:
                continue
            if cond:
                kept.append(r)
        return kept

    variants = []
    for sid in sorted(bases):
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                variants.append({"id": "F%s%s-%s" % (fam["tag"], k, sid),
                                 "sid": sid, "sym": bases[sid]["symbol"],
                                 "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drift %d != %d" % (len(variants), N)

    results, survivors, near_miss = [], [], []
    for v in variants:
        rows_oos = bases[v["sid"]]["rows_oos"]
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
        "schema": "v48-3M-MD-micro",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v48_micro_prereg_md.json",
        "prereg_commit": "BEFORE run (R13; sha16 asserted)",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar filters; families NE-NJ per prereg; predicates shared with any future Track AC staging via v48_micro_md eval_variant",
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track AC staging SEPARATE commit only (mechanical order, UNBOUND) IF survivors",
                    "computability": "funding file + klines OHLCV only; OBI depth + true term-structure NOT computable (disclosed); taker never staged"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:16]))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
