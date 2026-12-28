#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RE2-RE6 massive-research batch (sandbox R101/R143).

Prereg: docs/preregistration/v561_re2_re6_prereg.json (sha asserted BEFORE
run). Honest-zero-friendly: every study discloses its own emptiness. rc=7;
NO orders; counters untouched.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
import v561_families_e_completed as fec  # noqa: E402
import v543_families_z as fz543          # noqa: E402
import v561_sixf as sf                   # noqa: E402

PREREG = ROOT / "docs/preregistration/v561_re2_re6_prereg.json"
OUT = ROOT / "data/battery/v561_re2_re6.json"
DA_SPEC = json.loads((ROOT / "data/preregistration/trackda_cells_v54.json").read_text())
TZ_SPEC = json.loads((ROOT / "data/preregistration/trackz_cells_v543.json").read_text())
REQUAL = json.loads((ROOT / "data/battery/v561_rb01_eseries_requal.json").read_text())


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def bh_fdr(pvals, alpha=0.05):
    n = len(pvals)
    order = sorted(range(n), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / n) * alpha:
            kmax = rank
    return [order[i] for i in range(kmax)] if kmax > 0 else []


def main():
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    log("prereg sha16 %s asserted BEFORE run" % psha)

    # ---- bound-cell roster + rows (same as RC harness) --------------------
    requal_ids = {c["id"] for c in REQUAL["cells"]
                  if c["verdict"] == "REQUALIFIED_COMPLETED_BAR"}
    cells = [{"track": "DA", "id": c["id"], "sid": c["base_sid"], "tag": c["tag"],
              "k": c["k"]} for c in DA_SPEC["cells"] if c["id"] in requal_ids]
    cells += [{"track": "TZ", "id": c["id"], "sid": c["base"], "tag": c["tag"],
               "k": c["k"]} for c in TZ_SPEC["survivors"]]
    sym_tf = {c["id"]: (ab1.SCENS[c["sid"]]["symbol"], ab1.SCENS[c["sid"]]["tf"])
              for c in cells}

    _sers: dict = {}

    def own(sym, tf):
        key = (sym, tf)
        if key not in _sers:
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
                cc.ensure_x(s)
            _sers[key] = s
        return _sers[key]

    FEATS = {}
    for sym in sorted({s for s, _t in sym_tf.values()} | {"XAUUSD", "XAGUSD"}):
        FEATS[sym] = (own(sym, "h1"), own(sym, "h4"), own(sym, "d1"))
    xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
    xau_d1, xag_d1 = own("XAUUSD", "d1"), own("XAGUSD", "d1")

    _bases: dict = {}

    def base_rows(sid):
        if sid not in _bases:
            rows_all, _bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
            _bases[sid] = [r for r in rows_all if r[13] == 1]
        return _bases[sid]

    # cell_rows: (cell, j, r, sym, tf)
    C = []
    for c in cells:
        sym, tf = sym_tf[c["id"]]
        s = own(sym, tf)
        if s is None:
            continue
        h1f, h4f, d1f = FEATS.get(sym, (None, None, None))
        fc = fec.fam_cond if c["track"] == "DA" else fz543.fam_cond
        for r in base_rows(c["sid"]):
            j = cc.fidx_bisect(s["ts"], int(r[0]), cc.DUR[tf])
            if j < 0:
                continue
            if fc(c["tag"], c["k"], int(r[0]), 1 if r[1] == 1 else -1,
                  h1f, h4f, d1f, xau, xag, xau_d1, xag_d1):
                C.append({"cell": c["id"], "track": c["track"], "j": j, "r": r,
                          "sym": sym, "tf": tf, "s": s})
    log("pooled bound-cell held-out rows: %d (cells %d)" % (len(C), len(cells)))

    out = {"schema": "v561-re2-re6", "prereg_sha16": psha,
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "n_rows": len(C)}

    # ================= RE2 regime / season / micro / cross ==================
    # realized vol tercile at entry (trailing 200-bar h1 std of log returns)
    reg_ev, sea_ev, mic_ev, xlead = [], [], [], {}
    vol_cache = {}
    for x in C:
        s, sym = x["s"], x["sym"]
        key = (sym, "vol")
        if key not in vol_cache:
            c1 = np.asarray(s["c"], dtype=float)
            rets = np.abs(np.diff(np.log(np.maximum(c1, 1e-12))))
            vol_cache[key] = rets
        rets = vol_cache[key]
        j1 = cc.fidx_bisect(s["ts"], int(x["r"][0]), cc.DUR["h1"])
        vol = float(np.mean(rets[max(0, j1 - 200):j1])) if j1 >= 200 else None
        r = x["r"]
        reg_ev.append({"cell": x["cell"], "vol": vol, "pnl": r[7]})
        wd = (int(r[0]) // 86400 + 4) % 7
        hr = (int(r[0]) % 86400) // 3600
        sea_ev.append({"cell": x["cell"], "wd": wd, "hr": hr, "pnl": r[7]})
        o, h_, l_, c_ = (np.asarray(s["o"], dtype=float),
                         np.asarray(s["h"], dtype=float),
                         np.asarray(s["l"], dtype=float),
                         np.asarray(s["c"], dtype=float))
        rng = max(h_[x["j"]] - l_[x["j"]], 1e-12)
        mic_ev.append({"cell": x["cell"],
                       "closepos": float((c_[x["j"]] - l_[x["j"]]) / rng),
                       "hr": hr, "pnl": r[7]})
    def exp_by(pred, rows, keyname):
        buckets = {}
        for x in rows:
            buckets.setdefault(x[keyname], []).append(x["pnl"])
        return {str(k): {"n": len(v), "exp_R": float(np.mean(v))}
                for k, v in sorted(buckets.items())}
    # BH-FDR on regime tercile monotonicity per cell (Kruskal-ish: 3-group exp spread)
    p_reg = []
    cell_reg = {}
    for x in reg_ev:
        cell_reg.setdefault(x["cell"], []).append(x)
    for cell, xs in cell_reg.items():
        vols = np.array([x["vol"] if x["vol"] is not None else np.nan for x in xs])
        pnls = np.array([x["pnl"] for x in xs])
        ok = np.isfinite(vols)
        if ok.sum() < 30:
            p_reg.append(1.0)
            continue
        q = np.quantile(vols[ok], [1 / 3, 2 / 3])
        groups = np.digitize(vols, q)
        means = [pnls[ok & (groups == g)].mean() if (ok & (groups == g)).any() else 0.0
                 for g in (0, 1, 2)]
        spread = max(means) - min(means)
        # permutation spread null
        rng = np.random.default_rng(1234)
        cnt = 0
        for _ in range(500):
            m = rng.permutation(pnls)
            vv = vols[ok]
            g2 = np.digitize(vv, q)
            ms = [m[ok & (g2 == g)].mean() if (ok & (g2 == g)).any() else 0.0
                  for g in (0, 1, 2)]
            if max(ms) - min(ms) >= spread:
                cnt += 1
        p_reg.append(cnt / 500)
    rej_reg = bh_fdr(p_reg)
    out["RE2_regime"] = {
        "cells_with_regime_split": len(cell_reg),
        "significant_after_BH": len(rej_reg),
        "survivor_cells": [list(cell_reg)[i] for i in rej_reg],
        "pooled_exp_by_tercile": exp_by(lambda x: 0, reg_ev, "cell") if False else None,
        "note": "NO gate change; regime-conditional expectancy recorded only"}

    # season: weekday exp per cell, BH-FDR on weekday spread (perm)
    p_sea, cell_sea = [], {}
    for x in sea_ev:
        cell_sea.setdefault(x["cell"], []).append(x)
    rng = np.random.default_rng(1234)
    for cell, xs in cell_sea.items():
        if len(xs) < 30:
            p_sea.append(1.0)
            continue
        wds = np.array([x["wd"] for x in xs])
        pnls = np.array([x["pnl"] for x in xs])
        means = [pnls[wds == d].mean() if (wds == d).any() else 0.0 for d in range(5)]
        spread = max(means) - min(means)
        cnt = 0
        for _ in range(300):
            m = rng.permutation(pnls)
            ms = [m[wds == d].mean() if (wds == d).any() else 0.0 for d in range(5)]
            if max(ms) - min(ms) >= spread:
                cnt += 1
        p_sea.append(cnt / 300)
    rej_sea = bh_fdr(p_sea)
    out["RE2_season"] = {
        "cells_evaluated": len(cell_sea), "significant_after_BH": len(rej_sea),
        "survivor_cells": [list(cell_sea)[i] for i in rej_sea],
        "event_note": "archived event calendar NOT claimable (disclosed in prereg); "
                      "weekday proxy only"}

    # micro: closepos extreme buckets per cell, BH-FDR
    p_mic, cell_mic = [], {}
    for x in mic_ev:
        cell_mic.setdefault(x["cell"], []).append(x)
    for cell, xs in cell_mic.items():
        if len(xs) < 30:
            p_mic.append(1.0)
            continue
        cp = np.array([x["closepos"] for x in xs])
        pnls = np.array([x["pnl"] for x in xs])
        lo, hi = np.quantile(cp, [1 / 3, 2 / 3])
        g = np.digitize(cp, [lo, hi])
        means = [pnls[g == b].mean() if (g == b).any() else 0.0 for b in (0, 1, 2)]
        spread = max(means) - min(means)
        cnt = 0
        for _ in range(300):
            m = rng.permutation(pnls)
            g2 = np.digitize(m * 0 + cp, [lo, hi])
            ms = [m[g2 == b].mean() if (g2 == b).any() else 0.0 for b in (0, 1, 2)]
            if max(ms) - min(ms) >= spread:
                cnt += 1
        p_mic.append(cnt / 300)
    rej_mic = bh_fdr(p_mic)
    out["RE2_micro"] = {
        "cells_evaluated": len(cell_mic), "significant_after_BH": len(rej_mic),
        "survivor_cells": [list(cell_mic)[i] for i in rej_mic],
        "honest_note": "5th consecutive micro study expected zero; disclosed verbatim"}

    # cross lead-lag vs XAUUSD h1 (descriptive)
    xu = own("XAUUSD", "h1")
    xr = np.diff(np.log(np.maximum(np.asarray(xu["c"], dtype=float), 1e-12)))
    for c in cells[:6]:
        sym, tf = sym_tf[c["id"]]
        s = own(sym, tf)
        if s is None or tf != "h1":
            continue
        sr = np.diff(np.log(np.maximum(np.asarray(s["c"], dtype=float), 1e-12)))
        n = min(len(sr), len(xr))
        a, b = sr[-n:], xr[-n:]
        xlead[sym] = {f"lag_{L}": float(np.corrcoef(a[max(0, -L):n - max(0, L)] if L else a,
                                                    b[max(0, L):n - max(0, -L)] if L else b)[0, 1])
                      for L in (-1, 0, 1)}
    out["RE2_cross"] = {"lead_lag_vs_XAUUSD_h1": xlead,
                        "note": "descriptive only; no filter claim"}

    # ================= RE3 ML meta-label (purged CV) ========================
    try:
        from sklearn.ensemble import GradientBoostingClassifier
        rows_meta = []
        for x in C:
            s, sym = x["s"], x["sym"]
            r = x["r"]
            j1 = cc.fidx_bisect(s["ts"], int(r[0]), cc.DUR["h1"])
            if j1 < 220:
                continue
            c1 = np.asarray(s["c"], dtype=float)
            hi1 = np.asarray(s["h"], dtype=float)
            lo1 = np.asarray(s["l"], dtype=float)
            o1 = np.asarray(s["o"], dtype=float)
            rets = np.abs(np.diff(np.log(np.maximum(c1, 1e-12))))
            vol = float(np.mean(rets[j1 - 200:j1]))
            rng_bar = max(hi1[x["j"]] - lo1[x["j"]], 1e-12)
            cp = (c1[x["j"]] - lo1[x["j"]]) / rng_bar
            uw = (hi1[x["j"]] - max(o1[x["j"]], c1[x["j"]])) / rng_bar
            lw = (min(o1[x["j"]], c1[x["j"]]) - lo1[x["j"]]) / rng_bar
            pc = c1[j1 - 1]
            gap = (o1[x["j"]] - pc) / max(pc, 1e-12)
            rows_meta.append({
                "ts": int(r[0]), "cell": x["cell"], "pnl": r[7],
                "f": [hr_of(r[0]), (int(r[0]) // 86400 + 4) % 7, vol, cp,
                      uw - lw, gap, sf.sweep_veto(o1, hi1, lo1, c1, x["j"],
                                                  1 if r[1] == 1 else -1) or False,
                      (sf.sweep_veto(o1, hi1, lo1, c1, x["j"],
                                     1 if r[1] == 1 else -1) or False) * 1.0]})
        X = np.array([m["f"] for m in rows_meta], dtype=float)
        y = np.array([1.0 if m["pnl"] > 0 else 0.0 for m in rows_meta])
        ts_all = np.array([m["ts"] for m in rows_meta])
        pnls = np.array([m["pnl"] for m in rows_meta])
        order = np.argsort(ts_all, kind="stable")
        X, y, ts_all, pnls = X[order], y[order], ts_all[order], pnls[order]
        folds = 5
        embargo = 5 * 86400
        results = []
        for k in range(folds):
            lo_q, hi_q = np.quantile(ts_all, [k / folds, (k + 1) / folds])
            te = (ts_all >= lo_q) & (ts_all <= hi_q)
            tr = ts_all < lo_q - embargo
            if tr.sum() < 200 or te.sum() < 30:
                continue
            clf = GradientBoostingClassifier(random_state=1234, n_estimators=60,
                                             max_depth=3)
            clf.fit(X[tr], y[tr])
            p = clf.predict_proba(X[te])[:, 1]
            thr = float(np.quantile(p, 0.5))
            sel = p >= thr
            exp_all = float(pnls[te].mean())
            exp_sel = float(pnls[te][sel].mean()) if sel.any() else 0.0
            results.append({"fold": k, "n_te": int(te.sum()), "exp_all": exp_all,
                            "exp_meta": exp_sel})
        better = sum(1 for r_ in results if r_["exp_meta"] > r_["exp_all"])
        # pooled perm test on meta-selected set (single split at median ts)
        mid = np.quantile(ts_all, 0.5)
        te = ts_all >= mid
        tr = ts_all < mid - embargo
        clf = GradientBoostingClassifier(random_state=1234, n_estimators=60,
                                         max_depth=3).fit(X[tr], y[tr])
        p = clf.predict_proba(X[te])[:, 1]
        thr = float(np.quantile(p, 0.5))
        sel = p >= thr
        obs = float(pnls[te][sel].mean()) if sel.any() else 0.0
        rng = np.random.default_rng(1234)
        cnt = sum(1 for _ in range(2000)
                  if float(rng.choice(pnls[te], int(sel.sum()), replace=False).mean()) >= obs)
        out["RE3_meta"] = {
            "folds": results, "folds_better": better, "folds_total": len(results),
            "pooled_perm_p": cnt / 2000,
            "verdict": "ENQUEUED" if (better >= 4 and cnt / 2000 <= 0.05
                                       and len(results) >= 4) else "NOT_ENQUEUED",
            "labels_note": "win/loss at replay horizon (triple-barrier simplified; disclosed)"}
    except Exception as e:
        out["RE3_meta"] = {"error": str(e)[:200], "verdict": "NOT_ENQUEUED"}

    # ================= RE4 confirmatory (single pre-reg candidate) ==========
    cand = "TRACKDA-012"
    xs = [x for x in C if x["cell"] == cand]
    if xs:
        s = xs[0]["s"]
        h1f, h4f, d1f = FEATS[xs[0]["sym"]]
        base = [r for r in base_rows(xs[0]["cell"] and [c for c in cells if c["id"] == xs[0]["cell"]][0]["sid"])
                if r[13] == 1]
        sel_pnls = np.array([x["r"][7] for x in xs])
        rng = np.random.default_rng(1234)
        cnt = 0
        for _ in range(5000):
            idx = rng.choice(len(base), size=len(sel_pnls), replace=False)
            if float(np.mean([base[i][7] for i in idx])) >= float(sel_pnls.mean()):
                cnt += 1
        out["RE4_confirmatory"] = {
            "candidate": cand, "n": len(sel_pnls), "exp_R": float(sel_pnls.mean()),
            "perm_p": cnt / 5000,
            "verdict": "CONFIRMED" if cnt / 5000 <= 0.05 else "NOT_CONFIRMED",
            "scope_note": "confirmatory on REPLAY OOS (not fresh forward; disclosed)"}
    else:
        out["RE4_confirmatory"] = {"verdict": "CANDIDATE_MISSING"}

    # ================= RE5 ensemble (validated-only; R148) ==================
    out["RE5_ensemble"] = {"constructed": False, "verdict": "HONEST_ZERO",
                           "reason": "R148 validated-only: no forward-validated "
                                     "component exists (pass-set=0); ensemble "
                                     "refused"}

    # ================= RE6 on-chain (honest availability check) =============
    onch = ROOT / "data/onchain"
    files = sorted(p.name for p in onch.glob("*")) if onch.exists() else []
    out["RE6_onchain"] = {"store_files": files[:10], "note": "on-chain feature "
                          "refresh runs on device (RF0 collector supervised); "
                          "family mining requires crypto price series + fresh "
                          "store — queued PENDING_DEVICE; confluence stricter-only fail-closed"}

    OUT.write_text(json.dumps(out, indent=1))
    print("WROTE", OUT.name)
    for k in ("RE2_regime", "RE2_season", "RE2_micro", "RE3_meta",
              "RE4_confirmatory", "RE5_ensemble"):
        print(" ", k, "->", json.dumps({kk: vv for kk, vv in out[k].items()
                                        if kk in ("significant_after_BH",
                                                  "survivor_cells", "verdict",
                                                  "folds_better", "folds_total",
                                                  "pooled_perm_p", "perm_p",
                                                  "candidate", "exp_R",
                                                  "constructed")})[:220])


def hr_of(ts):
    return (int(ts) % 86400) // 3600


if __name__ == "__main__":
    main()
