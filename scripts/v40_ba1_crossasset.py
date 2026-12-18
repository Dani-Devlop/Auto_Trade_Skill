#!/usr/bin/env python3
"""v40 BA1 CROSS-ASSET STRUCTURE — executes the FROZEN pre-registration verbatim.

Reads data/preregistration/v40_ba1_prereg.json (committed BEFORE this run,
sha16 6f1a1100fe92c601 — asserted). Three declared stages:
  T  Track T lead-lag entry filter miner (108 declared tests, gate verbatim v36)
  S  Track S pair stat-arb cointegration scan (441 pairs / 882 tests, RESEARCH-ONLY)
  D2 lead-lag return correlation matrix (3528 declared diagnostic tests)
Output: data/battery/v40_ba1_crossasset.json. Research only; no orders; no executor changes.
"""
import bisect
import hashlib
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402 (pool_metrics, pvalue_t)
import v35_ab1_walkforward as ab1   # noqa: E402 (registry_rows, SCENS)
import v34_z2_mine as mz            # noqa: E402 (load_crypto)

PREREG = ROOT / "data" / "preregistration" / "v40_ba1_prereg.json"
OUT = ROOT / "data" / "battery" / "v40_ba1_crossasset.json"
IS_FRAC = 0.75
EMBARGO = 48
ZWIN = 96
TIMESTOP = 480


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def ret_over(series_ts, series_c, ts, k):
    j = bisect.bisect_right(series_ts, ts) - 1
    i = j - k
    if j < 0 or i < 0:
        return None
    c0, c1 = series_c[i], series_c[j]
    if c0 == 0:
        return None
    return float(c1 / c0 - 1.0)


def load_any(sym, tf="h1"):
    if sym.endswith("USDT"):
        s = mz.load_crypto(sym, tf)
        if s is not None:
            return s
    return vb.load_series(sym, tf)


def leg_cost(ce, sym, entry, t0, t1):
    """Engine cost; unmapped crypto fallback = t1_alt tier (prereg amendment 1)."""
    try:
        return ce.trade_cost_frac(sym, entry, t0, t1, 1.0)
    except KeyError:
        tier = ce.crypto["t1_alt"]
        return (2 * tier["taker_per_side"] + 2 * tier["slip_per_side"]) * 1.0


def nw_t_stat(x, y, lags=8):
    """HAC(Bartlett, lags) t-stat for OLS slope of y on x (numpy, no intercept adj)."""
    n = len(x)
    if n < 100:
        return None, None
    xm, ym = x - x.mean(), y - y.mean()
    vx = float(xm @ xm)
    if vx <= 0:
        return None, None
    b = float(xm @ ym) / vx
    e = ym - b * xm
    s = xm * e
    S = float(s @ s)
    for l in range(1, lags + 1):
        w = 1.0 - l / (lags + 1.0)
        S += 2.0 * w * float(s[l:] @ s[:-l])
    var = S / (vx * vx)
    if var <= 0:
        return None, None
    t = b / math.sqrt(var)
    return b, t


