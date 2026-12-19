#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IB1 — MICROSTRUCTURE V4 RUN (prereg committed BEFORE run, R13).

Crypto (BTCUSDT/ETHUSDT h1) registry bases x 5 ENQUEUE-ELIGIBLE microstructure filter
families (Amihud state, funding sign/pct/slope, liquidity-volume mix — ALL
device-computable) + 2 RESEARCH-ONLY taker families (sandbox-descriptive only, NEVER
staged). Corrected C1 completed-bar conventions from the first line. Gates VERBATIM
v36/v39 + BH-FDR alpha 0.05 across ALL 240 eligible. Survivors => Track X staging
SEPARATE commit ONLY. No orders; counters untouched.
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
import v33_conventions as cc        # noqa: E402 (C1 helpers)

PREREG = ROOT / "docs" / "preregistration" / "v33_micro_prereg_ib1.json"
OUT = ROOT / "data" / "battery" / "v33_ib1_micro.json"
DUR = cc.DUR
BASE_CAP = 12


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def load_funding():
    """funding_history_v10.json schema: symbols.<SYM>.series = [{t: ms_epoch, r: rate}]."""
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


def _load_taker(sym):
    """RESEARCH-ONLY helper: data/altdata/taker <SYM>_m5 monthly files
    (ts,o,h,l,c,v,taker_buy_base,quote_vol) -> (ts, taker_buy_base) arrays."""
    files = sorted((ROOT / "data" / "altdata" / "taker").glob("%s_m5_*.csv.gz" % sym))
    if not files:
        return None
    import gzip
    ts_l, tb_l = [], []
    for fp in files:
        with gzip.open(fp, "rt") as fh:
            for line in fh:
                parts = line.strip().split(",")
                if len(parts) >= 7:
                    try:
                        ts_l.append(int(parts[0]))
                        tb_l.append(float(parts[6]))
                    except ValueError:
                        continue
    if not ts_l:
        return None
    return np.asarray(ts_l, dtype=np.int64), np.asarray(tb_l, dtype=np.float64)


_ORIG_LOAD = vb.load_series


def load_series_singlefile(sym, tf):
    """3M IB1 AMENDMENT 1 (pre-run, disclosed): the repo crypto historical stores are
    single-file `<SYM>_<TF>.csv.gz` (6-col, same schema) which NEITHER loader glob
    pattern matches (`*_full.csv.gz` / `*_TF_*.csv.gz`) — load_series returned None
    for every USDT symbol. This wrapper tries the ORIGINAL loader first, then the
    single-file fallback through the SAME _read_csv_gz parser (identical schema and
    engine dedupe/increasing-ts contract). Data files = committed repo stores;
    engine paths (registry_rows) are UNCHANGED."""
    s0 = _ORIG_LOAD(sym, tf)
    if s0 is not None:
        return s0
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


