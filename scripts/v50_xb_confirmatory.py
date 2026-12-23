#!/usr/bin/env python3
"""v50.1 XB2/XB3 CONFIRMATORY RUNS (sandbox-side, R101; R13 prereg ae67bb3
sha16 619015974964c280 committed+pushed BEFORE this run).
S1 seasonality AQ-001, S3 regime AD pooled (2 cells), S2/S4 NOT-COMPUTABLE
disclosed (R45). ONE test each: sign-flip perm 10k seed 20261224 two-sided
alpha 0.025 (WH8 precedent). NO re-shopping (R113). XB3: single pooled
ensemble of passers evaluated ONCE under frozen gates + BH(1); RESEARCH ONLY
(AP HELD). No counters; staging INERT; no orders."""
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
import v49_regime_nc as rnc         # noqa: E402

OUT = ROOT / "data/battery/v50_xb_confirmatory_runs.json"
PREREG = ROOT / "docs/preregistration/v50_xb1_confirmatory_prereg.json"
PREREG_SHA = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
PREREG_COMMIT = "ae67bb3"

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


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def perm_test(R, seed=20261224, n_perm=10000):
    obs = float(R.mean())
    rng = np.random.default_rng(seed)
    flips = np.array([float((R * rng.choice([-1, 1], size=len(R))).mean()) for _ in range(n_perm)])
    p = float((np.abs(flips) >= abs(obs)).mean())
    return obs, p


def gates_eval(rows, base_rows, label):
    """Frozen gate set VERBATIM (v36/v39 identity): filt n>=50 pf>=1.5
    pf>=1.2x base dd<=15 cost2x pf>=1.5 expR>0 p_t<=0.05."""
    f = mm(rows)
    base_m = mm(base_rows)
    c2x, p_t = {}, None
    if f.get("n") and f.get("pf") is not None:
        c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in rows])
        pnl = np.array([r[7] for r in rows], dtype=np.float64)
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
    return {"id": label, "filt": f, "base": base_m, "cost2x": c2x, "p_t": p_t,
            "fails": fails, "verdict": "PASS_pending_BH" if not fails else "FAIL"}


def bh_gate(results, alpha=0.05):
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


out = {"schema": "v50.1-XB-confirmatory-runs", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "sandbox_side": True, "prereg_sha16": PREREG_SHA, "prereg_commit": PREREG_COMMIT,
       "commit_before_run": True}

