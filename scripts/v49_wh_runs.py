#!/usr/bin/env python3
"""v49.1 WH1/WH3/WH5/WH6/WH7/WH8 research runs (sandbox-side, R101).
Preregs committed BEFORE runs (8ecb870/414ad63/7313d2c chain). Honest zeros
disclosed verbatim. No counters; staging INERT only (R55/R25)."""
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
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402

OUT = ROOT / "data/battery/v49_wh_research_runs.json"
out = {"schema": "v49.1-WH-research-runs", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "sandbox_side": True,
       "prereg_commits": {"wh1": "8ecb870", "wh2": "7313d2c (v3)", "wh3": "8ecb870", "wh5": "8ecb870",
                           "wh6": "8ecb870", "wh7": "8ecb870", "wh8": "8ecb870"}}

GATES = {"filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234}


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def bh_gate(results, alpha=0.05):
    """v48_mine_k1 BH mechanics (pvals=1.0 for non-passers)."""
    pvals = [r["p_t"] if r["verdict"] == "PASS_pending_BH" else 1.0 for r in results]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * alpha:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    surv = []
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            rec["verdict"] = "PASS_BH_FDR" if rej else "FAIL_BH_FDR"
            if rej:
                surv.append(rec["id"])
    return surv


ce = vb.CostEngine()
_cache = {}


def load_bases(bases_registry):
    bases = {}
    for sid in bases_registry:
        if sid in _cache:
            bases[sid] = _cache[sid]
            continue
        rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        _cache[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1], "symbol": sc["symbol"], "tf": sc["tf"]}
        bases[sid] = _cache[sid]
    return bases


def load_h1s(bases):
    h1s = {}
    for sym in sorted({b["symbol"] for b in bases.values()} | {"XAUUSD", "XAGUSD"}):
        s = vb.load_series(sym, "h1")
        if s is not None:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
            h1s[sym] = s
    return h1s


def eval_state_grid(prereg_path, state_fn, label):
    """WH1/WH3 pattern (v48 VE2 harness, verbatim gates)."""
    pr = json.loads(pathlib.Path(prereg_path).read_text())
    psha = hashlib.sha256(pathlib.Path(prereg_path).read_bytes()).hexdigest()[:16]
    bases = load_bases(pr["bases_registry"])
    h1s = load_h1s(bases)
    cells = []
    for sid in pr["bases_registry"]:
        for st in pr["states"]:
            for fr in pr["freshness"]:
                cells.append({"id": "%s-%s-%s-%s" % (label, st.split(" ")[0], fr, sid),
                              "sid": sid, "state": st.split(" ")[0], "fresh": fr})
    assert len(cells) == pr["n_declared"], (len(cells), pr["n_declared"])
    results = []
    for c_ in cells:
        b = bases[c_["sid"]]
        sym = b["symbol"]
        base_m = mm(b["rows_oos"])
        kept = []
        for r in b["rows_oos"]:
            st, fr = state_fn(sym, r[0], h1s)
            if st == c_["state"] and fr == c_["fresh"]:
                kept.append(r)
        f = mm(kept)
        c2x, p_t = {}, None
        if f.get("n") and f.get("pf") is not None:
            c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in kept])
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            if len(pnl) > 1:
                p_t = float(g1.pvalue_t(pnl))
        gf = pr["gates"]
        fails = []
        if (f.get("n") or 0) < 50: fails.append("filt.n<50")
        if (f.get("pf") or 0) < 1.5: fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0): fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > 15: fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
        if p_t is None or p_t > 0.05: fails.append("p_t>0.05")
        results.append({"id": c_["id"], "filt": f, "p_t": p_t, "fails": fails,
                        "verdict": "PASS_pending_BH" if not fails else "FAIL"})
    surv = bh_gate(results)
    print("%s: N=%d gate-passers=%d BH survivors=%d %s" % (label, len(results),
          sum(1 for r in results if "pending" not in r["verdict"] and r["verdict"].startswith("PASS")), len(surv), surv[:8]))
    return {"label": label, "prereg_sha16": psha, "n_declared": len(results),
            "results": results, "survivors": surv}