def main() -> int:
    t0 = time.time()
    vb.load_series = load_series_singlefile  # amendment 1 wrapper (disclosed)
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    N = prereg["n_declared_eligible"]
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    log("prereg sha16 %s; N eligible=%d" % (psha, N))
    ce = vb.CostEngine()
    # AMENDMENT 1 (pre-run, disclosed): vb.FUND_P90 is populated by the battery CLI
    # main() from the SAME funding file — importing scripts leaves it empty, and the
    # registered FGATE semantics (gate_filter) need it for crypto symbols. Reproduce
    # the CLI initialization EXACTLY (formula verbatim) — engine-faithful, no change.
    for sym_, d_ in ce.funding.items():
        rates_ = d_[1]
        vb.FUND_P90[sym_] = float(np.percentile(np.abs(rates_), 90)) if len(rates_) else 0.0
    FUND = load_funding()
    log("funding symbols loaded: %s" % sorted(FUND))

    # ---- bases (mechanical: first 12 h1 scenarios per symbol by id) --------------
    by_sym = {"BTCUSDT": [], "ETHUSDT": []}
    for sid in sorted(ab1.SCENS):
        sc = ab1.SCENS[sid]
        if sc["symbol"] in by_sym and sc["tf"] == "h1":
            if len(by_sym[sc["symbol"]]) < BASE_CAP:
                by_sym[sc["symbol"]].append(sid)
    bases = {}
    for sym, sids in sorted(by_sym.items()):
        assert len(sids) == BASE_CAP, "base cap drift %s: %d" % (sym, len(sids))
        for sid in sids:
            rows_all = ab1.registry_rows(sid)
            oos = [r for r in rows_all if r[13] == 1]
            bases[sid] = {"rows_oos": oos, "symbol": sym, "tf": "h1"}
        log("%s: %d bases (ids %s..%s)" % (sym, len(sids), sids[0], sids[-1]))
    assert len(bases) == 24

    # ---- series + amihud/volume precomputes --------------------------------------
    S = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        for tf in ("h1", "m5"):
            s = vb.load_series(sym, tf)
            if s is None:
                continue
            s["_ind"] = vb.indicators(s)
            rets = np.full(s["n"], np.nan)
            rets[1:] = s["c"][1:] / s["c"][:-1] - 1.0
            amihud = np.abs(rets) / np.maximum(s["c"] * s["v"], 1e-12)
            s["_amihud"] = amihud
            if tf == "m5":
                tb = _load_taker(sym)  # RESEARCH-ONLY (device stores lack taker cols)
                imb = np.full(s["n"], np.nan)
                if tb is not None:
                    pos = np.searchsorted(tb[0], s["ts"])
                    ok = (pos < len(tb[0])) & (tb[0][np.minimum(pos, len(tb[0]) - 1)] == s["ts"])
                    imb[ok] = (2.0 * tb[1][pos[ok]] - s["v"][ok]) / np.maximum(s["v"][ok], 1e-12)
                s["_taker"] = imb
            S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    # ---- variants (mechanical, prereg order) -------------------------------------
    fams = prereg["families_fixed_order"]
    variants = []
    for sid in sorted(bases):
        sym = bases[sid]["symbol"]
        for fam in fams:
            if not fam["eligible"]:
                continue
            for k in fam["ks"]:
                variants.append({"id": "F%s%s-%s" % (fam["tag"], k if k != "" else "x", sid),
                                 "sid": sid, "sym": sym, "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drifted %d != %d" % (len(variants), N)
    log("grid: %d eligible variants OK" % N)

    # research-only taker variants (BTC/ETH m5, separate results, never staged)
    research = []
    for sid in sorted(bases):
        sym = bases[sid]["symbol"]
        for fam in fams:
            if fam["eligible"]:
                continue
            for k in fam["ks"]:
                research.append({"id": "F%s%s-%s" % (fam["tag"], k if k != "" else "x", sid),
                                 "sid": sid, "sym": sym, "tag": fam["tag"], "k": k})

    def funding_at(sym, ts):
        f = FUND.get(sym)
        if not f:
            return None, None, None
        ts_arr, rr = f
        j = bisect.bisect_right(ts_arr, ts) - 1
        if j < 0:
            return None, None, None
        lo = max(0, j - 89)
        win = rr[lo: j + 1]
        pct = float((win < rr[j]).mean()) if len(win) >= 30 else None
        slope = None
        if j >= 2:
            a, b_ = rr[j], rr[j - 2]
            slope = 1 if b_ > a else (-1 if b_ < a else 0)
        return float(rr[j]), pct, slope

    def eval_variant(v):
        b = bases[v["sid"]]
        sym = v["sym"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        h1 = S.get("%s_h1" % sym)
        m5 = S.get("%s_m5" % sym)
        kept, drops = [], 0
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            cond = None
            if tag in ("MA", "ME") and h1 is not None:
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 300 and np.isfinite(h1["_amihud"][j]):
                    w = h1["_amihud"][j - 299: j + 1]
                    pct_a = float((w[~np.isnan(w)] < h1["_amihud"][j]).mean())
                    if tag == "MA":
                        cond = bool(pct_a >= 2 / 3) if k == "top" else bool(pct_a <= 1 / 3)
                    else:
                        pct_v = float((h1["v"][j - 299: j + 1] < h1["v"][j]).mean())
                        cond = (bool(pct_v >= 2 / 3 and pct_a >= 2 / 3) if k == "hot"
                                else bool(pct_v <= 1 / 3 and pct_a <= 1 / 3))
            elif tag in ("MB", "MC", "MD"):
                rate, pct, slope = funding_at(sym, ts)
                if tag == "MB":
                    cond = (bool(rate > 0) if k == "pos" else bool(rate < 0)) if rate is not None else None
                elif tag == "MC":
                    cond = (bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)) if pct is not None else None
                elif tag == "MD":
                    cond = (bool(slope == 1) if k == "up" else bool(slope == -1)) if slope is not None else None
            if cond is None:
                drops += 1
                continue
            if cond:
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f, "feature_drops": drops}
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
        return {"id": v["id"], "legs": legs, "fails": fails,
                "verdict": "PASS_pending_BH" if not fails else "FAIL"}

    results = []
    for v in variants:
        results.append(eval_variant(v))
        if len(results) % 60 == 0:
            log("eligible %d/%d" % (len(results), N))
    near_miss = [r for r in results if len(r["fails"]) == 1]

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
    survivors = []
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")

    # research-only taker legs (descriptive; no gates-enqueue path)
    res_rows = []
    for v in research:
        m5 = S.get("%s_m5" % v["sym"])
        b = bases[v["sid"]]
        if m5 is None:
            continue
        kept = []
        for r in b["rows_oos"]:
            ts = r[0]
            j = cc.fidx_bisect(m5["ts"], ts, DUR["m5"])
            if j < 288:
                continue
            tb = m5["_taker"]
            imb = tb[j - 287: j + 1]
            z = (imb[-1] - imb.mean()) / imb.std() if imb.std() > 0 else 0.0
            if v["tag"] == "TF":
                cond = z > 1 if v["k"] == "hi" else z < -1
            else:
                signs = np.sign(imb[-6:])
                cond = bool(np.all(signs > 0)) if v["k"] == "buy6" else bool(np.all(signs < 0))
            if cond:
                kept.append(r)
        m = mm(kept)
        res_rows.append({"id": v["id"], "filt_oos": m, "research_only": True,
                         "not_device_computable": True})

    out = {
        "schema": "v33-IB1-micro-v4",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v33_micro_prereg_ib1.json",
        "prereg_sha16": psha,
        "n_bases": len(bases),
        "n_declared_eligible": N,
        "n_results_eligible": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar; funding obs = last 8h stamp <= entry (predetermined)",
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results_eligible": results,
        "research_only_taker": res_rows,
        "research_only_note": "taker imbalance/OBI families: device forward stores carry NO taker columns => NEVER staged, descriptive only",
        "term_structure_note": "TRUE multi-tenor funding term structure NOT computable in-repo; MD = single-series 3-obs slope proxy (disclosed)",
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track X staging SEPARATE commit only (eligible survivors)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:10]))
    log("near-miss one-leg: %d | research rows: %d" % (len(near_miss), len(res_rows)))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
