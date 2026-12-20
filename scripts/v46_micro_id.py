#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_ID — DEEP MICROSTRUCTURE RESEARCH (owner word DEEP
MICROSTRUCTURE RESEARCH). Prereg committed BEFORE run (R13, idempotent builder).

NEW families (zero overlap with 3M IB1 MA/MB/MC/MD/ME/TF/TG):
  NA fund_vol  — rolling-std(21) of 8h funding obs, tercile of trailing-90 std window (hi/lo)
  NB fund_streak — >=3 consecutive same-sign funding obs (pos/neg) — persistence, new
  NC amihud_slope — 7-bar slope of h1 Amihud illiquidity (rising/falling) — new vs MA level
  ND liq_asym  — down-bar vs up-bar Amihud asymmetry (sell_thin/buy_thin) — new
24 crypto h1 registry bases (12 BTCUSDT + 12 ETHUSDT, 3M IB1 mechanical rule) x 4 x 2
= 192 eligible variants; gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 192 +
seed 1234. Research-only (descriptive, NEVER staged): taker imbalance persistence
profile (ID2) + funding-tercile x ADX-regime interaction (ID4). R45: eligible
families use in-repo funding file + klines c/v only (device-computable). OBI depth
+ true funding term-structure NOT computable (disclosed). No orders; counters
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
import v33_conventions as cc        # noqa: E402 (C1 helpers)

PREREG = ROOT / "docs" / "preregistration" / "v46_micro_prereg_id.json"
OUT = ROOT / "data" / "battery" / "v46_id_micro.json"
DUR = cc.DUR
BASE_CAP = 12


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def build_prereg():
    if PREREG.exists():  # idempotent (R13)
        return hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    prereg = {
        "schema": "v46-3L-ID-micro-prereg",
        "phase": "PHASE 3L (v33) cycle-1 — owner word DEEP MICROSTRUCTURE RESEARCH",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "commit_before_run": True,
        "families_fixed_order": [
            {"tag": "NA", "ks": ["hi", "lo"], "eligible": True,
             "desc": "funding_vol: std of last 21 8h funding obs, tercile of trailing-90 std window"},
            {"tag": "NB", "ks": ["pos", "neg"], "eligible": True,
             "desc": "fund_streak: >=3 consecutive same-sign funding obs ending at entry"},
            {"tag": "NC", "ks": ["up", "dn"], "eligible": True,
             "desc": "amihud_slope: 7-bar slope of h1 Amihud |ret|/(c*v) illiquidity"},
            {"tag": "ND", "ks": ["sell_thin", "buy_thin"], "eligible": True,
             "desc": "liq_asym: median down-bar Amihud vs median up-bar Amihud (trailing 120)"},
        ],
        "bases": "first 12 h1 registry scenarios per symbol by id (3M IB1 mechanical rule): BTCUSDT + ETHUSDT",
        "n_declared_eligible": 192,
        "n_eligible_per_base": 8,
        "gates": {"note": "VERBATIM v36/v39 (asserted at run time)", "filt_n_min": 50,
                  "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
                  "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
                  "p_t_max": 0.05, "bh_alpha": 0.05, "bh_across": "ALL 192 eligible variants",
                  "shuffle_seed": 1234, "is_frac": 0.75},
        "computability_disclosure": "eligible families use ONLY the in-repo funding file + klines c/v (device-computable R45); OBI depth and TRUE funding term-structure are NOT computable (research-only disclosures); taker store is sandbox-only (profile descriptive, never staged); funding x ADX-regime interaction is DESCRIPTIVE (no gate, no variants)",
        "novelty_vs_3M_IB1": "3M IB1 ran MA amihud-PCT-tercile / MB funding sign / MC funding level tercile / MD funding 2-obs slope / ME liq-vol mix. NA (vol of funding), NB (sign streak), NC (amihud SLOPE), ND (directional asymmetry) are new predicate families — no gate re-shop (R10).",
        "enqueue_rule": "survivors => Track AA staging SEPARATE commit ONLY (mechanical order, UNBOUND lesson-26, R45 parity tests) IF device-computable (all 4 eligible families are); else honest not-enqueueable disclosure. NO promotion (R25/R50).",
        "honesty": {"no_orders": True, "counters_untouched": True},
    }
    PREREG.write_text(json.dumps(prereg, indent=1) + "\n")
    return hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]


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


