#!/usr/bin/env python3
"""PHASE 2W (v32.1) LB1 — META-LABEL + TRIPLE-BARRIER RUN (prereg 472a965, committed
BEFORE run, R13).

Meta-label filter predicting P(triple-barrier win) over the 6 registry bases
(same as 3L/3M lineage; G/T/H34 substitution disclosed verbatim in the prereg):
  - labels: triple-barrier PT/SL in ATR14-at-signal-bar-C1 units, entry = open of
    the bar AFTER the signal bar (engine convention), horizon H = 24 h1 bars,
    same-bar-both-barriers => SL first (conservative), horizontal = sign(ret);
    y = 1 iff label > 0. TB labels are TRAIN-ONLY (forward keep-rule uses
    features+model only => R45 forward-computable).
  - features f1..f5: Track G arch family shape under C1/C2 corrected conventions.
  - model: vg.logistic_fit (deterministic), IS-0.75 train, purged 5-fold CV
    (embargo 64 BASE BARS inside CV via bar-index exclusion) selects theta from
    {0.45,0.50,0.55} by mean purged-CV filtered ENGINE-R expectancy; final fit on
    all IS rows; OOS keep = p >= theta.
  - gates VERBATIM v36/v39/3M-IA1 (50 / 1.5 / 1.2x base / 15 / cost2x 1.5 / expR>0 /
    shuffle<pfilt / p_t<=0.05, seed 1234) + BH-FDR alpha 0.05 over ALL 18 trials.
Survivors => Track AG staging SEPARATE commit ONLY. Honest zero allowed.
No orders; counters untouched.
"""
from __future__ import annotations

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
import v32_ghij_gates as vg         # noqa: E402
import v33_conventions as cc        # noqa: E402 (C1/C2 helpers)

PREREG = ROOT / "docs" / "preregistration" / "v321_lb1_metalabel_prereg.json"
OUT = ROOT / "data" / "battery" / "v321_lb1_metalabel.json"
D1 = cc.DUR["d1"]
PURGE = 64           # pinned: embargo in BASE BARS
THETA_GRID = (0.45, 0.50, 0.55)
FOLDS = 5
# amendment 1 (pre-run, disclosed): H = ceil(86400 / tf_seconds) per base
# (m15->96, m30->48, h4->6); mixed-TF bases disclosed in the prereg.
def h_bars(tf: str) -> int:
    import math
    return int(math.ceil(86400.0 / cc.DUR[tf]))


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def tb_label(own, i, side, pt_k, sl_k, atr_i, hb):
    """Triple-barrier label per prereg semantics. Returns (label, entry_px, entry_ts)."""
    assert own["ts"][i] >= 0 and i + 1 < own["n"], "entry bar missing"
    entry = float(own["o"][i + 1])
    entry_ts = int(own["ts"][i + 1])
    pt = entry + side * pt_k * atr_i
    sl = entry - side * sl_k * atr_i
    j_end = min(i + hb, own["n"] - 1)
    for j in range(i + 1, j_end + 1):
        hi, lo = float(own["h"][j]), float(own["l"][j])
        if side > 0:
            hit_pt, hit_sl = hi >= pt, lo <= sl
        else:
            hit_pt, hit_sl = lo <= pt, hi >= sl
        if hit_sl:            # same-bar-both => SL first (conservative, pinned)
            return 0.0, entry, entry_ts
        if hit_pt:
            return 1.0, entry, entry_ts
    # horizontal barrier (truncated paths use last available close, disclosed)
    return (1.0 if float(own["c"][j_end]) - entry > 0 else 0.0), entry, entry_ts


