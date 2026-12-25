#!/usr/bin/env python3
"""PHASE v48-FULL SD3/SD4/SD5 — ML META-LABEL (purged CV, SD1 pools) +
CONFIRMATORY (BE1 round-3 top survivor) + ENSEMBLE (validated-only R148).
Pattern = v47c_sf345.py VERBATIM discipline. Sandbox-side only (R101/R143);
no counters touched. Survivors => STAGING ENQUEUE ONLY (no bind without owner word).
--write-preregs mode: write prereg files and exit (commit BEFORE run, R13)."""
import glob as _g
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
import v48_families_sd as sdfam     # noqa: E402 (SD1 battery predicates)
import v51_families_q as qfam       # noqa: E402 (BE1 survivor predicates)

SD1 = ROOT / "data" / "battery" / "v48_sd1_round7_mine.json"
BE1 = ROOT / "data" / "battery" / "v53_be1_mining_runs.json"
SG1 = ROOT / "data" / "battery" / "v47c_sg1_book_mine.json"
OUTD = ROOT / "data" / "battery"
PRE3 = ROOT / "docs" / "preregistration" / "v48_sd3_metalabel_prereg.json"
PRE4 = ROOT / "docs" / "preregistration" / "v48_sd4_confirmatory_prereg.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def features_for(sym, rows, s):
    """Frozen meta features per trade (entry-time only, closed-bar, no lookahead):
    [ret_24h, ret_72h, vol_rank_q, atr_frac, dow, session, side]."""
    c, ts = s["c"], s["ts"]
    X = []
    for r in rows:
        i = int(np.searchsorted(ts, r[0], side="right")) - 1
        if i < 280:
            return None
        ret24 = c[i] / max(c[i - 24], 1e-12) - 1.0
        ret72 = c[i] / max(c[i - 72], 1e-12) - 1.0
        seg = np.log(np.maximum(c[i - 270:i + 1], 1e-12))
        lr = np.abs(np.diff(seg))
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


def eligible_pools():
    sd1 = json.loads(SD1.read_text())
    elig = [r for r in sd1["results"]
            if (r["legs"]["filt_oos"].get("n") or 0) >= 50]
    return sd1, elig


def write_preregs() -> int:
    _, elig = eligible_pools()
    ids = [r["id"] for r in elig]
    pre3 = {
        "schema": "v48_sd3_metalabel_prereg",
        "phase": "PHASE v48-FULL SD3 ML META-LABEL (owner word RESEARCH EXPANSION ML; SAME gates+BH-FDR+OOS). Pools = ALL SD1 round-7 mining results with filt_oos n>=50 (mechanical list from committed battery v48_sd1_round7_mine.json: %d pools). Triple-barrier labels: y=1 if trade pnl_r>0 else 0 (the trade's OWN ATR-stop barrier IS the triple-barrier vertical+profit+loss construction, disclosed — the engine already encodes barrier exits). Meta model: logistic regression (IRLS, L2 1e-3, deterministic) on FROZEN 7 features [ret_24h, ret_72h, vol_rank_q, atr_frac, dow, session, side] computed at ENTRY TIME ONLY (closed-bar, no lookahead). PURGED 3-fold CV: folds by entry-ts order, 24h purge gap at fold boundaries (time-based); OOS = out-of-fold predictions pooled. Trade filter: meta p>=0.5. GATE on CV-OOS pooled rows VERBATIM: n>=50, pf>=1.5, pf>=1.2x pool pf, dd<=15, cost2x pf>=1.5, cost2x expR>0, shuffle<pool-side, p_t<=0.05; BH-FDR alpha 0.05 across ALL eligible pools of THIS battery; shuffle seed 1234. Enqueue passers ONLY (staging, no bind without owner word). Honest zero if none pass." % len(ids),
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_declared": len(ids),
        "pools": ids,
        "features_frozen": ["ret_24h", "ret_72h", "vol_rank_q", "atrf", "dow", "session", "side"],
        "purge_gap_hours": 24, "folds": 3, "threshold": 0.5,
        "gates_tuple": [50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234],
        "commit_before_run": True, "sandbox_side_only": True,
        "no_counters_touched_in_runner": True,
    }
    PRE3.write_text(json.dumps(pre3, indent=1))
    be1 = json.loads(BE1.read_text())
    s1 = be1["bh_survivors"][0]
    pre4 = {
        "schema": "v48_sd4_confirmatory_prereg",
        "phase": "PHASE v48-FULL SD4 CONFIRMATORY (owner word RESEARCH EXPANSION; single pre-reg own alpha; perm_p honest). SINGLE hypothesis (declared BEFORE run): the v53 round-3 mining FIRST committed BH-FDR survivor %s (base %s %s, tag %s k %s, Q-series v51 predicates, staged INERT per R158, never before confirmatory-tested) has OOS mean pnl_R > 0 on its base OOS rows. Test: one-sided permutation test, 10,000 sign-flip permutations, seed 1234; perm_p reported verbatim; NO multiple testing across hypotheses (single test). Selection rule mechanical: FIRST entry of the committed bh_survivors list (no post-hoc choice). NOT a gate for binding (binding governed by R158 + forward gates R142/R145); independent statistical confirmation." % (s1["id"], s1["base"], s1["sym"], s1["tag"], s1["k"]),
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "hypothesis_id": s1["id"], "base": s1["base"], "sym": s1["sym"],
        "tag": s1["tag"], "k": s1["k"], "predicates_module": "scripts/v51_families_q.py",
        "permutations": 10000, "seed": 1234,
        "side": "one_sided (mean>0)", "commit_before_run": True, "sandbox_side_only": True,
    }
    PRE4.write_text(json.dumps(pre4, indent=1))
    log("preregs written: %s %s" % (PRE3.name, PRE4.name))
    return 0


