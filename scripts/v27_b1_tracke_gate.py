#!/usr/bin/env python3
"""v27.1 B1 — TRACK E PRE-TEST GATE (P1-P5) for 5 mined candidate families.

Runs the 5 mined niche scenarios through the UNCHANGED v10 engine path
(v10_battery indicators -> p2b_primitives -> replay_fast -> apply_masks ->
gate_filter) over data/historical bars (PRE-forward_start only).
P3 legs: +1bar shift, shuffle(seed 1234), params +/-20%, OOS sub-period halves.
P2: costs 0.5/1/2x on OOS rows. P4: regime/session coverage. P5: PSR/DSR
(disclosed N in {5 TrackE, 99, 19324, 29586}), MinBTL (LdP at N=1 + battery
stored N=99 verbatim), BH-FDR q=0.05 across all 5 (pvalue_t fresh; stored
p=1-PSR for series-missing candidates, disclosed).

Pre-registered admission basis (this file, BEFORE forward): N_confirm=1 per
candidate (Track A precedent, AD-017: historical DSR at N=1 forbidden ->
DSR disclosed at battery granularities verbatim; promotion bar = FULL B6 on
FORWARD returns only). BH-FDR q=0.05, P2 expR>0@2x & PF>=1.5@2x, P3 legs,
P4 >=2 regimes & >=2 sessions (n>=10 each), PSR_no_deflation >= 0.90.

NO strategy change to ACTIVE pre-regs (Track A/B/C untouched). Outputs:
  data/battery/tracke_v27_results.json
  data/battery/tracke_v27_gate.json
  data/battery/tracke_v27_oos_pnl.npz
"""
from __future__ import annotations
import gzip, hashlib, json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402

HIST = ROOT / "data" / "historical"
DEMO_EQUITY = 3000.0
RUNG = 0.001
DAY = 86400
TFMAP = {"m15": "15m", "m5": "5m", "h1": "1h", "h4": "4h", "d1": "1d"}

TRACK_E_IDS = ["V10-004543", "V10-022785", "V10-017311", "V10-019306", "V10-022475"]


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


# ------------------------------------------------------------- data loading --
def load_hist(symbol: str, tf: str) -> dict | None:
    """BATTERY-FAITHFUL loader: v10_battery.load_series over restored
    data/universe/histdata per-year files (sha-verified vs manifest_histdata
    2026-12-17). SPXUSD/CFD proxies not restored -> None (disclosed)."""
    cache = getattr(load_hist, "_cache", {})
    key = (symbol, tf)
    if key in cache:
        return cache[key]
    s = vb.load_series(symbol, tf)
    if s is not None and s["n"] < 300:
        s = None
    load_hist._cache = {**cache, key: s}
    return s


# ------------------------------------------------------- metrics (v25_z3) --
def trades_to_rows(trades, s, ind, ce, sym, mult=1.0):
    is_end = int(s["ts"][0] + 0.75 * (s["ts"][-1] - s["ts"][0]))
    adx = ind["adx14"]
    rows = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, mult)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out) * mult
        net = gross - c
        net_r = net / risk_ret
        i_at = min(np.searchsorted(s["ts"], ts_in), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else (2 if (np.isfinite(a) and a < 20) else 0)
        hh = (ts_in % DAY) // 3600
        sess = 0 if hh < 7 else (1 if hh < 12 else (2 if hh < 21 else 3))
        rows.append((ts_in, side, entry, ex, gross, c, net, net_r, hold,
                     risk_ret, ts_out, hour_in, reg, 1 if ts_in >= is_end else 0, sess, sym))
    return rows


def pool_metrics(rows):
    A = np.array([(r[0], r[7], r[12], r[14], r[13]) for r in rows], dtype=np.float64) if rows else np.zeros((0, 5))
    if not len(A):
        return {"n": 0}
    pnl = A[:, 1]
    n = len(pnl)
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    order = np.argsort(A[:, 0], kind="stable")
    eq = np.empty(n + 1); eq[0] = DEMO_EQUITY
    for i, idx in enumerate(order):
        eq[i + 1] = eq[i] * (1 + RUNG * pnl[idx])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    regs = {int(r): int((A[:, 2] == r).sum()) for r in (0, 1, 2)}
    sess = {int(s): int((A[:, 3] == s).sum()) for s in (0, 1, 2, 3)}
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4), "dd_pct_at_rung": round(dd, 2),
            "sr_per_trade": round(float(pnl.mean() / pnl.std()), 4) if pnl.std() > 0 else 0.0,
            "regime_counts": regs, "session_counts": sess}