# ---- S1 seasonality AQ-001 (hour-band 11-15 x weekday on V10-024378) ----
t0 = time.time()
bases1 = load_bases(["V10-024378"])
b = bases1["V10-024378"]
lo, hi = 11, 15
kept1 = []
for r in b["rows_oos"]:
    ts = int(r[0])
    hr = (ts // 3600) % 24
    dow = time.gmtime(ts).tm_wday
    cls = "weekday" if dow < 5 else "weekend"
    inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
    if inb and cls == "weekday":
        kept1.append(r)
R1 = np.array([r[7] for r in kept1], dtype=np.float64)
obs1, p1 = perm_test(R1)
out["S1"] = {"hypothesis": "S1-seasonality-AQ", "cell": "TRACKAQ-001", "base": "V10-024378",
             "n": int(len(R1)), "mean_R": round(obs1, 4),
             "perm_p_two_sided_10k_seed20261224": round(p1, 4), "alpha": 0.025,
             "verdict": "REJECT H0 (edge confirmed at alpha 0.025)" if p1 < 0.025 else "FAIL TO REJECT (disclosed verbatim; NO re-shopping R113)",
             "filt_metrics": mm(kept1), "secs": round(time.time() - t0, 1)}
print("S1: n=%d mean_R=%.4f perm_p=%.4f -> %s" % (len(R1), obs1, p1, out["S1"]["verdict"]))

# ---- S3 regime AD pooled (TRACKAD-001 + TRACKAD-002) ----
t0 = time.time()
spec_ad = json.loads((ROOT / "data/preregistration/trackad_cells_v49.json").read_text())
bases3 = load_bases(sorted({c["base_sid"] for c in spec_ad["cells"]}))
kept3 = []
per_cell = []
for c in spec_ad["cells"]:
    sid = c["base_sid"]
    bb = bases3[sid]
    s = vb.load_series(bb["symbol"], "h1")
    s["_ind"] = vb.indicators(s)
    state, age = rnc.state_age_cache(s)
    kc = []
    for r in bb["rows_oos"]:
        ts = int(r[0])
        j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
        if j < 299:
            continue  # pctile unavailable (fail-closed, disclosed; executor semantics)
        v = rnc.keep(state, age, j, c["state"], c["mode"], c["F"])
        if v is True:
            kc.append(r)
    per_cell.append({"id": c["id"], "base": sid, "n": len(kc), "metrics": mm(kc)})
    kept3.extend(kc)
R3 = np.array([r[7] for r in kept3], dtype=np.float64)
obs3, p3 = perm_test(R3)
out["S3"] = {"hypothesis": "S3-regime-AD-pooled", "cells": [c["id"] for c in spec_ad["cells"]],
             "n": int(len(R3)), "mean_R": round(obs3, 4),
             "perm_p_two_sided_10k_seed20261224": round(p3, 4), "alpha": 0.025,
             "verdict": "REJECT H0 (edge confirmed at alpha 0.025)" if p3 < 0.025 else "FAIL TO REJECT (disclosed verbatim; NO re-shopping R113)",
             "per_cell": per_cell, "filt_metrics": mm(kept3), "secs": round(time.time() - t0, 1)}
print("S3: n=%d mean_R=%.4f perm_p=%.4f -> %s" % (len(R3), obs3, p3, out["S3"]["verdict"]))

# ---- S2/S4 NOT-COMPUTABLE (R45) ----
out["S2"] = {"hypothesis": "S2-carry", "computable": False,
             "verdict": "NOT-COMPUTABLE disclosed (funding/term feeds ABSENT R45); NO test run, NO surrogate"}
out["S4"] = {"hypothesis": "S4-micro", "computable": False,
             "verdict": "NOT-COMPUTABLE disclosed (OBI/taker/depth/term feeds ABSENT R45, WH4 carried); NO test run, NO surrogate"}

# ---- XB3 confirmatory-only ensemble (R148): passers only, evaluated ONCE ----
passers = [h for h, o in (("S1", out["S1"]), ("S3", out["S3"])) if o["verdict"].startswith("REJECT")]
ens_rows = []
ens_members = []
if "S1" in passers:
    ens_rows.extend(kept1); ens_members.append("TRACKAQ-001")
if "S3" in passers:
    ens_rows.extend(kept3); ens_members.extend(["TRACKAD-001", "TRACKAD-002"])
if ens_members:
    # dedupe by (ts, side) - AD-002 base == AQ base (V10-024378): overlapping
    # rows kept by both filters count ONCE (portfolio semantics, disclosed)
    seen = set()
    ded = []
    for r in ens_rows:
        key = (int(r[0]), int(r[1]))
        if key not in seen:
            seen.add(key)
            ded.append(r)
    evals = [gates_eval(ded, [], "ENS-CONF-v50.1")]
    # base-relative gate needs the pooled base rows of the members' bases
    base_pool = []
    for sid in sorted({"V10-024378", "V10-017850"}):
        base_pool.extend(bases3[sid]["rows_oos"] if sid in bases3 else bases1[sid]["rows_oos"])
    evals = [gates_eval(ded, base_pool, "ENS-CONF-v50.1")]
    surv = bh_gate(evals)
    out["XB3_ensemble"] = {"members": ens_members, "rule": "R148 confirmatory-only; SAME frozen gates + BH-FDR(alpha 0.05, 1 candidate) + OOS; dedupe by (ts,side) disclosed",
                           "n": len(ded), "eval": evals[0], "bh_survivors": surv,
                           "disposition": "RESEARCH ARTIFACT ONLY - Track AP stays HELD (owner word HOLD AP); staging/binding requires owner word (lesson-26)"}
    print("XB3: n=%d fails=%s survivors=%s" % (len(ded), evals[0]["fails"], surv))
else:
    out["XB3_ensemble"] = {"members": [], "verdict": "HONEST ZERO: no confirmatory passer => no ensemble evaluated (R148; disclosed)"}
    print("XB3: honest zero (no passers)")

OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT)
