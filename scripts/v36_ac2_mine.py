#!/usr/bin/env python3
"""v36 (3A) AC2 — DEEPEN MINING (owner words: DEEPEN SCIENCE).

NEW hypothesis family N=10, DECLARED AND FROZEN BEFORE EVALUATION (R13 discipline:
family committed in this file before any result is computed; survivors get NEW
pre-reg docs Track M/N/O...; enqueue ONLY if gate pass per the owner's conditional
"enqueue if gate pass" — enqueue = forward accrual in PAPER mode, pass-set=0, NO
promotion, R25 unchanged).

Classes mined (per owner mission: battery + regime-conditional + meta-label variants +
alt-data; multi-TF class declared EXHAUSTED — see below):
  A regime-conditional (entry-bar ADX class of base rows, c12):
    M1 base V10-017853 (XAUUSD m15 pullback_ma long, battery OOS n=187) keep ONLY reg==1
       (trend ADX>=25) — the trend-side mirror of the H34 range rule on the A base.
    M2 base V10-022226 (XAUUSD h4 vol_breakout long, n=83) keep ONLY reg==1.
    M3 base V10-002209 keep ONLY reg==2 (range ADX<20).
    M4 base V10-024378 (XAGUSD m30, n=301) keep ONLY reg==1.
  B session-conditional (entry session bucket, c14):
    M5 base V10-017853 keep ONLY sess in {1,2} (London+NY).
    M6 base V10-022206 (CHFJPY m15, n=85) keep ONLY sess in {1,2}.
  C alt-data gates (entry-side, same semantics as the engine intel gates):
    M7 base V10-024378 + CGATE: keep iff side * COT_z(contract at entry) > 0 (XAG).
    M8 base V10-023912 + FGATE: DROP iff |funding rate at entry| >= P90(symbol) AND
       side*rate > 0 (contra-crowd block; XAGUSD).
  D meta-label variants (Track K architecture, G features, NEW bases):
    M9 base V10-024378 XAGUSD m30 long — logistic trained on TRAIN portion only
       (75% bar boundary, 64-bar boundary purge), theta in {0.50,0.55,0.60} picked on
       TRAIN by max train PF at coverage>=30% (pre-declared); filtered = OOS rows with
       P(profit)>=theta. Weights PINNED at registration.
    M10 base V10-016567 long — same procedure.

Multi-TF class DISCLOSURE: AB2 (v35.1) already tried the HTF-slope overlay on ALL 24
counted bases (family declared d806332); sole survivor V10-017853 is Track L2, NOW
ENQUEUED (AC1). No NEW multi-TF hypothesis exists on counted bases; declaring the class
exhausted (honest structural negative, no re-testing of the AB2 family).

FROZEN GATE (ALL of; identical to the AB2 frozen gate d806332):
  filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2*base.pf AND filt.dd_pct_at_rung<=15
  AND cost2x.pf>=1.5 AND cost2x.expR>0 AND shuffle.pf<filt.pf AND pvalue_t<=0.05
  AND bh_reject (BH-FDR alpha 0.05 within THIS declared family).
  shuffle leg (pre-declared): keep-mask PERMUTATION among base OOS rows (same keep
  count, numpy default_rng(1234)); shuffled PF must be < filtered PF.
Output: data/battery/v36_ac2_mine.json
"""
from __future__ import annotations
import bisect, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb          # noqa: E402
import v27_b1_tracke_gate as g1   # noqa: E402
import v32_ghij_gates as vg       # noqa: E402
import v34_z2_mine as mz          # noqa: E402
import v35_ab1_walkforward as ab1 # noqa: E402