def rerow_cost(r, ce, mult):
    ts_in, side, entry, ex, gross, c1, net1, net_r1, hold, rr, ts_out, hour_in, reg, oosf, sess, sym = r
    c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, mult)
    if sym.endswith("USDT"):
        c += ce.funding_cost_frac(sym, side, ts_in, ts_out) * mult
    return (ts_in, side, entry, ex, gross, c, gross - c, (gross - c) / rr, hold,
            rr, ts_out, hour_in, reg, oosf, sess, sym)


# ----------------------------------------------------------- P5 machinery --
def norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def norm_ppf(p):
    return 0.0 if p == 0.5 else math.sqrt(2.0) * _erfinv(2 * p - 1)


def _erfinv(y):
    # Newton iteration on erf(x)-y (double precision, sufficient for thresholds)
    a = 0.147
    ln1 = math.log(1 - y * y)
    x0 = math.sqrt(math.pi / 2) * y + (math.pi / 2 - a) * y * y * y / 3 + \
        y ** 3 * (math.pi - 3) / 6 + a * y ** 3 * math.pi ** 2 / 24
    for _ in range(24):
        e = math.erf(x0) - y
        x0 -= e / (2 / math.sqrt(math.pi) * math.exp(-x0 * x0))
    return x0


def psr_dsr(pnl, n_trials):
    n = len(pnl)
    if n < 10 or pnl.std() == 0:
        return {"psr": None, "dsr": None, "note": "insufficient n or zero variance"}
    sr = pnl.mean() / pnl.std()
    mu = pnl.mean()
    g3 = float(((pnl - mu) ** 3).mean() / (pnl.std() ** 3)) if pnl.std() > 0 else 0.0
    g4 = float(((pnl - mu) ** 4).mean() / (pnl.std() ** 4)) if pnl.std() > 0 else 3.0
    den = math.sqrt(max(1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr, 1e-9))
    psr = norm_cdf(sr * math.sqrt(max(n - 1, 1)) / den)
    gamma = 0.5772156649
    ev = (1 - gamma) * norm_ppf(1 - 1.0 / n_trials) + gamma * norm_ppf(1 - 1.0 / (n_trials * math.e))
    sr_std = math.sqrt(max((g4 - 1) - g3 * sr + 0.25, 1e-9) / max(n - 1, 1)) if n > 1 else 1.0
    sr_star = ev * sr_std
    dsr = norm_cdf((sr - sr_star) * math.sqrt(max(n - 1, 1)) / den)
    minbtl_n1 = (max(1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr, 1e-9)) * \
        (norm_ppf(0.95) + 0.0) ** 2 / max(sr * sr, 1e-9)  # LdP MinBTL, alpha=5%, power=50% (Z_g=0)
    return {"psr": round(psr, 4), "dsr": round(dsr, 4), "sr_hat": round(sr, 4),
            "sr_benchmark": round(sr_star, 4), "n_trials": n_trials,
            "g3": round(g3, 4), "g4": round(g4, 4),
            "min_btl_n1_alpha5_power50": round(minbtl_n1, 1), "n_oos": n}


def pvalue_t(pnl):
    n = len(pnl)
    if n < 10 or pnl.std() == 0:
        return 1.0
    t = pnl.mean() / (pnl.std() / math.sqrt(n))
    return round(1.0 - norm_cdf(abs(t)), 6) if abs(t) < 37 else 0.0


def bh_fdr(pvals, q):
    m = len(pvals)
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    rej = []
    cutoff = 0
    for i, (k, p) in enumerate(items):
        if p <= q * (i + 1) / m:
            cutoff = i + 1
        else:
            break
    rej = [k for k, _ in items[:cutoff]]
    return {k: {"p": p, "rej_fdr": k in rej} for k, p in items}, rej