# --------------------------------------------------------------------- T ---
def stage_t(prereg, ce):
    leads = {}
    for sym in prereg["track_t"]["leads"]:
        s = load_any(sym, "h1")
        leads[sym] = s
        log("T lead %s: %s" % (sym, "n=%d" % s["n"] if s is not None else "MISSING"))
    bases = {}
    for sid in prereg["track_t"]["bases_registry"]:
        rows_all = ab1.registry_rows(sid)
        oos = [r for r in rows_all if r[13] == 1]
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": oos, "symbol": sc["symbol"], "tf": sc["tf"],
                      "rows_all": rows_all}
        log("T base %s %s %s: all=%d oos=%d" % (sid, sc["symbol"], sc["tf"],
                                                len(rows_all), len(oos)))
    # build declared combos with AE4 exclusions
    exc = {("XAUUSD", "V10-024378"), ("XAUUSD", "V10-017850"),
           ("XAGUSD", "V10-017853"), ("XAGUSD", "V10-002209"),
           ("XAGUSD", "V10-005713"), ("XAGUSD", "V10-016567")}
    hyps = []
    for lead in prereg["track_t"]["leads"]:
        for base in prereg["track_t"]["bases_registry"]:
            if (lead, base) in exc:
                continue
            for k in prereg["track_t"]["ks"]:
                hyps.append({"id": "T-%s-%s-k%d" % (lead, base, k),
                             "lead": lead, "base": base, "k": k})
    assert len(hyps) == prereg["track_t"]["n_declared"], \
        "declared %d != built %d" % (prereg["track_t"]["n_declared"], len(hyps))
    log("T hypotheses: %d (declared %d)" % (len(hyps), prereg["track_t"]["n_declared"]))
    trials = []
    for h in hyps:
        b = bases[h["base"]]
        base_oos = b["rows_oos"]
        base_m = mm(base_oos)
        if not base_oos or leads[h["lead"]] is None:
            trials.append({"id": h["id"], "error": "base_or_lead_missing"})
            continue
        src = leads[h["lead"]]
        keep, drops = [], 0
        for r in base_oos:
            v = ret_over(src["ts"], src["c"], r[0], h["k"])
            if v is None:
                drops += 1
                continue
            if (1 if r[1] == 1 else -1) * v > 0:
                keep.append(r)
        fm = mm(keep)
        t = {"id": h["id"], "lead": h["lead"], "base": h["base"], "k": h["k"],
             "base_symbol": b["symbol"], "tf": b["tf"],
             "base_oos": base_m, "filt_oos": fm, "feature_drops": drops}
        legs = {}
        if fm.get("n"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in keep]
            legs["cost2x"] = mm(rows_2x)
            rng = np.random.default_rng(prereg["shuffle_seed"])
            perm = rng.permutation(len(base_oos))
            fake = np.zeros(len(base_oos), dtype=bool)
            fake[perm[:len(keep)]] = True
            legs["shuffle"] = mm([r for r, f in zip(base_oos, fake) if f])
            pnl = np.array([r[7] for r in keep], dtype=np.float64)
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
        t["legs"] = legs
        f, bs = fm, base_m
        c2x, shuf = legs.get("cost2x", {}), legs.get("shuffle", {})
        gate = False
        if (f.get("n", 0) and bs.get("pf") not in (None, 0)):
            gate = (f["n"] >= 50 and (f.get("pf") or 0) >= 1.5
                    and (f.get("pf") or 0) >= 1.2 * bs["pf"]
                    and (f.get("dd_pct_at_rung") or 99) <= 15.0
                    and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
                    and ((shuf.get("pf") or 9) < (f.get("pf") or 0))
                    and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
        t["gate_pass"] = bool(gate)
        fails = []
        if f.get("n", 0) and bs.get("pf"):
            if f["n"] < 50: fails.append("n<50")
            if (f.get("pf") or 0) < 1.5: fails.append("pf<1.5")
            if (f.get("pf") or 0) < 1.2 * bs["pf"]: fails.append("pf<1.2x_base")
            if (f.get("dd_pct_at_rung") or 99) > 15.0: fails.append("dd>15")
            if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
            if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
            if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)): fails.append("shuffle>=filt")
            if t.get("pvalue_t") is None: fails.append("p_t:none")
            elif t["pvalue_t"] > 0.05: fails.append("p_t>0.05")
        t["failing_legs"] = fails
        trials.append(t)
        log("T %-30s filt n=%-4s pf=%-8s base pf=%-8s pass=%s %s"
            % (h["id"], fm.get("n"), fm.get("pf"), bs.get("pf"), t["gate_pass"],
               ",".join(fails[:3])))
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    m = len(valid)
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(m, 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = bool(i <= k)
    for t in trials:
        t.setdefault("bh_reject", False)
    survivors = [t for t in trials if t["gate_pass"] and t["bh_reject"]]
    near = [t for t in trials if (not t["gate_pass"]) and len(t.get("failing_legs", [])) == 1]
    log("T BH: %d valid, k=%d, survivors=%d, near-miss(1 leg)=%d" % (m, k, len(survivors), len(near)))
    return {"n_evaluated": len(trials), "bh": {"n_valid": m, "bh_rejected_rank": k},
            "survivors": survivors, "near_misses_one_leg": near, "trials": trials}


# --------------------------------------------------------------- panels ----
def panel_grid(syms, tf):
    """Load panel series, build inner-join ts grid matrix of log prices."""
    ser = {}
    for sym in syms:
        s = load_any(sym, tf)
        if s is not None and s["n"] > 3000:
            ser[sym] = s
    ref = None
    for sym, s in ser.items():
        if ref is None or len(s["ts"]) > len(ref):
            ref = s["ts"] if ref is None or len(s["ts"]) > len(ref) else ref
    # greedy: use the union of pairwise inner joins via common set of timestamps
    common = None
    for sym, s in ser.items():
        st = set(s["ts"].tolist())
        common = st if common is None else (common & st)
    ts = np.array(sorted(common), dtype=np.int64)
    lp = {}
    for sym, s in ser.items():
        pos = np.searchsorted(s["ts"], ts)
        lp[sym] = np.log(s["c"][pos])
    return ser, ts, lp


def stage_s(prereg, ce):
    out = {"pairs": [], "skipped_overlap": 0, "spass": []}
    panels = [("fx_metals", prereg["track_s"]["panel_fx_metals_h1"], "h1"),
              ("crypto", prereg["track_s"]["panel_crypto_h1"], "h1")]
    from statsmodels.tsa.stattools import coint as eg_coint
    from statsmodels.tsa.vector_ar.vecm import coint_johansen
    for pname, syms, tf in panels:
        ser, ts, lp = panel_grid(syms, tf)
        log("S panel %s: %d syms, common grid %d bars" % (pname, len(ser), len(ts)))
        sy = sorted(ser.keys())
        for ii in range(len(sy)):
            for jj in range(ii + 1, len(sy)):
                a, b = sy[ii], sy[jj]
                n_common = len(ts)
                if n_common / max(ser[a]["n"], ser[b]["n"]) < 0.70:
                    out["skipped_overlap"] += 1
                    continue
                cut = int(0.70 * n_common)
                if cut < 3000 or n_common - cut < 1000:
                    out["skipped_overlap"] += 1
                    continue
                ya, yb = lp[a], lp[b]
                tr_a, tr_b = ya[:cut], yb[:cut]
                te_a, te_b = ya[cut + EMBARGO:], yb[cut + EMBARGO:]
                rec = {"panel": pname, "y": a, "x": b, "n_common": n_common}
                try:
                    _, peg, _ = eg_coint(tr_a, tr_b, trend="c", autolag="aic")
                    rec["eg_p_train"] = float(peg)
                    jres = coint_johansen(np.column_stack([tr_a, tr_b]), 0, 1)
                    rec["johansen_trace_reject_5pct"] = bool(jres.lr1[0] > jres.cvt[0, 1])
                except Exception as e:
                    rec["error"] = "%s: %s" % (type(e).__name__, str(e)[:80])
                    out["pairs"].append(rec)
                    continue
                beta = float(np.polyfit(tr_b, tr_a, 1)[0])
                s_full = ya - beta * yb
                sig_tr = float(np.std(s_full[:cut]))
                # causal rolling z
                n_all = len(s_full)
                z = np.full(n_all, np.nan)
                cs = np.cumsum(s_full)
                cs2 = np.cumsum(s_full * s_full)
                w0 = np.concatenate([[0.0], cs])
                w2 = np.concatenate([[0.0], cs2])
                i_idx = np.arange(ZWIN, n_all)
                m_i = (w0[i_idx] - w0[i_idx - ZWIN]) / ZWIN
                v_i = (w2[i_idx] - w2[i_idx - ZWIN]) / ZWIN - m_i ** 2
                sd_i = np.sqrt(np.maximum(v_i, 1e-18))
                z[ZWIN:] = (s_full[i_idx] - m_i) / sd_i
                te0 = cut + EMBARGO
                rows = []
                posn = te0
                n_te = len(te_a)
                while posn < n_all - 1:
                    zi = z[posn]
                    if not np.isfinite(zi):
                        posn += 1
                        continue
                    if abs(zi) < 2.0:
                        posn += 1
                        continue
                    side = 1 if zi <= -2.0 else -1
                    entry_i = posn
                    s_entry = s_full[entry_i]
                    exit_i = None
                    kk = posn + 1
                    while kk < n_all:
                        zk = z[kk]
                        if not np.isfinite(zk):
                            kk += 1
                            continue
                        if side * zk >= 0.25 or abs(zk) >= 4.0 or (kk - entry_i) >= TIMESTOP:
                            exit_i = kk
                            break
                        kk += 1
                    if exit_i is None:
                        exit_i = n_all - 1
                    pnl = side * (s_full[exit_i] - s_entry)
                    t_in, t_out = int(ts[entry_i]), int(ts[exit_i])
                    cy = leg_cost(ce, a, float(np.exp(ya[entry_i])), t_in, t_out)
                    cx = leg_cost(ce, b, float(np.exp(yb[entry_i])), t_in, t_out)
                    cost = cy + cx
                    rr = 2.0 * sig_tr if sig_tr > 0 else None
                    if rr is None or rr <= 0:
                        break
                    net_r = (pnl - cost) / rr
                    rows.append((t_in, side, s_entry, s_full[exit_i], pnl, cost,
                                 pnl - cost, net_r, exit_i - entry_i, rr, t_out,
                                 int(t_in % 86400 // 3600), 0, 1, 0, "%s-%s" % (a, b)))
                    posn = exit_i + 1
                pm = mm(rows)
                rec["test_sim"] = pm
                spass = bool(pm.get("n", 0) >= 20 and (pm.get("pf") or 0) >= 1.5
                             and (pm.get("exp_R") or 0) > 0
                             and (pm.get("dd_pct_at_rung") or 99) <= 15.0)
                rec["spass_research_only"] = spass
                if spass:
                    out["spass"].append(rec)
                out["pairs"].append(rec)
            # progress
            log("S panel %s: y=%s done (%d pairs recorded)" % (pname, a, len(out["pairs"])))
    return out


def stage_d2(prereg):
    res = {}
    panels = [("fx_metals", prereg["track_s"]["panel_fx_metals_h1"]),
              ("crypto", prereg["track_s"]["panel_crypto_h1"])]
    for pname, syms in panels:
        ser, ts, lp = panel_grid(syms, "h1")
        sy = sorted(ser.keys())
        rts = {}
        for sym in sy:
            rts[sym] = np.diff(lp[sym])
        # lag: y at t+L vs x at t  (x leads y)
        trials = []
        rng = np.random.default_rng(prereg["shuffle_seed"])
        for x in sy:
            for y in sy:
                if x == y:
                    continue
                rx, ry = rts[x], rts[y]
                n = len(rx)
                for L in prereg["matrix_d2"]["lags_h1"]:
                    xi = rx[:n - L]
                    yi = ry[L:]
                    ok = np.isfinite(xi) & np.isfinite(yi)
                    xi, yi = xi[ok], yi[ok]
                    if len(xi) < 1000:
                        continue
                    r = float(np.corrcoef(xi, yi)[0, 1])
                    b, t = nw_t_stat(xi, yi, lags=8)
                    trials.append({"panel": pname, "lead": x, "lag": L, "follow": y,
                                   "corr": round(r, 5),
                                   "t_nw": round(t, 3) if t is not None else None,
                                   "n": int(len(xi))})
        # BH-FDR within panel (one-sided upper tail t; two declared tails handled via |t|)
        from math import erf
        def pval_two_sided(tt):
            z = abs(tt)
            return 2.0 * (0.5 * (1.0 + erf(z / math.sqrt(2.0))) if z < 37 else 1.0)
        cands = [tr for tr in trials if tr["t_nw"] is not None]
        for tr in cands:
            tr["p"] = pval_two_sided(tr["t_nw"])
        cands.sort(key=lambda d: d["p"])
        m = len(cands)
        k = 0
        for i, tr in enumerate(cands, 1):
            if tr["p"] <= 0.05 * i / max(m, 1):
                k = i
        for i, tr in enumerate(cands, 1):
            tr["bh_reject"] = bool(i <= k)
            tr["bh_rank"] = i
        surv = [tr for tr in cands if tr["bh_reject"] and abs(tr["corr"]) > 0.02
                and abs(tr["t_nw"]) >= 3.0]
        # shuffle attribution on the top-20 by |t|
        top = sorted(cands, key=lambda d: -abs(d["t_nw"]))[:20]
        for tr in top:
            xi = rts[tr["lead"]][:len(rts[tr["lead"]]) - tr["lag"]]
            yi = rts[tr["follow"]][tr["lag"]:]
            ok = np.isfinite(xi) & np.isfinite(yi)
            xi, yi = xi[ok], yi[ok]
            null_t = []
            for _ in range(prereg["shuffle_draws_matrix"]):
                xp = rng.permutation(xi)
                r0 = float(np.corrcoef(xp[:len(yi)], yi)[0, 1])
                null_t.append(r0 * math.sqrt(len(yi)))
            tr["shuffle_p95_t"] = round(float(np.percentile(null_t, 95)), 3)
            tr["shuffle_beats_null"] = bool(abs(tr["t_nw"]) > tr["shuffle_p95_t"])
        res[pname] = {"n_syms": len(sy), "n_tests": len(trials),
                      "bh_rejected_rank": k, "n_valid": m,
                      "survivors_strict": surv,
                      "top20_shuffle_attributed": top}
        log("D2 panel %s: tests=%d BH k=%d strict survivors=%d" %
            (pname, len(trials), k, len(surv)))
    return res


def main():
    t0 = time.time()
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert psha == "6f1a1100fe92c601", "prereg hash changed after commit - ABORT (R10)"
    prereg = json.loads(PREREG.read_text())
    log("prereg sha16 %s verified" % psha)
    ce = vb.CostEngine()
    res_t = stage_t(prereg, ce)
    log("T done in %.0fs" % (time.time() - t0))
    res_s = stage_s(prereg, ce)
    log("S done in %.0fs" % (time.time() - t0))
    res_d2 = stage_d2(prereg)
    log("D2 done in %.0fs" % (time.time() - t0))
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "v40 BA1 CROSS-ASSET STRUCTURE (frozen prereg 6f1a1100fe92c601)",
           "prereg_sha16": psha,
           "track_t": res_t,
           "track_s": {"n_pairs_tested": len(res_s["pairs"]),
                       "n_skipped_overlap": res_s["skipped_overlap"],
                       "spass_research_only": res_s["spass"],
                       "top_by_eg_p": sorted([p for p in res_s["pairs"] if "eg_p_train" in p],
                                             key=lambda p: p["eg_p_train"])[:25],
                       "pairs": res_s["pairs"]},
           "matrix_d2": res_d2,
           "wall_seconds": round(time.time() - t0, 1)}
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s (%.0fs total)" % (OUT, time.time() - t0))
    for s in res_t["survivors"]:
        log("T SURVIVOR: %s filt n=%s pf=%s" % (s["id"], s["filt_oos"].get("n"),
                                                s["filt_oos"].get("pf")))
    for s in res_s["spass"]:
        log("S-PASS(research-only): %s/%s-%s n=%s pf=%s" %
            (s["panel"], s["y"], s["x"], s["test_sim"].get("n"), s["test_sim"].get("pf")))


if __name__ == "__main__":
    main()
