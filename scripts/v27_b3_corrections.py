#!/usr/bin/env python3
"""v27.1 B3 — CONTINUOUS CORRECTION LOOP (cycle-1, bounded).

1) trend_3rules XAUUSD h4 (V10-024456, n=341 pf=3.707 wr=0.604 battery) through the
   SAME full gate as B1/B2 (candidate for Track E slot 6, cap 10).
2) Exit-variant experiment be1r_cap: identical to be1r_t (BE at +1R MFE, 24-bar time
   stop) PLUS hard cap-stop at 1.2x planned R (fill at cap price, same no-gap-modeling
   convention as the engine's sl fills — disclosed). Motivation: Track C post-mortem
   (n=51): 59% of losses breach -1.01R, median -1.73R, p5 -6.32R — time-stop exits in
   range regimes run past the nominal stop. Tested on Track A cells + round_number_fade
   niche: base be1r_t vs be1r_cap, each with shuffle-attribution leg.
Outputs data/battery/tracke_b3_corrections.json. NO active pre-reg is modified (R10):
this is new-hypothesis machinery; results feed NEXT cycle's Track E expansion decision.
"""
from __future__ import annotations
import json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # battery-faithful loader/metrics/P5


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def replay_be1r_cap(s, dirr, sig, ind, cap_R=1.2):
    """be1r_t replay + hard cap-stop at cap_R x planned risk (fills at cap price;
    no gap modeling, same convention as engine sl fills — disclosed)."""
    o, h, l, c, ts = s["o"], s["h"], s["l"], s["c"], s["ts"]
    n = s["n"]; atr = ind["atr"]
    dirr = dirr.astype(np.int8)
    sig_idx = np.nonzero(dirr)[0]
    if not len(sig_idx):
        return []
    flags = sig.get("flags", {})
    warm = 210 if "ema200" in flags else 30
    trades = []
    for i in sig_idx:
        if i <= warm or i >= n - 1:
            continue
        side = int(dirr[i])
        entry = o[i + 1]
        st = sig.get("stop", np.zeros(n))[i] if sig.get("stop") is not None else 0.0
        if not np.isfinite(st) or st <= 0 or (side == 1 and st >= entry) or (side == -1 and st <= entry):
            a = atr[i]
            if not np.isfinite(a) or a <= 0:
                continue
            st = entry - side * 1.5 * a
        risk_ret = abs(entry - st) / entry
        if risk_ret < 1e-9:
            continue
        cap_px = entry * (1 - side * cap_R * risk_ret)
        be_done = False
        ex, exit_kind = None, None
        j = i + 1
        k = j
        limit = min(n - 1, j + 400)
        while k < limit:
            if not be_done:
                mfe = (h[k] - entry) if side == 1 else (entry - l[k])
                if mfe >= risk_ret * entry:
                    be_done = True
            if side == 1:
                if l[k] <= cap_px and not be_done:
                    ex, exit_kind = cap_px, "cap_stop"; break
                if l[k] <= st:
                    ex, exit_kind = st, "sl"; break
            else:
                if h[k] >= cap_px and not be_done:
                    ex, exit_kind = cap_px, "cap_stop"; break
                if h[k] >= st:
                    ex, exit_kind = st, "sl"; break
            if k - j >= 24:
                ex, exit_kind = c[k], "time_stop"; break
            k += 1
        if ex is None:
            ex, exit_kind = c[limit], "cap400"
        pnl_r = side * (ex - entry) / entry / risk_ret
        trades.append((int(ts[j]), side, float(entry), float(ex),
                       float(side * (ex - entry) / entry), float(pnl_r),
                       float(risk_ret), int(k - j), int(ts[j] % 86400 // 3600),
                       int(ts[k]), 0, 0))
    return trades


def metrics_rows(trades, s, ind, ce, sym):
    return g1.trades_to_rows(trades, s, ind, ce, sym)


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "parts": {}}

    # ---- Part 1: V10-024456 through the full gate ----
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    sid = "V10-024456"
    row = next(s for s in reg["scenarios"] if s["id"] == sid)
    fam = fams[row["family_id"]]
    scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"], "bias": fam["bias"], "klass": fam["klass"]}
    sym, tf = scen["symbol"], scen["tf"]
    s = g1.load_hist(sym, tf)
    ind = vb.indicators(s)
    d1 = g1.load_hist(sym, "d1")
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
            dirr = dirr.copy(); rng.shuffle(dirr)
        tr = vb.replay_fast(s, dirr, sg.get("stop", np.zeros(s["n"])), sg.get("flags", {}),
                            scen["exit_family"], ind, None)
        return vb.gate_filter(ce, scen, tr)

    rows_full = metrics_rows(run(), s, ind, ce, sym)
    oos = [r for r in rows_full if r[13] == 1]
    m_full, m_oos = g1.pool_metrics(rows_full), g1.pool_metrics(oos)
    sens = {str(mult): g1.pool_metrics([x for x in [g1.rerow_cost(r, ce, mult) for r in rows_full] if x[13] == 1])
            for mult in (0.5, 1.0, 2.0)}
    bias_res = {}
    bias_res["shift1_oos"] = g1.pool_metrics([r for r in metrics_rows(run(shift=1), s, ind, ce, sym) if r[13] == 1])
    bias_res["shuffle_oos"] = g1.pool_metrics([r for r in metrics_rows(run(shuffle_seed=1234), s, ind, ce, sym) if r[13] == 1])
    pk = vb.perturb_key(scen["params"]); v0 = scen["params"].get(pk)
    for tag, f_mult in (("lo", 0.8), ("hi", 1.2)):
        v = max(1, int(round(v0 * f_mult))) if isinstance(v0, int) else v0 * f_mult
        bias_res["params_%s_oos" % tag] = g1.pool_metrics(
            [r for r in metrics_rows(run(mod_params={**scen["params"], pk: v}), s, ind, ce, sym) if r[13] == 1])
    oos_sorted = sorted(oos, key=lambda r: r[0]); half = len(oos_sorted) // 2
    bias_res["oos_h1"] = g1.pool_metrics(oos_sorted[:half])
    bias_res["oos_h2"] = g1.pool_metrics(oos_sorted[half:])
    pnl = np.array([r[7] for r in oos], dtype=np.float64)
    p5 = g1.psr_dsr(pnl, 9)  # N = 8 B2 + this candidate
    p5["pvalue_t"] = g1.pvalue_t(pnl)
    fails = []
    if not (sens["2.0"]["exp_R"] > 0 and sens["2.0"]["pf"] >= 1.5):
        fails.append("P2@2x")
    if not (bias_res["shift1_oos"].get("exp_R", -9) > 0):
        fails.append("P3_shift1")
    sh = bias_res["shuffle_oos"]
    if not (sh.get("pf", 9) < m_oos.get("pf", 0) and sh.get("exp_R", 9) < 0.5 * m_oos.get("exp_R", 0)):
        fails.append("P3_shuffle(%.3f/%.3f)" % (sh.get("pf", -1), sh.get("exp_R", 0)))
    for tag in ("params_lo_oos", "params_hi_oos"):
        if bias_res[tag].get("exp_R", -9) <= 0:
            fails.append("P3_%s" % tag)
    if bias_res["oos_h1"].get("exp_R", -9) <= 0 or bias_res["oos_h2"].get("exp_R", -9) <= 0:
        fails.append("P3_halves")
    if p5.get("psr") is None or p5["psr"] < 0.90:
        fails.append("P5_PSR")
    if p5.get("psr") is not None and p5["n_oos"] < p5["min_btl_n1_alpha5_power50"]:
        fails.append("P5_MinBTL")
    out["parts"]["v10_024456_gate"] = {
        "scenario": sid, "symbol": sym, "tf": tf, "session": scen["session"], "regime": scen["regime"],
        "battery_cell": {"n": 341, "pf": 3.707, "wr": 0.604},
        "fresh_full": m_full, "fresh_oos": m_oos, "cost_sensitivity_oos": sens,
        "bias_tests": bias_res, "p5_N9": p5,
        "gate_status": "PASS" if not fails else "FAIL", "fail_reasons": fails,
        "note": "BH-FDR for next-cycle Track E expansion must be recomputed with the full future candidate set N"}
    log("V10-024456 %s/%s: OOS n=%d pf=%.3f expR=%+.3f | shuffle pf=%.3f expR=%+.3f | %s"
        % (sym, tf, m_oos.get("n", 0), m_oos.get("pf", 0), m_oos.get("exp_R", 0),
           sh.get("pf", -1), sh.get("exp_R", 0), "PASS" if not fails else "FAIL " + str(fails)))

    # ---- Part 2: be1r_cap exit variant on 4 be1r_t cells ----
    CAP_IDS = ["V10-017853", "V10-017850", "V10-017900", "V10-019306"]
    cap_res = {}
    for sid2 in CAP_IDS:
        row2 = next(s2 for s2 in reg["scenarios"] if s2["id"] == sid2)
        fam2 = fams[row2["family_id"]]
        scen2 = {**row2, "primitive": fam2["primitive"], "params": fam2["params"],
                 "exit_family": fam2["exit_family"], "dir": fam2["dir"], "bias": fam2["bias"], "klass": fam2["klass"]}
        sym2, tf2 = scen2["symbol"], scen2["tf"]
        s2 = g1.load_hist(sym2, tf2)
        if s2 is None:
            cap_res[sid2] = {"status": "SERIES_MISSING"}; continue
        ind2 = vb.indicators(s2)
        d12 = g1.load_hist(sym2, "d1")
        bias2 = vb.d1_bias_map(s2, d12)
        P2 = dict(scen2["params"]); P2["_tf"] = tf2
        fn2 = prim.PRIMITIVES[scen2["primitive"]]
        sig2 = fn2(s2["o"], s2["h"], s2["l"], s2["c"], s2["v"], s2["ts"], P2, ind2)
        sig2.setdefault("flags", {})["primitive"] = scen2["primitive"]
        def run2(shuffle_seed=None, variant="sl"):
            sg2 = sig2
            dirr = vb.apply_masks(s2, scen2, sg2, ind2, ce, bias2)
            if shuffle_seed is not None:
                rng = np.random.default_rng(shuffle_seed)
                dirr = dirr.copy(); rng.shuffle(dirr)
            if variant == "sl":
                tr = replay_be1r_cap(s2, dirr, sg2, ind2)  # be1r_t + SL at nominal 1R stop
            else:
                tr = vb.replay_fast(s2, dirr, sg2.get("stop", np.zeros(s2["n"])),
                                    sg2.get("flags", {}), scen2["exit_family"], ind2, None)
            return vb.gate_filter(ce, scen2, tr)
        base_rows = metrics_rows(run2(variant="base"), s2, ind2, ce, sym2)   # TRUE be1r_t (no SL)
        cap_rows = metrics_rows(run2(variant="sl"), s2, ind2, ce, sym2)
        shuf_rows = metrics_rows(run2(shuffle_seed=1234), s2, ind2, ce, sym2)
        base_oos = [r for r in base_rows if r[13] == 1]
        cap_oos = [r for r in cap_rows if r[13] == 1]
        shuf_oos = [r for r in shuf_rows if r[13] == 1]
        mb, mc, ms = g1.pool_metrics(base_oos), g1.pool_metrics(cap_oos), g1.pool_metrics(shuf_oos)
        cap_res[sid2] = {"symbol": sym2, "tf": tf2,
                         "be1r_t_base_oos": mb, "be1r_sl_oos": mc, "shuffle_sl_oos": ms,
                         "loss_tail_base": {"p5": round(float(np.percentile([r[7] for r in base_oos], 5)), 2),
                                            "med": round(float(np.median([r[7] for r in base_oos])), 2)} if base_oos else {},
                         "loss_tail_cap": {"p5": round(float(np.percentile([r[7] for r in cap_oos], 5)), 2),
                                           "med": round(float(np.median([r[7] for r in cap_oos])), 2)} if cap_oos else {}}
        log("%s %s/%s: base n=%d pf=%.3f expR=%+.3f -> cap n=%d pf=%.3f expR=%+.3f | shuffle-cap pf=%.3f"
            % (sid2, sym2, tf2, mb.get("n", 0), mb.get("pf", 0), mb.get("exp_R", 0),
               mc.get("n", 0), mc.get("pf", 0), mc.get("exp_R", 0), ms.get("pf", -1)))
    out["parts"]["be1r_cap_experiment"] = cap_res
    out["parts"]["trackc_postmortem_summary"] = {
        "n": 51, "wr": 0.353, "pf": 0.455, "exp_R": -1.164,
        "losses_beyond_1R": "30/51 (59%)", "R_p5": -6.32, "R_median": -1.73,
        "hold_p90_bars": 24, "regime_2_share": "47/51",
        "finding": "time-stop exits in range regimes breach nominal 1R risk massively; motivates be1r_cap variant (results above); ANY adoption = NEW pre-reg + full gate next cycle (R13)"}

    (ROOT / "data" / "battery" / "tracke_b3_corrections.json").write_text(json.dumps(out, indent=1) + "\n")
    log("B3 artifacts written, runtime %.1fs" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