_ORIG_LOAD = vb.load_series


def load_series_singlefile(sym, tf):
    """3M IB1 amendment-1 wrapper carried verbatim (single-file crypto stores)."""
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


def _load_taker_full(sym):
    """RESEARCH-ONLY: (ts, taker_buy_base) from data/altdata/taker monthly m5 files."""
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


def main() -> int:
    t0 = time.time()
    vb.load_series = load_series_singlefile
    psha = build_prereg()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    N = prereg["n_declared_eligible"]
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    log("prereg sha16 %s; N eligible=%d" % (psha, N))
    ce = vb.CostEngine()
    for sym_, d_ in ce.funding.items():
        rates_ = d_[1]
        vb.FUND_P90[sym_] = float(np.percentile(np.abs(rates_), 90)) if len(rates_) else 0.0
    FUND = load_funding()

    by_sym = {"BTCUSDT": [], "ETHUSDT": []}
    for sid in sorted(ab1.SCENS):
        sc = ab1.SCENS[sid]
        if sc["symbol"] in by_sym and sc["tf"] == "h1":
            if len(by_sym[sc["symbol"]]) < BASE_CAP:
                by_sym[sc["symbol"]].append(sid)
    bases = {}
    for sym, sids in sorted(by_sym.items()):
        assert len(sids) == BASE_CAP, "base cap drift %s" % sym
        for sid in sids:
            rows_all = ab1.registry_rows(sid)
            bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                          "symbol": sym, "tf": "h1"}
    assert len(bases) == 24
    log("bases: 24 (12 BTCUSDT + 12 ETHUSDT)")

    S = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        s = vb.load_series(sym, "h1")
        s["_ind"] = vb.indicators(s)
        rets = np.full(s["n"], np.nan)
        rets[1:] = s["c"][1:] / s["c"][:-1] - 1.0
        amihud = np.abs(rets) / np.maximum(s["c"] * s["v"], 1e-12)
        s["_amihud"] = amihud
        S["%s_h1" % sym] = s

    # ---- funding helper (extended: rolling std + streak) -------------------------
    def funding_state(sym, ts):
        f = FUND.get(sym)
        if not f:
            return None
        ts_arr, rr = f
        j = bisect.bisect_right(ts_arr, ts) - 1
        if j < 0:
            return None
        out = {"rate": float(rr[j])}
        if j >= 20:
            lo = max(0, j - 20)
            out["std21"] = float(np.std(rr[lo: j + 1]))
        # percentile of std21 within trailing 90 std21 values
        if j >= 109:
            stds = [float(np.std(rr[max(0, k - 20): k + 1])) for k in range(j - 89, j + 1)]
            w = np.array(stds[:-1], dtype=np.float64)
            out["std_pct"] = float((w < out["std21"]).mean()) if len(w) >= 30 else None
        # sign streak
        st = 0
        for k in range(j, max(-1, j - 10), -1):
            r = rr[k]
            if r == 0:
                break
            if st == 0 or (st > 0 and r > 0) or (st < 0 and r < 0):
                st = st + 1 if r > 0 else st - 1
            else:
                break
        out["streak"] = st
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
            cond = None
            if tag == "NA":
                fs = funding_state(sym, ts)
                if fs and fs.get("std_pct") is not None:
                    cond = bool(fs["std_pct"] >= 2 / 3) if k == "hi" else bool(fs["std_pct"] <= 1 / 3)
            elif tag == "NB":
                fs = funding_state(sym, ts)
                if fs:
                    cond = bool(fs["streak"] >= 3) if k == "pos" else bool(fs["streak"] <= -3)
            elif tag == "NC":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 14:
                    a = h1["_amihud"][j - 13: j - 6]
                    b_ = h1["_amihud"][j - 6: j + 1]
                    if np.isfinite(a.mean()) and np.isfinite(b_.mean()):
                        cond = bool(b_.mean() > a.mean()) if k == "up" else bool(b_.mean() < a.mean())
            elif tag == "ND":
                j = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if j >= 120:
                    w = h1["_amihud"][j - 119: j + 1]
                    ret_w = h1["c"][j - 119: j + 1] / h1["c"][j - 120: j] - 1.0
                    dn = w[ret_w < 0]
                    up = w[ret_w > 0]
                    if len(dn) >= 10 and len(up) >= 10:
                        md, mu = float(np.median(dn)), float(np.median(up))
                        cond = bool(md > mu) if k == "sell_thin" else bool(md < mu)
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

    results, survivors = [], []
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
        results.append({"id": v["id"], "legs": legs, "fails": fails,
                        "verdict": "PASS_pending_BH" if not fails else "FAIL"})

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

    # ---- ID2 research-only: taker imbalance persistence profile (BTCUSDT) --------
    taker_profile = None
    tb = _load_taker_full("BTCUSDT")
    if tb is not None:
        s = S["BTCUSDT_h1"]
        pos = np.searchsorted(tb[0], s["ts"])
        ok = (pos < len(tb[0])) & (tb[0][np.minimum(pos, len(tb[0]) - 1)] == s["ts"])
        imb = np.full(s["n"], np.nan)
        imb[ok] = (2.0 * tb[1][pos[ok]] - s["v"][ok]) / np.maximum(s["v"][ok], 1e-12)
        vals = imb[~np.isnan(imb)]
        if len(vals) > 100:
            ac = {}
            for lag in (1, 2, 3, 6, 12):
                a, b_ = vals[:-lag], vals[lag:]
                m_ = ~(np.isnan(a) | np.isnan(b_))
                if m_.sum() > 50:
                    ac[str(lag)] = round(float(np.corrcoef(a[m_], b_[m_])[0, 1]), 4)
            taker_profile = {"symbol": "BTCUSDT", "n_hours": int(len(vals)),
                             "mean_abs_imb": round(float(np.mean(np.abs(vals))), 4),
                             "share_abs_gt_0p1": round(float((np.abs(vals) > 0.1).mean()), 4),
                             "autocorr_hourly": ac,
                             "note": "RESEARCH-ONLY (sandbox taker store; device stores carry NO taker columns - never staged)"}

    # ---- ID4 research-only: funding-tercile x ADX-regime interaction -------------
    interaction = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        h1 = S["%s_h1" % sym]
        cells = {}
        for sid in sorted(bases):
            if bases[sid]["symbol"] != sym:
                continue
            for r in bases[sid]["rows_oos"]:
                ts = r[0]
                fs = funding_state(sym, ts)
                if not fs or fs.get("rate") is None:
                    continue
                ts_arr, rr = FUND[sym]
                j = bisect.bisect_right(ts_arr, ts) - 1
                lo = max(0, j - 89)
                win = np.asarray(rr[lo: j + 1], dtype=np.float64)
                if len(win) < 30:
                    continue
                pct = float((win < rr[j]).mean())
                fter = "lo" if pct <= 1 / 3 else ("hi" if pct >= 2 / 3 else "mid")
                jj = cc.fidx_bisect(h1["ts"], ts, DUR["h1"])
                if jj < 0:
                    continue
                adx = h1["_ind"]["adx14"][jj]
                if not np.isfinite(adx):
                    continue
                reg = "trend" if adx >= 25 else ("chop" if adx < 20 else "mid")
                cells.setdefault((fter, reg), []).append(r[7])
        interaction[sym] = {
            "%s_%s" % key: {"n": len(v), "mean_R": round(float(np.mean(v)), 4),
                            "wr": round(float(np.mean(np.array(v) > 0)), 4)}
            for key, v in sorted(cells.items()) if len(v) >= 20
        }

    out = {
        "schema": "v46-3L-ID-micro",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v46_micro_prereg_id.json",
        "prereg_sha16": psha,
        "n_declared_eligible": N,
        "n_results_eligible": len(results),
        "bh_alpha": 0.05,
        "survivors": survivors,
        "results_eligible": results,
        "id2_taker_profile": taker_profile,
        "id4_funding_regime_interaction": interaction,
        "honesty": {"no_orders": True, "counters_untouched": True,
                    "no_enqueue_in_script": True,
                    "research_only": ["id2_taker_profile", "id4_funding_regime_interaction"],
                    "not_computable_disclosed": ["OBI depth", "true funding term-structure"]},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:8]))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
