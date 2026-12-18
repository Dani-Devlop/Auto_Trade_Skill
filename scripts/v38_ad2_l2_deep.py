#!/usr/bin/env python3
"""v38 AD2/AD4 — TRACK L2 FIRST DEEP ATTRIBUTION (diagnostic, informational, no promotion).

L2 = TRACKL2-001-HTF-XAUUSD = registry cell V10-017853 + FROZEN h1 EMA50-slope
overlay (trackL2_htfalign_v35.md; executor _track_l2_h1_slope_ok semantics cloned
verbatim: keep iff sign(ema50[t]-ema50[t-1]) of H1 close == +1 at entry ts,
searchsorted alignment; missing context = dropped).

ENGINE-EXACT REPRODUCTION GATE (pre-declared, v35 AB2 protocol verbatim):
  base_oos  = battery bar-OOS rows (r[13]==1) -> artifact n=187 / PF 1.454
  filt_oos  = overlay(base_oos)                -> artifact n=147 / PF 1.939 (tol |dPF|<=0.02)
before any interpretation. Full-history view recorded as SECONDARY (informational).

PRE-DECLARED VERDICT CRITERIA (committed BEFORE results):
  OVERLAY-CONFIRMED (informational) iff ALL of:
    (1) reproduction match (n=147, PF within 0.02 of 1.9390)
    (2) kept PF > base PF
    (3) filter direction correct: dropped-set expR < kept-set expR
    (4) kept block-bootstrap (block=20) expR 95% CI lower bound > 0
    (5) kept rolling-fold PF>=1.0 in >=5/6 folds
  PARTIAL iff (1) and (2) hold but >=1 of (3)-(5) fails
  NOT-CONFIRMED otherwise
  (Informational only; promotion still requires forward n>=30 + FULL bar. P1-P5.)
Output: data/battery/v38_ad2_l2_deep.json
"""
from __future__ import annotations
import datetime as dt
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v35_ab1_walkforward as ab1  # noqa: E402

OUT = ROOT / "data" / "battery" / "v38_ad2_l2_deep.json"
BASE_ID = "V10-017853"
RNG_SEED = 20261218
N_BOOT = 10000
BLOCK = 20
EPS = 1e-9


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows, keys=("n", "wr", "pf", "exp_R", "dd_pct_at_rung")):
    m = g1.pool_metrics(rows)
    return {k: (round(float(m[k]), 4) if isinstance(m.get(k), (int, float)) else m.get(k)) for k in keys}


def ema_slope_series(h1, span):
    eh = vg.prim.ema(h1["c"], span)
    sl = np.sign(eh[1:] - eh[:-1])
    return sl, h1["ts"][1:]


def overlay_rows(rows, h1, span=50):
    """Executor-verbatim clone of _track_l2_h1_slope_ok applied to historical rows."""
    sl, hts = ema_slope_series(h1, span)
    keep, drop = [], []
    for r in rows:
        j = int(np.searchsorted(hts, r[0]))
        ok = bool(0 <= j < len(sl) and sl[j] == 1.0)
        (keep if ok else drop).append(r)
    return keep, drop