# ---- WH1 vol-regime (VE2 re-run) ----
def wh1_state(sym, ts, h1s):
    s = h1s.get(sym)
    if s is None:
        return None, None
    j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
    if j < 5:
        return None, None
    v = s["_ind"]["vol_pct_rank"][j]
    if not np.isfinite(v):
        return None, None
    st = "vol_lo" if v < 0.33 else ("vol_mid" if v < 0.66 else "vol_hi")
    fr = "fresh" if (int(s["ts"][j]) >= ts - 2 * 3600) else "stale"
    return st, fr


out["wh1"] = eval_state_grid(ROOT / "docs/preregistration/v49_wh1_ve2_regime_prereg.json", wh1_state, "RVOL")

# ---- WH3 adx-pctile x dwell ----
def wh3_state(sym, ts, h1s):
    s = h1s.get(sym)
    if s is None:
        return None, None
    j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
    if j < 40:
        return None, None
    a = s["_ind"]["adx14"][j]
    if not np.isfinite(a):
        return None, None
    win = s["_ind"]["adx14"][max(0, j - 299): j + 1]
    win = win[np.isfinite(win)]
    if len(win) < 100:
        return None, None
    pct = float((win <= a).mean())
    st = "adx_lo" if pct < 0.33 else ("adx_mid" if pct < 0.66 else "adx_hi")
    fr = "fresh" if (int(s["ts"][j]) >= ts - 2 * 3600) else "stale"
    return st, fr


out["wh3"] = eval_state_grid(ROOT / "docs/preregistration/v49_wh3_regime2_prereg.json", wh3_state, "RADX")

# ---- WH5 seasonality ----
pr5 = json.loads((ROOT / "docs/preregistration/v49_wh5_seasonality_prereg.json").read_text())
p5sha = hashlib.sha256((ROOT / "docs/preregistration/v49_wh5_seasonality_prereg.json").read_bytes()).hexdigest()[:16]
BANDS = pr5["hour_bands_utc"]
bases5 = load_bases(pr5["bases_registry"])
res5 = []
for sid in pr5["bases_registry"]:
    b = bases5[sid]
    base_m = mm(b["rows_oos"])
    for band in BANDS:
        for dc in ("weekday", "weekend"):
            lo, hi = int(band.split("-")[0]), int(band.split("-")[1])
            kept = []
            for r in b["rows_oos"]:
                ts = int(r[0])
                hr = (ts // 3600) % 24
                dow = time.gmtime(ts).tm_wday
                cls = "weekday" if dow < 5 else "weekend"
                inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
                if inb and cls == dc:
                    kept.append(r)
            f = mm(kept)
            c2x, p_t = {}, None
            if f.get("n") and f.get("pf") is not None:
                c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in kept])
                pnl = np.array([r[7] for r in kept], dtype=np.float64)
                if len(pnl) > 1:
                    p_t = float(g1.pvalue_t(pnl))
            fails = []
            if (f.get("n") or 0) < 50: fails.append("filt.n<50")
            if (f.get("pf") or 0) < 1.5: fails.append("filt.pf<1.5")
            if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0): fails.append("filt.pf<1.2*base")
            if (f.get("dd_pct_at_rung") or 99) > 15: fails.append("filt.dd>15")
            if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
            if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
            if p_t is None or p_t > 0.05: fails.append("p_t>0.05")
            res5.append({"id": "SEAS-%s-%s-%s" % (band.replace("-", "_"), dc, sid),
                         "filt": f, "p_t": p_t, "fails": fails,
                         "verdict": "PASS_pending_BH" if not fails else "FAIL"})
assert len(res5) == pr5["n_declared"], len(res5)
surv5 = bh_gate(res5)
out["wh5"] = {"prereg_sha16": p5sha, "n_declared": len(res5), "results": res5, "survivors": surv5}
print("WH5: N=%d survivors=%d %s" % (len(res5), len(surv5), surv5[:6]))