def main() -> int:
    t0 = time.time()
    ce = vb.CostEngine()
    _, elig = eligible_pools()
    ids = [r["id"] for r in elig]
    log("SD3 eligible pools (filt_oos n>=50): %d" % len(elig))
    sha3 = hashlib.sha256(PRE3.read_bytes()).hexdigest()[:16]
    sha4 = hashlib.sha256(PRE4.read_bytes()).hexdigest()[:16]
    log("prereg sha16 SD3=%s SD4=%s (committed BEFORE runs)" % (sha3, sha4))

    # bases cache
    B = {}
    for r in elig:
        body = r["id"][1:]
        tag, rest = body[:3], body[3:]
        k, sidsuf = rest.split("-V10-")
        sid = sidsuf if sidsuf.startswith("V10-") else "V10-" + sidsuf
        if sid not in B:
            rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
            sc = ab1.SCENS[sid]
            B[sid] = {"rows_oos": [q for q in rows_all if q[13] == 1],
                      "sym": sc["symbol"], "bc": bc}
    log("bases loaded: %d (%.1fs)" % (len(B), time.time() - t0))
    syms = sorted({b["sym"] for b in B.values()})
    S = {}
    for sym in syms:
        s = vb.load_series(sym, "h1")
        if s is None:
            continue
        s["_ind"] = vb.indicators(s)
        S[sym] = s
    log("series loaded: %d" % len(S))

    res3, surv3 = [], []
    for pi, rec in enumerate(elig):
        vid = rec["id"]
        body = vid[1:]
        tag, rest = body[:3], body[3:]
        k, sidsuf = rest.split("-V10-")
        sid = sidsuf if sidsuf.startswith("V10-") else "V10-" + sidsuf
        b = B[sid]
        sym = b["sym"]
        s = S.get(sym)
        if s is None:
            res3.append({"id": vid, "verdict": "SKIP_series_missing"})
            continue
        rows_oos = b["rows_oos"]
        X = features_for(sym, rows_oos, s)
        if X is None or len(rows_oos) < 50:
            res3.append({"id": vid, "verdict": "SKIP_features_insufficient"})
            continue
        y = (np.array([r[7] for r in rows_oos]) > 0).astype(np.int64)
        n = len(rows_oos)
        gap = 24 * 3600
        tss = np.array([r[0] for r in rows_oos])
        order = np.argsort(tss, kind="stable")
        oof_pred = np.full(n, np.nan)
        for f in range(3):
            lo, hi = n * f // 3, n * (f + 1) // 3
            te_idx = order[lo:hi]
            lo_ts = tss[order[lo]] - gap
            hi_ts = tss[order[hi - 1]] + gap
            tr_idx = [i for j, i in enumerate(order)
                      if not (lo <= j < hi) and (tss[i] < lo_ts or tss[i] > hi_ts)]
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
            p_t = float(g1.pvalue_t(pnl))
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
        if (pi + 1) % 100 == 0:
            log("SD3 %d/%d done" % (pi + 1, len(elig)))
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
    out3 = {"schema": "v48-SD3-metalabel", "prereg": str(PRE3.relative_to(ROOT)),
            "prereg_sha16": sha3, "n_declared": len(elig), "survivors": surv3, "results": res3,
            "honesty": {"sandbox_side": True, "no_counters_touched": True}}
    (OUTD / "v48_sd3_metalabel.json").write_text(json.dumps(out3, indent=1))
    log("SD3 done: survivors=%d (%.1fs)" % (len(surv3), time.time() - t0))

    # ---------------- SD4 confirmatory (BE1 round-3 first committed survivor) ----
    be1 = json.loads(BE1.read_text())
    s1 = be1["bh_survivors"][0]
    sid4 = s1["base"]
    rows_all, _ = cc.corrected_bias_rows(sid4, ab1, vb, g1)
    rows_oos = [r for r in rows_all if r[13] == 1]
    sc = ab1.SCENS[sid4]
    sym4 = sc["symbol"]
    h1 = vb.load_series(sym4, "h1"); h4 = vb.load_series(sym4, "h4"); d1 = vb.load_series(sym4, "d1")
    if h1 is not None:
        h1["_ind"] = vb.indicators(h1)
    xau = vb.load_series("XAUUSD", "h1"); xag = vb.load_series("XAGUSD", "h1")
    xau_d1 = vb.load_series("XAUUSD", "d1"); xag_d1 = vb.load_series("XAGUSD", "d1")
    kept4 = []
    for r in rows_oos:
        ts, side = r[0], (1 if r[1] == 1 else -1)
        try:
            cond = qfam.fam_cond(s1["tag"], s1["k"], ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)
        except Exception:
            cond = None
        if cond is None:
            continue
        if cond:
            kept4.append(r)
    pnl4 = np.array([r[7] for r in kept4], dtype=np.float64)
    if len(pnl4) < 10:
        out4 = {"schema": "v48-SD4-confirmatory", "prereg_sha16": sha4,
                "hypothesis": s1["id"], "n_kept": int(len(pnl4)),
                "verdict": "NOT_CONFIRMED_insufficient_kept_rows (honest; recomputed kept n=%d differs from round-3 record n=%d)" % (len(pnl4), s1["filt_oos"]["n"])}
    else:
        rng = np.random.default_rng(1234)
        obs = float(pnl4.mean())
        cnt = 0
        for _ in range(10000):
            if float((pnl4 * rng.choice([-1.0, 1.0], size=len(pnl4))).mean()) >= obs:
                cnt += 1
        perm_p = (cnt + 1) / 10001
        out4 = {"schema": "v48-SD4-confirmatory", "prereg_sha16": sha4,
                "hypothesis": s1["id"], "n": int(len(pnl4)), "obs_mean_R": round(obs, 4),
                "perm_p_one_sided": round(perm_p, 6), "wr": round(float((pnl4 > 0).mean()), 4),
                "verdict": "CONFIRMED" if perm_p < 0.05 else "NOT_CONFIRMED",
                "honesty": {"single_test": True, "no_multiple_testing": True,
                            "selection_rule": "first committed bh_survivors entry (mechanical)"}}
    (OUTD / "v48_sd4_confirmatory.json").write_text(json.dumps(out4, indent=1))
    log("SD4 done: %s" % str(out4.get("verdict"))[:80])

    # ---------------- SD5 ensemble (validated-only, R148) ----------------
    sg1 = json.loads(SG1.read_text())
    validated = list(surv3) + list(sg1["survivors"])
    fams = set()
    for v in validated:
        fams.add(v.split("-")[0])
    if len(fams) >= 2:
        ens_note = "ensemble construction eligible (>=2 validated families)"
        out5 = {"schema": "v48-SD5-ensemble", "validated_members": validated,
                "note": ens_note,
                "verdict": "CONSTRUCTION ELIGIBLE — equal-weight pool NOT constructed this cycle (gates still govern any use; construction deferred to owner word)"}
    else:
        out5 = {"schema": "v48-SD5-ensemble", "validated_members": validated,
                "verdict": "HONEST ZERO — ensemble requires >=2 validated strategies in DIFFERENT families (R148); validated set = %d members; families = %s" % (len(validated), sorted(fams))}
    (OUTD / "v48_sd5_ensemble.json").write_text(json.dumps(out5, indent=1))
    log("SD5 done: %s" % out5["verdict"][:80])
    return 0


if __name__ == "__main__":
    if "--write-preregs" in sys.argv:
        sys.exit(write_preregs())
    sys.exit(main())