OUT = ROOT / "data" / "battery" / "v36_ac2_mine.json"
SHUF_SEED = 1234
TF_SEC = {"m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}
THETA_GRID = (0.50, 0.55, 0.60)
TRAIN_COV_MIN = 0.30
PURGE_BARS = 64
BOUNDARY_FRAC = 0.75

FAMILY = [
    {"id": "M1", "cls": "regime", "base": "V10-017853", "keep_reg": 1},
    {"id": "M2", "cls": "regime", "base": "V10-022226", "keep_reg": 1},
    {"id": "M3", "cls": "regime", "base": "V10-002209", "keep_reg": 2},
    {"id": "M4", "cls": "regime", "base": "V10-024378", "keep_reg": 1},
    {"id": "M5", "cls": "session", "base": "V10-017853", "keep_sess": (1, 2)},
    {"id": "M6", "cls": "session", "base": "V10-022206", "keep_sess": (1, 2)},
    {"id": "M7", "cls": "altdata", "base": "V10-024378", "gate": "CGATE"},
    {"id": "M8", "cls": "altdata", "base": "V10-023912", "gate": "FGATE"},
    {"id": "M9", "cls": "metalabel", "base": "V10-024378", "side": 1},
    {"id": "M10", "cls": "metalabel", "base": "V10-016567", "side": 1},
]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def oos_rows(sid):
    return [r for r in ab1.registry_rows(sid) if r[13] == 1]


def gate(t):
    f, b = t.get("filt_oos", {}), t.get("base_oos", {})
    legs = t.get("legs", {})
    c2x = legs.get("cost2x", {}); sh = legs.get("shuffle", {})
    if b.get("pf") in (None, 0) or not f.get("n"):
        return False
    ok = (f.get("n", 0) >= 50 and (f.get("pf") or 0) >= 1.5
          and (f.get("pf") or 0) >= 1.2 * (b.get("pf") or 9e9)
          and (f.get("dd_pct_at_rung") or 99) <= 15.0
          and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
          and ((sh.get("pf") or 9) < (f.get("pf") or 0))
          and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
    return bool(ok)


def bh_assign(trials):
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = (i <= k)
    return {"n_tests": len(valid), "bh_rejected_rank": k}


def shuffle_leg(rows, filt_mask):
    """Pre-declared keep-mask permutation: same keep count, random membership."""
    idx = np.nonzero(filt_mask)[0]
    rng = np.random.default_rng(SHUF_SEED)
    perm = rng.permutation(len(rows))
    fake = np.zeros(len(rows), dtype=bool)
    fake[perm[:len(idx)]] = True
    return [r for r, f in zip(rows, fake) if f]


def eval_trial(tr):
    base = oos_rows(tr["base"])
    t = {"id": tr["id"], "class": tr["cls"], "base": tr["base"],
         "base_symbol": ab1.SCENS[tr["base"]]["symbol"], "base_tf": ab1.SCENS[tr["base"]]["tf"],
         "base_oos": mm(base)}
    if not base:
        t["error"] = "base_oos_empty"; return t
    ce = vb.CostEngine()
    # populate FUND_P90 (engine preamble convention)
    vb.FUND_P90.clear()
    for sym, d in ce.funding.items():
        rates = d[1]
        vb.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    if tr["cls"] in ("regime", "session"):
        if tr["cls"] == "regime":
            mask = np.array([r[12] == tr["keep_reg"] for r in base])
        else:
            mask = np.array([r[14] in tr["keep_sess"] for r in base])
        filt = [r for r, f in zip(base, mask) if f]
    elif tr["cls"] == "altdata":
        sym = t["base_symbol"]
        keep = []
        for r in base:
            side = 1 if r[1] == 1 else -1
            if tr["gate"] == "CGATE":
                cur = vb.PAIR2COT.get(sym)
                if not cur or cur not in ce.cot:
                    continue
                dts, z = ce.cot_z(cur)
                i = bisect.bisect_right(dts, r[0]) - 1
                if i < 0 or not (side * z[i] > 0):
                    continue
            else:  # FGATE
                if sym not in ce.funding:
                    continue
                fts, rs = ce.funding[sym]
                i = bisect.bisect_right(fts, r[0]) - 1
                if i >= 0:
                    rate = rs[i]
                    if abs(rate) >= vb.FUND_P90[sym] and side * rate > 0:
                        continue
            keep.append(r)
        filt = keep
        mask = None
    else:  # metalabel
        sym, tf = t["base_symbol"], t["base_tf"]
        side = int(tr["side"])
        rows_all = ab1.registry_rows(tr["base"])
        s = vb.load_series_cached(sym, tf, ab1._cache["series"])
        ind = vb.indicators(s)
        h1 = vb.load_series_cached(sym, "h1", ab1._cache["series"])
        X, y, tsa, rows_sorted = mz.meta_design(rows_all, s, ind, side, h1)
        boundary = rows_all[0][0] + BOUNDARY_FRAC * (rows_all[-1][0] - rows_all[0][0])
        purge = PURGE_BARS * TF_SEC.get(tf, 900)
        train_m = tsa < (boundary - purge)
        if train_m.sum() < 100:
            t["error"] = "train_too_small (%d)" % int(train_m.sum()); return t
        Xtr, ytr = X[train_m], y[train_m]
        mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-12
        w = vg.logistic_fit((Xtr - mu) / sd, ytr)
        best_theta, best_pf, best_cov = None, -9, None
        for th in THETA_GRID:
            pv_tr = 1 / (1 + np.exp(-np.clip(((Xtr - mu) / sd) @ w, -30, 30)))
            keep_tr = pv_tr >= th
            cov = float(keep_tr.mean())
            if cov < TRAIN_COV_MIN:
                continue
            pnl_tr = ytr[keep_tr]  # sign proxy: y=1 win
            if keep_tr.sum() < 10:
                continue
            wr_tr = float(pnl_tr.mean())
            if wr_tr > best_pf:  # max train WR at coverage>=30% (pre-declared)
                best_pf, best_theta, best_cov = wr_tr, th, cov
        if best_theta is None:
            t["error"] = "no_theta_meets_coverage"; return t
        oos_ts = {r[0] for r in base}
        oos_pos = [i for i, r in enumerate(rows_sorted) if r[0] in oos_ts]
        rows_o = [rows_sorted[i] for i in oos_pos]
        Xo = X[oos_pos]
        pv = 1 / (1 + np.exp(-np.clip(((Xo - mu) / sd) @ w, -30, 30)))
        filt = [r for r, p in zip(rows_o, pv) if p >= best_theta]
        mask = None
        t["theta"] = best_theta
        t["train_wr_at_theta"] = round(best_pf, 4)
        t["train_coverage"] = round(best_cov, 4)
        t["n_train"] = int(train_m.sum())
        t["weights_pinned"] = [round(float(x), 6) for x in w]
        t["mu_pinned"] = [round(float(x), 6) for x in mu]
        t["sd_pinned"] = [round(float(x), 6) for x in sd]
    t["filt_oos"] = mm(filt)
    legs = {}
    if filt and len(filt) >= 10:
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt]
        legs["cost2x"] = mm(rows_2x)
        if mask is not None:
            legs["shuffle"] = mm(shuffle_leg(base, mask))
        else:
            keep_ts = {r[0] for r in filt}
            m2 = np.array([r[0] in keep_ts for r in base], dtype=bool)
            legs["shuffle"] = mm(shuffle_leg(base, m2))
        pnl = np.array([r[7] for r in filt])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
    t["legs"] = legs
    t["gate_pass"] = gate(t)
    return t


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AC2 deepen mining (owner word DEEPEN SCIENCE)",
           "n_declared": len(FAMILY),
           "family_frozen_before_eval": True,
           "multi_tf_class": "EXHAUSTED — AB2 tried HTF-slope overlays on ALL 24 counted "
                             "bases (family d806332); sole survivor V10-017853 = Track L2, "
                             "enqueued AC1 2026-12-17T21:35:08Z; no new multi-TF hypothesis "
                             "on counted bases (structural negative, disclosed)",
           "gate_frozen": "filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2*base.pf AND "
                          "filt.dd<=15 AND cost2x.pf>=1.5 AND cost2x.expR>0 AND "
                          "shuffle.pf<filt.pf AND p_t<=0.05 AND BH_reject (alpha .05)",
           "shuffle_seed": SHUF_SEED,
           "theta_grid": list(THETA_GRID), "train_cov_min": TRAIN_COV_MIN,
           "purge_bars": PURGE_BARS,
           "trials": [], "survivors": []}
    for tr in FAMILY:
        log("trial %s base=%s cls=%s" % (tr["id"], tr["base"], tr["cls"]))
        try:
            t = eval_trial(tr)
        except Exception as exc:  # noqa: BLE001
            t = {"id": tr["id"], "class": tr["cls"], "base": tr["base"],
                 "error": "%s: %s" % (type(exc).__name__, exc)}
        out["trials"].append(t)
        log("  base n=%s pf=%s | filt n=%s pf=%s | p_t=%s | gate=%s"
            % (t.get("base_oos", {}).get("n"), t.get("base_oos", {}).get("pf"),
               t.get("filt_oos", {}).get("n"), t.get("filt_oos", {}).get("pf"),
               t.get("pvalue_t"), t.get("gate_pass")))
    bh = bh_assign(out["trials"])
    out["bh"] = bh
    for t in out["trials"]:
        if t.get("gate_pass") and t.get("bh_reject"):
            out["survivors"].append(t["id"])
    out["n_survivors"] = len(out["survivors"])
    out["enqueue_rule"] = ("owner conditional 'enqueue if gate pass' (v36 message): each "
                           "survivor gets a NEW pre-reg doc (Track M/N/..., R13) + executor "
                           "enqueue patch with lesson-26 UNBOUND->observed bind; enqueue = "
                           "PAPER accrual only, pass-set=0, NO promotion (R25)")
    out["runtime_s"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("SURVIVORS: %s (BH n_tests=%d rank=%d)" % (out["survivors"], bh["n_tests"], bh["bh_rejected_rank"]))
    print("written", OUT)


if __name__ == "__main__":
    main()