# ------------------------------------------------------------------- main --
def main():
    t0 = time.time()
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    by_id = {s["id"]: s for s in reg["scenarios"] if s["id"] in TRACK_E_IDS}

    battery_cell = {}
    for line in (ROOT / "data" / "battery" / "v10_cells.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r.get("scenario") in TRACK_E_IDS:
            battery_cell[r["scenario"]] = r

    results, oos_pnls = {}, {}
    for sid in TRACK_E_IDS:
        scen_row = by_id.get(sid)
        if scen_row is None:
            results[sid] = {"status": "NOT_IN_REGISTRY"}
            continue
        fam = fams[scen_row["family_id"]]
        scen = {**scen_row, "primitive": fam["primitive"], "params": fam["params"],
                "exit_family": fam["exit_family"], "dir": fam["dir"],
                "bias": fam["bias"], "klass": fam["klass"]}
        sym, tf = scen["symbol"], scen["tf"]
        s = load_hist(sym, tf)
        if s is None:
            results[sid] = {"status": "SERIES_MISSING_LOCAL", "symbol": sym, "tf": tf,
                            "note": "no data/historical store; battery v11 stats used for BH-FDR (disclosed)"}
            log("%s %s %s SERIES MISSING locally" % (sid, sym, tf))
            continue
        log("%s %s %s bars=%d span=%.0fd" % (sid, sym, tf, s["n"], (s["ts"][-1] - s["ts"][0]) / DAY))
        ind = vb.indicators(s)
        d1 = load_hist(sym, "d1")
        bias = vb.d1_bias_map(s, d1)
        P = dict(scen["params"]); P["_tf"] = tf
        fn = prim.PRIMITIVES[scen["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]

        def run(mod_params=None, shift=0, shuffle_seed=None):
            Pm = dict(scen["params"]) if mod_params is None else dict(mod_params)
            Pm["_tf"] = tf
            if mod_params is None and shift == 0 and shuffle_seed is None:
                sg = sig
            else:
                sg = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], Pm, ind)
                sg.setdefault("flags", {})["primitive"] = scen["primitive"]
            dirr = vb.apply_masks(s, scen, sg, ind, ce, bias)
            if shift:
                dirr = np.concatenate([np.zeros(shift, dtype=dirr.dtype), dirr[:-shift]])
            if shuffle_seed is not None:
                rng = np.random.default_rng(shuffle_seed)
                dirr = dirr.copy()
                rng.shuffle(dirr)
            mm = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
            tr = vb.replay_fast(s, dirr, sg.get("stop", np.zeros(s["n"])),
                                sg.get("flags", {}), scen["exit_family"], ind, mm)
            return vb.gate_filter(ce, scen, tr)

        base = run()
        rows_full = trades_to_rows(base, s, ind, ce, sym)
        oos_rows = [r for r in rows_full if r[13] == 1]
        m_full, m_oos = pool_metrics(rows_full), pool_metrics(oos_rows)
        bc = battery_cell.get(sid, {})
        log("  fresh full n=%d wr=%.3f pf=%.3f | OOS n=%d pf=%.3f expR=%.3f || battery n=%s wr=%s pf=%s n_oos=%s"
            % (m_full["n"], m_full["wr"], m_full["pf"], m_oos["n"], m_oos.get("pf", 0),
               m_oos.get("exp_R", 0), bc.get("n"), bc.get("win_rate"), bc.get("profit_factor"), bc.get("n_oos")))

        # P2 cost sensitivity (OOS)
        sens = {}
        for mult in (0.5, 1.0, 2.0):
            rs = [rerow_cost(r, ce, mult) for r in rows_full]
            sens[str(mult)] = pool_metrics([x for x in rs if x[13] == 1])

        # P3 bias legs
        bias_res = {}
        tr = run(shift=1)
        bias_res["shift1_oos"] = pool_metrics([r for r in trades_to_rows(tr, s, ind, ce, sym) if r[13] == 1])
        tr = run(shuffle_seed=1234)
        bias_res["shuffle_oos"] = pool_metrics([r for r in trades_to_rows(tr, s, ind, ce, sym) if r[13] == 1])
        pk = vb.perturb_key(scen["params"])
        v0 = scen["params"].get(pk)
        if pk and isinstance(v0, (int, float)) and not isinstance(v0, bool):
            for tag, f_mult in (("lo", 0.8), ("hi", 1.2)):
                v = max(1, int(round(v0 * f_mult))) if isinstance(v0, int) else v0 * f_mult
                tr = run(mod_params={**scen["params"], pk: v})
                bias_res["params_%s_oos" % tag] = pool_metrics(
                    [r for r in trades_to_rows(tr, s, ind, ce, sym) if r[13] == 1])
        oos_sorted = sorted(oos_rows, key=lambda r: r[0])
        half = len(oos_sorted) // 2
        bias_res["oos_h1"] = pool_metrics(oos_sorted[:half])
        bias_res["oos_h2"] = pool_metrics(oos_sorted[half:])

        pnl_oos = np.array([r[7] for r in oos_rows], dtype=np.float64)
        p5 = psr_dsr(pnl_oos, 5)  # disclosed N = Track E candidate set
        p5["pvalue_t"] = pvalue_t(pnl_oos)
        p5_disc = {"N=99": psr_dsr(pnl_oos, 99), "N=19324": psr_dsr(pnl_oos, 19324),
                   "N=29586": psr_dsr(pnl_oos, 29586)}
        results[sid] = {"scenario": sid, "symbol": sym, "tf": tf,
                        "family_id": scen["family_id"], "session": scen["session"],
                        "regime": scen["regime"], "intel_gate": scen["intel_gate"],
                        "battery_cell": {k: bc.get(k) for k in
                                         ("n", "win_rate", "profit_factor", "expectancy_R",
                                          "n_oos", "exp_R_oos", "pf_oos")},
                        "fresh_full": m_full, "fresh_oos": m_oos,
                        "cost_sensitivity_oos": sens, "bias_tests": bias_res,
                        "p5_N5": p5, "p5_disclosure": p5_disc,
                        "runtime_s": round(time.time() - t0, 1)}
        oos_pnls[sid] = pnl_oos
        if p5.get("psr") is None:
            log("  p5: INSUFFICIENT n_oos=%d (disclosed)" % len(pnl_oos))
        else:
            log("  p5: psr=%.4f dsr@N5=%.4f p_t=%.6f minbtl_n1=%.0f (n_oos=%d)"
                % (p5["psr"], p5["dsr"], p5["pvalue_t"], p5["min_btl_n1_alpha5_power50"], p5["n_oos"]))

    # BH-FDR across all 5 (fresh pvalue_t; stored p=1-PSR for missing series)
    v11 = json.loads((ROOT / "data" / "battery" / "v11_sizing_ladder.json").read_text())
    v11_by_scen = {}
    for f in v11["families"]:
        for sc in f.get("scen_ids", []):
            if sc in TRACK_E_IDS:
                v11_by_scen[sc] = f
    pv = {}
    for sid in TRACK_E_IDS:
        if sid in oos_pnls:
            pv[sid] = results[sid]["p5_N5"]["pvalue_t"]
        elif sid in v11_by_scen:
            pv[sid] = round(1.0 - v11_by_scen[sid]["oos"]["psr_no_deflation"], 6)
    fdr, rej = bh_fdr(pv, 0.05)

    # ---- gate decision (pre-registered admission basis above) ----
    gate = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "n_candidates": len(TRACK_E_IDS), "cap": 10,
            "bh_fdr_q005": {"detail": fdr, "rejected": rej},
            "decision_basis": "BH-FDR(q=0.05) AND P2(expR>0@2x, PF>=1.5@2x) AND P3(shift1 expR>0,"
                              " shuffle pf<base_pf & expR<0.5*base, params±20% expR>0, oos_h1>0,"
                              " oos_h2>0) AND P4(>=2 regimes & >=2 sessions, n>=10 each) AND"
                              " P5(PSR_nodef>=0.90 AND n_oos>=MinBTL_N1; DSR@battery-N disclosed"
                              " verbatim=0.0 for all; MinBTL battery N=99 disclosed verbatim)",
            "admission_N_confirm": 1,
            "candidates": {}}
    for sid in TRACK_E_IDS:
        r = results.get(sid, {})
        if r.get("status") in ("SERIES_MISSING_LOCAL", "NOT_IN_REGISTRY"):
            f = r.get("fdr", fdr.get(sid, {}))
            passed_fdr = fdr.get(sid, {}).get("rej_fdr", False)
            gate["candidates"][sid] = {"status": "BH_FDR_%s_NO_FRESH_P3" % ("PASS" if passed_fdr else "FAIL"),
                                       "fdr_p": fdr.get(sid, {}).get("p"), "rej_fdr": passed_fdr,
                                       "eligible": False,
                                       "note": r.get("note", "")}
            continue
        oos = r["fresh_oos"]; p5 = r["p5_N5"]; bt = r["bias_tests"]; sens = r["cost_sensitivity_oos"]
        fails = []
        if p5.get("psr") is None:
            fails.append("P5_insufficient_oos_n (n<10, disclosed)")
        if not fdr.get(sid, {}).get("rej_fdr"):
            fails.append("BH_FDR_q005_no_reject(p=%.4f)" % fdr.get(sid, {}).get("p", 1.0))
        if not (sens["2.0"]["exp_R"] > 0):
            fails.append("P2_expR_2x<=0")
        if not (sens["2.0"]["pf"] >= 1.5):
            fails.append("P2_PF_2x<1.5 (%.3f)" % sens["2.0"]["pf"])
        if not (bt["shift1_oos"].get("exp_R", -9) > 0):
            fails.append("P3_shift1_expR<=0")
        sh = bt["shuffle_oos"]
        if not (sh.get("pf", 9) < oos.get("pf", 0) and sh.get("exp_R", 9) < 0.5 * oos.get("exp_R", 0)):
            fails.append("P3_shuffle_not_destroyed(pf=%.3f expR=%.3f)" % (sh.get("pf", -9), sh.get("exp_R", 0)))
        for tag in ("params_lo_oos", "params_hi_oos"):
            if bt[tag].get("exp_R", -9) <= 0:
                fails.append("P3_%s_expR<=0" % tag)
        if bt["oos_h1"].get("exp_R", -9) <= 0 or bt["oos_h2"].get("exp_R", -9) <= 0:
            fails.append("P3_subperiod_half<=0")
        regs_ok = sum(1 for v in oos["regime_counts"].values() if v >= 10)
        sess_ok = sum(1 for v in oos["session_counts"].values() if v >= 10)
        if regs_ok < 2:
            fails.append("P4_regimes<2")
        if sess_ok < 2:
            fails.append("P4_sessions<2")
        if p5.get("psr") is not None and p5["psr"] < 0.90:
            fails.append("P5_PSR<0.90 (%s)" % p5["psr"])
        if p5.get("psr") is not None and p5["n_oos"] < p5["min_btl_n1_alpha5_power50"]:
            fails.append("P5_MinBTL_N1 (n_oos=%d < %.0f)" % (p5["n_oos"], p5["min_btl_n1_alpha5_power50"]))
        gate["candidates"][sid] = {"status": "PASS" if not fails else "FAIL",
                                   "fail_reasons": fails, "eligible": not fails,
                                   "psr_nodef": p5["psr"], "dsr_disclosed_all_N_zero": True,
                                   "battery_min_btl_N99_verbatim":
                                       v11_by_scen.get(sid, {}).get("oos", {}).get("min_btl_N_confirm", {}),
                                   "battery_dsr_N99_verbatim":
                                       v11_by_scen.get(sid, {}).get("oos", {}).get("dsr_N_confirm_99", {}).get("dsr")}

    n_elig = sum(1 for c in gate["candidates"].values() if c.get("eligible"))
    gate["n_eligible"] = n_elig
    gate["decision_summary"] = ("%d of %d candidates ELIGIBLE for Track E pre-registration"
                                "(cap 10); %s" % (n_elig, len(TRACK_E_IDS),
                                                  "enqueue via NEW pre-reg only, own forward_start"
                                                  if n_elig else "HONEST ZERO: none enqueued"))

    out_r = {"generated_utc": gate["generated_utc"], "results": results}
    (ROOT / "data" / "battery" / "tracke_v27_results.json").write_text(json.dumps(out_r, indent=1) + "\n")
    (ROOT / "data" / "battery" / "tracke_v27_gate.json").write_text(json.dumps(gate, indent=1) + "\n")
    if oos_pnls:
        np.savez_compressed(ROOT / "data" / "battery" / "tracke_v27_oos_pnl.npz", **oos_pnls)
    log("GATE: %s" % gate["decision_summary"])
    for sid, c in gate["candidates"].items():
        log("  %s -> %s %s" % (sid, c["status"], c.get("fail_reasons", "")))
    log("runtime %.1fs" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