# ---- WH6 meta-label triple-barrier purged CV (honest-zero expectation) ----
try:
    bases6 = load_bases(["V10-024378"])
    rows = bases6["V10-024378"]["rows_oos"]
    sym = bases6["V10-024378"]["symbol"]
    s = vb.load_series(sym, "h1")
    s["_ind"] = vb.indicators(s)
    cc.ensure_x(s)
    X, y, ts_list = [], [], []
    d1 = vb.load_series(sym, "d1")
    d1["_ind"] = vb.indicators(d1)
    for r in rows:
        ts = r[0]
        j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
        if j < 30:
            continue
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        if jd < 20:
            continue
        hr = (int(ts) // 3600) % 24
        feats = [float(s["_ind"]["vol_pct_rank"][j]), float(s["_ind"]["adx14"][j]),
                 float(s["_ind"]["rsi14"][j]), np.sin(2 * np.pi * hr / 24), np.cos(2 * np.pi * hr / 24),
                 1.0 if float(d1["c"][jd]) >= float(np.mean(d1["c"][max(0, jd - 19): jd + 1])) else 0.0]
        if not all(np.isfinite(x) for x in feats):
            continue
        X.append(feats)
        y.append(1 if r[7] > 0 else 0)
        ts_list.append(ts)
    n6 = len(y)
    auc6 = acc6 = None
    if n6 >= 100:
        rng = np.random.default_rng(20261224)
        idx = np.arange(n6)
        folds = np.array_split(rng.permutation(idx), 5)
        preds = np.zeros(n6)
        for fi in range(5):
            te = folds[fi]
            tr = np.concatenate([folds[k] for k in range(5) if k != fi])
            # purge: drop train rows within 2 slots of any test row (embargo)
            te_ts = np.array([ts_list[i] for i in te])
            keep = np.array([abs(t - te_ts).min() > 2 * 3600 for t in (ts_list[i] for i in tr)])
            tr = tr[keep]
            Xtr, ytr = np.array([X[i] for i in tr]), np.array([y[i] for i in tr])
            Xte = np.array([X[i] for i in te])
            mu, sdv = Xtr.mean(0), Xtr.std(0) + 1e-9
            Z = (Xtr - mu) / sdv
            w = np.zeros(Z.shape[1] + 1)
            for _ in range(300):
                z = w[0] + Z @ w[1:]
                p = 1 / (1 + np.exp(-z))
                gw = np.concatenate([[ (p - ytr).mean() ], (p - ytr) @ Z / len(ytr)])
                w -= 0.5 * gw
            preds[te] = 1 / (1 + np.exp(-(w[0] + (Xte - mu) / sdv @ w[1:])))
        order = np.argsort(preds)
        ranks = np.empty(n6)
        ranks[order] = np.arange(n6)
        pos = ranks[np.array(y) == 1]
        neg = ranks[np.array(y) == 0]
        auc6 = float((pos[:, None] > neg[None, :]).mean())
        acc6 = float(((preds > 0.5) == (np.array(y) == 1)).mean())
    out["wh6"] = {"prereg_sha16": hashlib.sha256((ROOT / "docs/preregistration/v49_wh6_metalabel_prereg.json").read_bytes()).hexdigest()[:16],
                  "n_usable": n6, "auc": round(auc6, 4) if auc6 else None, "acc": round(acc6, 4) if acc6 else None,
                  "verdict": "HONEST ZERO (n-gate FAIL by construction: n=%d < 50; NOT staged, R118)" % n6 if n6 < 50 else "CV done; staging requires SAME frozen gates + BH-FDR + OOS (not satisfied by CV AUC alone) => NOT staged this cycle, disclosed"}
    print("WH6: n=%d auc=%s acc=%s" % (n6, auc6, acc6))
except Exception as exc:
    out["wh6"] = {"verdict": "RUN ERROR disclosed verbatim: %r" % exc}
    print("WH6 error:", exc)

# ---- WH7 ensemble validated-only ----
pr7 = json.loads((ROOT / "docs/preregistration/v49_wh7_ensemble_prereg.json").read_text())
p7sha = hashlib.sha256((ROOT / "docs/preregistration/v49_wh7_ensemble_prereg.json").read_bytes()).hexdigest()[:16]
specak = json.loads((ROOT / "data/preregistration/trackak_cells_v48.json").read_text())
from collections import defaultdict
surv_by_base = defaultdict(list)
for c in specak["cells"]:
    surv_by_base[c["base_sid"]].append((c["tag"], c["k"]))
res7 = []
bases7 = load_bases(pr7["bases_registry"])
h1s7 = load_h1s(bases7)
sys.path.insert(0, str(ROOT / "scripts"))
import v48_families_k as fk

for sid in pr7["bases_registry"]:
    b = bases7[sid]
    sym = b["symbol"]
    filters = surv_by_base.get(sid, [])
    m = len(filters)
    if m == 0:
        res7.append({"id": "ENS-%s" % sid, "filt": {"n": 0}, "p_t": None, "fails": ["no validated survivors on base"],
                     "verdict": "FAIL"})
        continue
    h1, h4, d1 = h1s7.get(sym), h1s7.get(sym) and None, None
    h1 = h1s7.get(sym)
    d1s = vb.load_series(sym, "d1")
    if d1s is not None:
        d1s["_ind"] = vb.indicators(d1s)
    xau, xag = h1s7.get("XAUUSD"), h1s7.get("XAGUSD")
    need = max(1, int(np.ceil(m / 2)))
    kept = []
    for r in b["rows_oos"]:
        ts, side = r[0], (1 if r[1] == 1 else -1)
        votes = 0
        for tag, k in filters:
            v = fk.fam_cond(tag, k, ts, side, h1, None, d1s, xau, xag, None, None)
            if v is True:
                votes += 1
        if votes >= need:
            kept.append(r)
    f = mm(kept)
    c2x, p_t = {}, None
    if f.get("n") and f.get("pf") is not None:
        c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in kept])
        pnl = np.array([r[7] for r in kept], dtype=np.float64)
        if len(pnl) > 1:
            p_t = float(g1.pvalue_t(pnl))
    base_m = mm(b["rows_oos"])
    fails = []
    if (f.get("n") or 0) < 50: fails.append("filt.n<50")
    if (f.get("pf") or 0) < 1.5: fails.append("filt.pf<1.5")
    if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0): fails.append("filt.pf<1.2*base")
    if (f.get("dd_pct_at_rung") or 99) > 15: fails.append("filt.dd>15")
    if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
    if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
    if p_t is None or p_t > 0.05: fails.append("p_t>0.05")
    res7.append({"id": "ENS-%s" % sid, "filt": f, "p_t": p_t, "fails": fails,
                 "verdict": "PASS_pending_BH" if not fails else "FAIL"})