def features(own, d1, i, side):
    """f1..f5 at the signal bar C1 index i (the signal bar IS the completed bar)."""
    ind = own["_ind"]
    atr14 = float(ind["atr"][i])
    atr100_a = vg.prim.atr(own["h"], own["l"], own["c"], 100)
    atr100 = float(atr100_a[i]) if atr100_a is not None and np.isfinite(atr100_a[i]) and atr100_a[i] > 0 else atr14
    f2 = atr14 / atr100 if atr100 > 0 and np.isfinite(atr14) else 1.0
    rsi = vg.prim.rsi(own["c"], 14)
    rv = float(rsi[i]) if np.isfinite(rsi[i]) else 50.0
    if side > 0:
        f3 = float(np.clip((rv - 30.0) / 20.0, 0, 3)) / 3.0
    else:
        f3 = float(np.clip((70.0 - rv) / 20.0, 0, 3)) / 3.0
    # d1 features at the ENTRY instant (C2)
    entry_ts = int(own["ts"][i + 1])
    f4, f5 = 0.0, 0.0
    if d1 is not None and d1["n"] >= 25:
        j = cc.fidx(d1["ts"], entry_ts, D1)
        ema20 = cc.ema(d1["c"], 20)
        if j >= 0 and np.isfinite(ema20[j]):
            f4 = 1.0 if d1["c"][j] > ema20[j] else -1.0
            if j >= 5:
                f5 = np.sign(float(d1["c"][j]) - float(d1["c"][j - 5])) * side
    return [float(side), f2, f3, f4, f5]


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    N = prereg["n_declared"]
    assert N == 18, "prereg N drift"
    log("prereg sha16 %s verified; N declared %d" % (psha, N))

    # tag-collision proof: TL1/TL2/TL3 must be NEW vs every committed prereg
    import glob as _g
    prior_tags = set()
    for f in _g.glob(str(ROOT / "docs" / "preregistration" / "*.json")) + \
             _g.glob(str(ROOT / "data" / "preregistration" / "*.json")):
        if pathlib.Path(f).resolve() == PREREG.resolve():
            continue
        try:
            d = json.loads(pathlib.Path(f).read_text())
        except Exception:
            continue
        st = set()

        def _walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k == "tag" and isinstance(v, str):
                        st.add(v)
                    _walk(v)
            elif isinstance(o, list):
                for x in o:
                    _walk(x)
        _walk(d)
        prior_tags |= st
    my_tags = {b["tag"] for b in prereg["grid"]["barrier_configs"]}
    collide = my_tags & prior_tags
    assert not collide, "tag collision with prior preregs: %s" % collide
    log("tag-collision proof OK (%s new vs %d prior tags)" % (sorted(my_tags), len(prior_tags)))

    # gates identity vs the frozen gate set (R10)
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    ce = vb.CostEngine()

    # ---- series ------------------------------------------------------------------
    need = {}
    for sid in prereg["bases_registry"]:
        sc = ab1.SCENS[sid]
        need.setdefault(sc["symbol"], set()).add(sc["tf"])
        need[sc["symbol"]].add("d1")
    S = {}
    for sym in sorted(need):
        for tf in sorted(need[sym]):
            s = vb.load_series(sym, tf)
            if s is None:
                continue
            s["_ind"] = vb.indicators(s)
            S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    # ---- grid (mechanical, prereg order) -----------------------------------------
    variants = []
    for sid in prereg["bases_registry"]:
        for b in prereg["grid"]["barrier_configs"]:
            variants.append({"id": "AG-%s-%s" % (b["tag"], sid), "sid": sid,
                             "tag": b["tag"], "pt_k": b["pt_atr"], "sl_k": b["sl_atr"]})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)

    # ---- per-base data (rows + TB labels + features, computed ONCE) ---------------
    bases = {}
    for sid in prereg["bases_registry"]:
        sc = ab1.SCENS[sid]
        assert sc["tf"] in cc.DUR, "unsupported tf %s" % sc["tf"]
        hb = h_bars(sc["tf"])
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        own = S.get("%s_%s" % (sc["symbol"], sc["tf"]))
        assert own is not None, "own %s series missing for %s" % (sc["tf"], sc["symbol"])
        d1 = S.get("%s_d1" % sc["symbol"])
        recs = []
        for r in rows_all:
            i = int(np.searchsorted(own["ts"], r[0]))
            assert own["ts"][i] == r[0], "exact-stamp match failed for %s" % sid
            side = 1 if r[1] == 1 else -1
            atr_i = float(own["_ind"]["atr"][i])
            lbls = {}
            for b in prereg["grid"]["barrier_configs"]:
                lbls[b["tag"]] = tb_label(own, i, side, b["pt_atr"], b["sl_atr"], atr_i, hb)[0]
            feats = features(own, d1, i, side)
            recs.append({"bar_i": i, "ts": int(r[0]), "side": side,
                         "pnl": float(r[7]), "oos": int(r[13]),
                         "row": r, "labels": lbls, "X": feats})
        bases[sid] = {"symbol": sc["symbol"], "recs": recs, "tf": sc["tf"], "hb": hb,
                      "bias_corrected": bias_corrected}
        n_is = sum(1 for x in recs if x["oos"] == 0)
        log("base %s %s %s H=%d rows=%d (is=%d oos=%d) bias_corrected=%s" %
            (sid, sc["symbol"], sc["tf"], hb, len(recs), n_is, len(recs) - n_is, bias_corrected))

    # ---- per-variant evaluation ---------------------------------------------------
    results, near_miss, survivors = [], [], []
    for v in variants:
        b = bases[v["sid"]]
        recs = b["recs"]
        is_recs = [x for x in recs if x["oos"] == 0]
        oos_recs = [x for x in recs if x["oos"] == 1]
        base_m = mm([x["row"] for x in oos_recs])
        y_is = np.array([1.0 if x["labels"][v["tag"]] > 0 else 0.0 for x in is_recs])
        X_is = np.array([x["X"] for x in is_recs], dtype=np.float64)
        bars_is = np.array([x["bar_i"] for x in is_recs])
        # theta selection: purged 5-fold CV over IS rows (embargo 64 BASE BARS)
        fold_bounds = [int(k * len(is_recs) / FOLDS) for k in range(FOLDS + 1)]
        pat = []
        for theta in THETA_GRID:
            exps = []
            for kf in range(FOLDS):
                a, e = fold_bounds[kf], fold_bounds[kf + 1]
                va = list(range(a, e))
                if not va:
                    continue
                lo_bar, hi_bar = bars_is[a] - PURGE, bars_is[e - 1] + PURGE
                tr = [t for t in range(len(is_recs))
                      if not (a <= t < e) and not (lo_bar <= bars_is[t] <= hi_bar)]
                if len(tr) < 50 or int(y_is[tr].sum()) < 5 or int(len(tr) - y_is[tr].sum()) < 5:
                    continue
                mu, sd = X_is[tr].mean(0), np.where(X_is[tr].std(0) > 1e-9, X_is[tr].std(0), 1.0)
                w = vg.logistic_fit((X_is[tr] - mu) / sd, y_is[tr])
                pv = 1 / (1 + np.exp(-np.clip(((X_is[va] - mu) / sd) @ w, -30, 30)))
                kept = [is_recs[k2] for k2, k3 in enumerate(va) if pv[k3 - va[0]] >= theta]
                exps.append(float(np.mean([x["pnl"] for x in kept])) if kept else 0.0)
            pat.append((theta, float(np.mean(exps)) if exps else -9.0))
        theta = max(pat, key=lambda t: (t[1], -t[0]))[0]
        # final fit on ALL IS rows
        mu, sd = X_is.mean(0), np.where(X_is.std(0) > 1e-9, X_is.std(0), 1.0)
        w = vg.logistic_fit((X_is - mu) / sd, y_is)
        X_oos = np.array([x["X"] for x in oos_recs], dtype=np.float64)
        p_oos = 1 / (1 + np.exp(-np.clip(((X_oos - mu) / sd) @ w, -30, 30)))
        kept = [x for x, p in zip(oos_recs, p_oos) if p >= theta]
        f = mm([x["row"] for x in kept])
        legs = {"base_oos": base_m, "filt_oos": f,
                "theta_selected": theta, "theta_cv": pat,
                "n_is_train": len(is_recs), "n_oos": len(oos_recs)}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(x["row"], ce, 2.0) for x in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(oos_recs))
            fake_ids = set(int(i2) for i2 in m[:len(kept)])
            sh = [x["row"] for i2, x in enumerate(oos_recs) if i2 in fake_ids]
            shuf = mm(sh)
            pnl = np.array([x["pnl"] for x in kept], dtype=np.float64)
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
               "verdict": "PASS_pending_BH" if not fails else "FAIL",
               "model": {"theta": theta, "w": [float(x) for x in w],
                         "mu": [float(x) for x in mu], "sd": [float(x) for x in sd],
                         "symbol": b["symbol"], "tf": b["tf"], "H": b["hb"],
                         "pt_k": v["pt_k"], "sl_k": v["sl_k"],
                         "feature_order": ["f1_side", "f2_atr14_100", "f3_rsi_side_aware",
                                           "f4_d1_ema20_bias_at_entry", "f5_d1_slope5_x_side"]}}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": v["id"], "fails": fails})
        log("%s theta=%.2f filt n=%s pf=%s -> %s" %
            (v["id"], theta, f.get("n"), f.get("pf"), rec["verdict"]))

    # ---- BH-FDR over ALL N --------------------------------------------------------
    pvals = [r["legs"]["p_t"] if r["verdict"] == "PASS_pending_BH" else 1.0 for r in results]
    order = sorted(range(len(pvals)), key=lambda i2: pvals[i2])
    kmax = -1
    for rank, i2 in enumerate(order, start=1):
        if pvals[i2] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i2 in enumerate(order, start=1):
            if rank <= kmax:
                reject[i2] = True
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")
    models = {r["id"]: r["model"] for r in results if r["verdict"] == "PASS_BH_FDR"}

    out = {
        "schema": "v321-LB1-metalabel",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v321_lb1_metalabel_prereg.json",
        "prereg_commit": "472a965",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar features + C2 d1-at-entry bias; TB labels train-only; purged CV embargo 64 base bars inside 5 folds; forward keep-rule = features+model only; amendment 1 pre-run applied (mixed-TF bases, H=ceil(86400/tf))",
        "amendment_1": prereg.get("amendment_1_pre_run"),
        "bases_substitution_disclosure": prereg["r13_note"],
        "survivors": survivors,
        "models": models,
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track AG staging SEPARATE commit only (mechanical order, UNBOUND, honest zero allowed)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:12]))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