def bucket_pack(s, ind, rows):
    atr14 = ind["atr"]
    try:
        atr100 = vg.prim.atr(s["h"], s["l"], s["c"], 100)
    except Exception:
        atr100 = atr14
    rec = []
    for r in rows:
        i = min(int(np.searchsorted(s["ts"], r[0])), s["n"] - 1)
        ratio = float(atr14[i] / atr100[i]) if np.isfinite(atr100[i]) and atr100[i] > 0 else np.nan
        t = dt.datetime.utcfromtimestamp(r[0] // 1000)
        rec.append((r, ratio, t))
    qs = np.nanquantile(np.array([x[1] for x in rec if not np.isnan(x[1])]), [0.2, 0.4, 0.6, 0.8]) if rec else []

    def qb(v):
        if np.isnan(v):
            return "q_na"
        for q, nm in zip(qs, ("q1", "q2", "q3", "q4")):
            if v <= q:
                return nm
        return "q5"

    bk = {"regime": {}, "session": {}, "tercile": {}, "atr_q": {}, "dow": {}, "hour": {}}
    tss = [r[0] for r, _, _ in rec]
    q1, q2 = (sorted(tss)[len(tss) // 3], sorted(tss)[2 * len(tss) // 3]) if tss else (0, 0)
    for r, ratio, t in rec:
        bk["regime"].setdefault("r%d" % r[12], []).append(r)
        bk["session"].setdefault("s%d" % r[14], []).append(r)
        bk["tercile"].setdefault("t1" if r[0] < q1 else ("t2" if r[0] < q2 else "t3"), []).append(r)
        bk["atr_q"].setdefault(qb(ratio), []).append(r)
        bk["dow"].setdefault(t.strftime("%a"), []).append(r)
        bk["hour"].setdefault(str(t.hour), []).append(r)
    return {k: {kk: mm(v) for kk, v in sorted(d.items())} for k, d in bk.items()}


def bootstrap_ci(pnl):
    pnl = np.asarray(pnl, dtype=float)
    n = len(pnl)

    def stats(x):
        gl = float(np.abs(x[x <= 0].sum()))
        pf = (float(x[x > 0].sum()) / gl) if gl > EPS else (999.0 if x[x > 0].sum() > 0 else 0.0)
        return pf, float((x > 0).mean()), float(x.mean())

    rng = np.random.default_rng(RNG_SEED)
    nb = n // BLOCK
    res = np.empty((N_BOOT, 3))
    for i in range(N_BOOT):
        starts = rng.integers(0, n, nb)
        x = np.concatenate([pnl[(st + np.arange(BLOCK)) % n] for st in starts])
        res[i] = stats(x)
    pf_ci = [round(float(np.percentile(res[:, 0], 2.5)), 3), round(float(np.percentile(res[:, 0], 97.5)), 3)]
    ex_ci = [round(float(np.percentile(res[:, 2], 2.5)), 3), round(float(np.percentile(res[:, 2], 97.5)), 3)]
    return {"block20_pf_ci95": pf_ci, "block20_expR_ci95": ex_ci}


def streaks(pnl):
    run = mx = 0
    trough = cur = 0.0
    for x in np.asarray(pnl, dtype=float):
        if x <= 0:
            run += 1; mx = max(mx, run)
        else:
            run = 0
        cur += x; trough = min(trough, cur)
    return {"max_consec_losses": int(mx), "r_trough_sum": round(float(trough), 2)}


def folds(rows, n_folds=6):
    rows = sorted(rows, key=lambda r: r[0])
    n = len(rows)
    out = []
    for k in range(n_folds):
        seg = rows[int(k * n / n_folds): int((k + 1) * n / n_folds)]
        m = mm(seg)
        out.append({"fold": k + 1, **m, "pf_ge_1": bool((m.get("pf") or 0) >= 1.0)})
    return {"folds": out, "pf_ge_1_count": sum(f["pf_ge_1"] for f in out)}


def ema_variants(rows, h1):
    """Diagnostics ONLY (informational, NOT promotion-relevant, NOT a param search for
    the frozen cell): slope-sign overlays at EMA20/50/100/200 + 'EMA50 above EMA200'
    level variant. The FROZEN cell stays EMA50-slope (R15: no exit change; entry-side
    overlay frozen by pre-reg)."""
    out = {}
    for span in (20, 50, 100, 200):
        keep, drop = overlay_rows(rows, h1, span)
        out["ema%d_slope" % span] = {"kept": mm(keep), "dropped": mm(drop)}
    eh50 = vg.prim.ema(h1["c"], 50)
    eh200 = vg.prim.ema(h1["c"], 200)
    lev = (eh50 - eh200) > 0
    lts = h1["ts"]
    keep, drop = [], []
    for r in rows:
        j = int(np.searchsorted(lts, r[0]))
        ok = bool(0 <= j < len(lev) and lev[j])
        (keep if ok else drop).append(r)
    out["ema50_above_ema200_level"] = {"kept": mm(keep), "dropped": mm(drop)}
    return out


def cot_buckets(rows, sym):
    cur = vb.PAIR2COT.get(sym.upper())
    if not cur:
        return {"disclosure": "no COT contract"}
    ce = vb.CostEngine()
    zt, zz = ce.cot_z(cur)
    bks = {"z<-1": [], "-1..0": [], "0..1": [], ">1": [], "na": []}
    for r in rows:
        j = int(np.searchsorted(zt, r[0]))
        if 0 <= j < len(zz) and np.isfinite(zz[j]):
            v = float(zz[j])
            k = "z<-1" if v < -1 else ("-1..0" if v < 0 else ("0..1" if v <= 1 else ">1"))
        else:
            k = "na"
        bks[k].append(r)
    return {k: mm(v) for k, v in bks.items()}


def main():
    t0 = time.time()
    log("rebuilding base cell %s (engine-exact) ..." % BASE_ID)
    base_rows = ab1.registry_rows(BASE_ID)
    sreg = dict(ab1.SCENS[BASE_ID])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    s = vb.load_series_cached(sreg["symbol"], sreg["tf"], ab1._cache["series"])
    ind = vb.indicators(s)
    h1 = vb.load_series_cached(sreg["symbol"], "h1", ab1._cache["series"])

    # v35 AB2 protocol verbatim: primary evaluation span = battery bar-OOS rows
    oos_rows = [r for r in base_rows if r[13] == 1]
    base_oos = mm(oos_rows)
    keep, drop = overlay_rows(oos_rows, h1, 50)
    kept, dropped = mm(keep), mm(drop)
    repro = {"artifact_base_oos": {"n": 187, "pf": 1.454},
             "rebuilt_base_oos": {"n": base_oos.get("n"), "pf": base_oos.get("pf")},
             "artifact_filt_oos": {"n": 147, "pf": 1.9390},
             "rebuilt_filt_oos": {"n": kept.get("n"), "pf": kept.get("pf")},
             "match": bool(kept.get("n") == 147 and base_oos.get("n") == 187
                           and abs((kept.get("pf") or 0) - 1.9390) <= 0.02
                           and abs((base_oos.get("pf") or 0) - 1.454) <= 0.02)}
    log("repro: %s" % json.dumps(repro))

    # full-history secondary view (informational)
    keep_all, drop_all = overlay_rows(base_rows, h1, 50)
    base_full = mm(base_rows)

    pnl_k = np.array([r[7] for r in keep], dtype=float)
    pnl_d = np.array([r[7] for r in drop], dtype=float)
    boot = bootstrap_ci(pnl_k) if len(pnl_k) >= 30 else {"disclosure": "n<30"}
    fld = folds(keep)
    crit = {
        "c1_reproduction": repro["match"],
        "c2_kept_pf_gt_base": bool((kept.get("pf") or 0) > (base_oos.get("pf") or 0)),
        "c3_direction": bool((dropped.get("exp_R") if dropped.get("exp_R") is not None else 0)
                             < (kept.get("exp_R") if kept.get("exp_R") is not None else 0)),
        "c4_kept_ci_low_gt_0": bool(isinstance(boot, dict) and boot.get("block20_expR_ci95") and boot["block20_expR_ci95"][0] > 0),
        "c5_kept_folds": fld["pf_ge_1_count"] >= 5,
    }
    v = ("OVERLAY-CONFIRMED (informational)" if all(crit.values()) else
         ("PARTIAL" if crit["c1_reproduction"] and crit["c2_kept_pf_gt_base"] else "NOT-CONFIRMED"))

    out = {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cell": "TRACKL2-001-HTF-XAUUSD (base %s + h1 EMA50 slope==+1 overlay, frozen)" % BASE_ID,
        "evaluation_span": "battery bar-OOS rows (r[13]==1), v35 AB2 protocol verbatim; full-history view secondary",
        "counts_forward": False, "informational_only": True,
        "criteria_predeclared": {
            "overlay_confirmed": "repro match AND kept PF>base AND dropped expR<kept expR "
                                 "AND kept block-expR-CI95-low>0 AND kept fold PF>=1.0 in >=5/6",
            "partial": "repro match AND kept PF>base but >=1 of the rest fails",
            "not_confirmed": "otherwise"},
        "reproduction": repro,
        "base_metrics_oos": base_oos, "kept_metrics_oos": kept, "dropped_metrics_oos": dropped,
        "full_history_secondary": {"base": base_full, "kept": mm(keep_all), "dropped": mm(drop_all)},
        "dropped_analysis": {
            "n_dropped": len(drop), "share_of_base_oos": round(len(drop) / max(1, len(oos_rows)), 4),
            "dropped_wr": dropped.get("wr"), "dropped_pf": dropped.get("pf"),
            "dropped_expR": dropped.get("exp_R"),
            "worst5_dropped_R": round(float(np.sort(pnl_d)[-5:].sum()), 2) if len(pnl_d) else None},
        "kept_breakdowns": bucket_pack(s, ind, keep),
        "dropped_breakdowns_regime_session": {
            "regime": {("r%d" % rr): mm([r for r in drop if r[12] == rr]) for rr in (0, 1, 2)},
            "session": {("s%d" % ss): mm([r for r in drop if r[14] == ss]) for ss in (0, 1, 2, 3)}},
        "kept_cot_z_buckets": cot_buckets(keep, sreg["symbol"]),
        "ema_variants_informational_only": ema_variants(oos_rows, h1),
        "kept_bootstrap_ci": boot, "kept_streaks": streaks(pnl_k), "kept_folds": fld,
        "criteria": crit, "verdict": v, "runtime_s": round(time.time() - t0, 1),
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("VERDICT (pre-declared): %s" % v)
    log("written %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()