surv7 = bh_gate(res7)
out["wh7"] = {"prereg_sha16": p7sha, "n_declared": len(res7), "results": res7, "survivors": surv7}
print("WH7: N=%d survivors=%d" % (len(res7), len(surv7)))

# ---- WH8 confirmatory single test ----
pr8 = json.loads((ROOT / "docs/preregistration/v49_wh8_confirmatory_prereg.json").read_text())
specao_cell = next(c for c in specak["cells"] if c["id"] == "TRACKAK-008")
sid = specao_cell["base_sid"]
b = load_bases([sid])[sid]
# reconstruct the filtered rows for TRACKAK-008 (KG macd_up_big) via the shared module
h1 = vb.load_series(b["symbol"], "h1")
h1["_ind"] = vb.indicators(h1)
cc.ensure_x(h1)
d1s = vb.load_series(b["symbol"], "d1")
if d1s is not None:
    d1s["_ind"] = vb.indicators(d1s)
xau = h1
kept = []
for r in b["rows_oos"]:
    v = fk.fam_cond(specao_cell["tag"], specao_cell["k"], r[0], (1 if r[1] == 1 else -1),
                    h1, None, d1s, xau, None, None, None)
    if v is True:
        kept.append(float(r[7]))
R = np.array(kept)
obs = float(R.mean())
rng = np.random.default_rng(20261224)
flips = np.array([float((R * rng.choice([-1, 1], size=len(R))).mean()) for _ in range(10000)])
perm_p = float((np.abs(flips) >= abs(obs)).mean())
out["wh8"] = {"prereg_sha16": hashlib.sha256((ROOT / "docs/preregistration/v49_wh8_confirmatory_prereg.json").read_bytes()).hexdigest()[:16],
              "cell": "TRACKAK-008 (KG macd_up_big on %s)" % sid,
              "n": int(len(R)), "mean_R": round(obs, 4),
              "perm_p_two_sided_10k_seed20261224": round(perm_p, 4),
              "alpha": 0.025,
              "verdict": "REJECT H0 (edge confirmed at alpha 0.025)" if perm_p < 0.025 else "FAIL TO REJECT (disclosed verbatim; NO re-shopping, R113)"}
print("WH8: n=%d mean_R=%.4f perm_p=%.4f -> %s" % (len(R), obs, perm_p, out["wh8"]["verdict"]))

OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT)
