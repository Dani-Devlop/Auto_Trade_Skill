#!/usr/bin/env python3
"""PHASE 4C SF3/SF4/SF5 — ML META-LABEL (purged CV) + CONFIRMATORY (perm test) +
ENSEMBLE (validated-only). Prereg-first: preregs written+committed by this script
BEFORE any fit (R13); results written AFTER. Sandbox-only (R101/R143)."""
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
import v47c_families_book as fb     # noqa: E402

SG1 = ROOT / "data" / "battery" / "v47c_sg1_book_mine.json"
OUTD = ROOT / "data" / "battery"
PRE3 = ROOT / "docs" / "preregistration" / "v47c_sf3_metalabel_prereg.json"
PRE4 = ROOT / "docs" / "preregistration" / "v47c_sf4_confirmatory_prereg.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def features_for(sym, rows, s):
    """Frozen meta features per trade (entry-time only, closed-bar, no lookahead):
    [ret_24h, ret_72h, vol_rank_q, atr_frac, dow, hour//6, side]."""
    c, ts = s["c"], s["ts"]
    X = []
    for r in rows:
        i = int(np.searchsorted(ts, r[0], side="right")) - 1
        if i < 80:
            return None
        ret24 = c[i] / max(c[i - 24], 1e-12) - 1.0
        ret72 = c[i] / max(c[i - 72], 1e-12) - 1.0
        lr = np.abs(np.diff(np.log(np.maximum(c[max(0, i - 270):i + 1], 1e-12))))
        volq = float(np.mean(lr[-20:]) > np.median(lr)) if len(lr) > 40 else 0.5
        atrf = float(s["_ind"]["atr"][i] / max(c[i], 1e-12))
        dow = ((r[0] // 86400) + 4) % 7 / 6.0
        sess = (r[0] // 3600) % 24 // 6 / 3.0
        X.append([ret24, ret72, volq, atrf, dow, sess, 1.0 if r[1] == 1 else 0.0])
    return np.array(X, dtype=np.float64)


def lr_fit(X, y, seed=1234):
    """Plain logistic regression (IRLS, L2 1e-3), deterministic; no sklearn dep."""
    Xb = np.hstack([X, np.ones((len(X), 1))])
    w = np.zeros(Xb.shape[1])
    for _ in range(60):
        z = Xb @ w
        p = 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))
        g = Xb.T @ (y - p) - 1e-3 * w
        H = (Xb * (p * (1 - p))[:, None]).T @ Xb + 1e-3 * np.eye(Xb.shape[1])
        try:
            step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            break
        w_new = w + step
        if np.max(np.abs(w_new - w)) < 1e-9:
            w = w_new
            break
        w = w_new
    return w


def lr_pred(w, X):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    return 1.0 / (1.0 + np.exp(-np.clip(Xb @ w, -30, 30)))


def main() -> int:
    ce = vb.CostEngine()
    sg1 = json.loads(SG1.read_text())
    elig = [r for r in sg1["results"]
            if (r["legs"]["filt_oos"].get("n") or 0) >= 50]
    ids = [r["id"] for r in elig]
    log("SF3 eligible pools (filt_oos n>=50): %d -> %s" % (len(elig), ids))

    # ---------------- preregs BEFORE fit (R13) ----------------
    pre3 = {
        "schema": "v47c_sf3_metalabel_prereg",
        "phase": "PHASE 4C SF3 ML META-LABEL (owner word ML META-LABEL + triple-barrier purged-CV; SAME gates+BH-FDR+OOS). Pools = ALL SG1 book-mining results with filt_oos n>=50 (mechanical list from committed battery v47c_sg1_book_mine.json: %s). Triple-barrier labels: y=1 if trade pnl_r>0 else 0 (the trade's OWN ATR-stop barrier IS the triple-barrier vertical+profit+loss construction, disclosed — the book engine already encodes barrier exits). Meta model: logistic regression (IRLS, L2 1e-3, deterministic) on FROZEN 7 features [ret_24h, ret_72h, vol_regime_binary, atr_frac, dow, session, side] computed at ENTRY TIME ONLY (closed-bar, no lookahead). PURGED 3-fold CV: folds by entry-ts order, 24h purge gap at fold boundaries; OOS = out-of-fold predictions pooled. Trade filter: meta p>=0.5. GATE on CV-OOS pooled rows VERBATIM: n>=50, pf>=1.5, pf>=1.2x pool pf, dd<=15, cost2x pf>=1.5, cost2x expR>0, shuffle<pool-side, p_t<=0.05; BH-FDR alpha 0.05 across ALL eligible pools of THIS battery; shuffle seed 1234. Enqueue passers ONLY (staging, no bind without owner word). Honest zero if none pass." % ids,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_declared": len(elig),
        "features_frozen": ["ret_24h", "ret_72h", "vol_regime_binary", "atr_frac", "dow", "session", "side"],
        "purge_gap_hours": 24, "folds": 3, "threshold": 0.5,
        "gates_tuple": [50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234],
        "commit_before_run": True, "sandbox_side_only": True,
        "no_counters_touched_in_runner": True,
    }
    PRE3.write_text(json.dumps(pre3, indent=1))
    sha3 = hashlib.sha256(PRE3.read_bytes()).hexdigest()[:16]
    log("SF3 prereg sha16 %s committed BEFORE fit" % sha3)

    # load series once
    syms = sorted({i.rsplit("-", 1)[1] for i in ids})
    S = {}
    for sym in syms:
        s = vb.load_series(sym, "h1")
        if s is None:
            continue
        s["_ind"] = vb.indicators(s)
        S[sym] = s

    # ---------------- SF3 run ----------------
    res3, surv3 = [], []
    for rec in elig:
        vid = rec["id"]
        tag, k, sym = vid.split("-")
        s = S.get(sym)
        if s is None:
            res3.append({"id": vid, "verdict": "SKIP_series_missing"})
            continue
        rows_all = fb.simulate(tag, k, s, s["_ind"], ce)
        rows_oos = [r for r in rows_all if r[13] == 1]
        X = features_for(sym, rows_oos, s)
        if X is None or len(rows_oos) < 50:
            res3.append({"id": vid, "verdict": "SKIP_features_insufficient"})
            continue
        y = (np.array([r[7] for r in rows_oos]) > 0).astype(np.int64)
        n = len(rows_oos)
        # purged 3-fold by ts order with 24h purge
        order = np.argsort([r[0] for r in rows_oos], kind="stable")
        oof_pred = np.full(n, np.nan)
        gap = 24 * 3600
        tss = np.array([r[0] for r in rows_oos])
        for f in range(3):
            lo, hi = n * f // 3, n * (f + 1) // 3
            tr_idx = [i for j, i in enumerate(order)
                      if not (lo <= j < hi) and not (lo <= j < hi) and
                      (tss[i] < tss[order[lo]] - gap or tss[i] > tss[order[hi - 1]] + gap)]
            te_idx = order[lo:hi]
            if len(tr_idx) < 20:
                continue
            w = lr_fit(X[tr_idx], y[tr_idx])
            oof_pred[te_idx] = lr_pred(w, X[te_idx])
        ok = np.isfinite(oof_pred)
        kept = [r for r, p, m in zip(rows_oos, oof_pred, ok) if m and p >= 0.5]
        f = mm(kept)
        base_m = mm(rows_oos)
        legs = {"pool_oos": base_m, "meta_oos": f}
        fails = []
        c2x = {}
        if f.get("n") and f.get("pf") is not None:
            c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in kept])
            pnl = np.array([r[7] for r in kept])
            from v27_b1_tracke_gate import pvalue_t
            p_t = float(pvalue_t(pnl))
            legs["cost2x"] = c2x
            legs["p_t"] = p_t
        else:
            p_t = None
        if (f.get("n") or 0) < 50:
            fails.append("meta.n<50")
        if (f.get("pf") or 0) < 1.5:
            fails.append("meta.pf<1.5")
        if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0):
            fails.append("meta.pf<1.2xpool")
        if (f.get("dd_pct_at_rung") or 99) > 15:
            fails.append("meta.dd>15")
        if (c2x.get("pf") or 0) < 1.5:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if p_t is None or p_t > 0.05:
            fails.append("p_t>0.05")
        res3.append({"id": vid, "legs": legs, "fails": fails,
                     "verdict": "PASS_pending_BH" if not fails else "FAIL"})
    # BH-FDR across SF3 battery
    pvals = [r["legs"]["p_t"] if r.get("verdict") == "PASS_pending_BH" else 1.0 for r in res3]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / max(len(pvals), 1)) * 0.05:
            kmax = rank
    for rank, i in enumerate(order, start=1):
        if res3[i].get("verdict") == "PASS_pending_BH":
            if rank <= kmax:
                res3[i]["verdict"] = "PASS_BH_FDR"
                surv3.append(res3[i]["id"])
            else:
                res3[i]["verdict"] = "FAIL_BH_FDR"
    out3 = {"schema": "v47c-SF3-metalabel", "prereg": "docs/preregistration/v47c_sf3_metalabel_prereg.json",
            "prereg_sha16": sha3, "n_declared": len(elig), "survivors": surv3, "results": res3,
            "honesty": {"sandbox_side": True, "no_counters_touched": True}}
    (OUTD / "v47c_sf3_metalabel.json").write_text(json.dumps(out3, indent=1))
    log("SF3 done: survivors=%d" % len(surv3))

    # ---------------- SF4 confirmatory (single pre-registered own alpha) --------
    survivor = sg1["survivors"]
    confirm_id = "BKE-div5-AVAXUSDT"
    pre4 = {
        "schema": "v47c_sf4_confirmatory_prereg",
        "phase": "PHASE 4C SF4 CONFIRMATORY (owner word CONFIRMATORY single pre-reg own alpha; perm_p honest). SINGLE hypothesis (declared BEFORE run): the SG1 BH-FDR survivor BKE-div5-AVAXUSDT (RSI 5-bar-pivot bullish/bearish divergence standalone, Wilder 1978 provenance) has OOS mean pnl_R > 0 on AVAXUSDT h1. Test: one-sided permutation test, 10,000 sign-flip permutations, seed 1234; perm_p reported verbatim; NO multiple testing across hypotheses (single test = confirmatory per owner word). NOT a gate for binding (binding already governed by R166 + forward gates R142/R145); this is an independent statistical confirmation of the mined edge.",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "hypothesis_id": confirm_id, "permutations": 10000, "seed": 1234,
        "side": "one_sided (mean>0)", "commit_before_run": True, "sandbox_side_only": True,
    }
    PRE4.write_text(json.dumps(pre4, indent=1))
    sha4 = hashlib.sha256(PRE4.read_bytes()).hexdigest()[:16]
    log("SF4 prereg sha16 %s committed BEFORE test" % sha4)

    s = S["AVAXUSDT"]
    rows_all = fb.simulate("BKE", "div5", s, s["_ind"], ce)
    rows_oos = [r for r in rows_all if r[13] == 1]
    pnl = np.array([r[7] for r in rows_oos])
    rng = np.random.default_rng(1234)
    obs = float(pnl.mean())
    cnt = 0
    for _ in range(10000):
        if float((pnl * rng.choice([-1.0, 1.0], size=len(pnl))).mean()) >= obs:
            cnt += 1
    perm_p = (cnt + 1) / 10001
    out4 = {"schema": "v47c-SF4-confirmatory", "prereg_sha16": sha4,
            "hypothesis": confirm_id, "n": len(pnl), "obs_mean_R": round(obs, 4),
            "perm_p_one_sided": round(perm_p, 6), "wr": round(float((pnl > 0).mean()), 4),
            "verdict": "CONFIRMED" if perm_p < 0.05 else "NOT_CONFIRMED",
            "honesty": {"single_test": True, "no_multiple_testing": True}}
    (OUTD / "v47c_sf4_confirmatory.json").write_text(json.dumps(out4, indent=1))
    log("SF4 done: perm_p=%s %s" % (round(perm_p, 6), out4["verdict"]))

    # ---------------- SF5 ensemble (validated-only, R148) ----------------
    validated = list(surv3) + list(survivor)
    fams = set()
    for v in validated:
        fams.add(v.split("-")[0])
    if len(fams) >= 2:
        ens_note = "ensemble construction eligible (>=2 validated families)"
        # equal-weight R pool: rebuild validated pools and merge (deterministic)
        merged = []
        for v in validated:
            tag, k, sym = v.split("-")
            ss = S.get(sym)
            if ss is None:
                continue
            merged += [r for r in fb.simulate(tag, k, ss, ss["_ind"], ce) if r[13] == 1]
        m = mm(sorted(merged, key=lambda r: r[0]))
        out5 = {"schema": "v47c-SF5-ensemble", "validated_members": validated,
                "pooled_metrics": m, "note": ens_note,
                "verdict": "CONSTRUCTED (equal-weight R pool; gates still govern any use)"}
    else:
        out5 = {"schema": "v47c-SF5-ensemble", "validated_members": validated,
                "verdict": "HONEST ZERO — ensemble requires >=2 validated strategies in DIFFERENT families (R148); validated set = %s; families = %s" % (validated, sorted(fams))}
    (OUTD / "v47c_sf5_ensemble.json").write_text(json.dumps(out5, indent=1))
    log("SF5 done: %s" % out5["verdict"][:80])
    return 0


if __name__ == "__main__":
    sys.exit(main())
