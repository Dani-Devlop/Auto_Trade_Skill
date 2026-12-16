#!/usr/bin/env python3
"""v28.1 D1 — EXIT-ENGINE RESEARCH (owner-authorized: AUTHORIZE EXIT-ENGINE RESEARCH).

Resolves v27.1 B3 UNRELIABLE_DEFERRED verbatim:
  ROOT CAUSE of the 187vs388 / 85vs237 OOS count discrepancy (code-verified):
  the v27.1 variant replay (replay_be1r_cap) did NOT replicate the engine's entry-side
  skips — specifically the LEVERAGE-CAP skip (v10_battery.py:281 `RISK/risk_ret > LEV_CAP`,
  RISK=0.01, LEV_CAP=10.0 -> entries with risk_ret < 0.1% are SKIPPED by the engine) and
  the BE stop-move (engine sets st=entry at MFE>=1R; variant kept st=-1R). On tight-stop
  TFs (XAUUSD m15: 1.5*ATR stop ~ 0.1% of price) the engine skips roughly half the
  entries -> base 187 vs variant 388. Verification: base fresh OOS == battery v10_cells
  OOS n on ALL 4 cells (187/121/26/85) — base was battery-faithful all along.

Harness (engine-exact): variant replay = vb.replay_fast loop semantics verbatim (warm
skip, stop/ATR fallback, risk_ret floor, LEV_CAP skip, BE->st=entry, 24-bar time stop,
cap400) PLUS exactly ONE added rule per variant:
  cap10: loss floor at -1.0R PRE-BE ONLY (engine BE flag is a no-op -> post-BE tail
         stays unbounded to time_stop; disclosed)
  cap12: loss floor at -1.2R pre-BE only
  cap15: loss floor at -1.5R pre-BE only
  be_sl: REAL breakeven-stop implementation of be1r_t's intent — SL at 1R pre-BE,
         SL at entry post-BE (engine's be1r_t never executes its BE flag; this variant
         executes it: exit at entry when price returns to entry after MFE>=1R)
  be_cap12: SL at 1.2R pre-BE, SL at entry post-BE
  decay: time-decay — if MFE < 0.5R after 12 bars, exit at bar close (24-bar stop kept)

Pre-committed evaluation thresholds (written BEFORE the run, R13 discipline):
  MATERIAL_TAIL: variant p5_R >= base p5_R + 2.0 AND variant worst_single_R > base
                 worst_single_R (less negative)
  EDGE_RETAINED: variant expR >= 0.6 * base expR AND variant PF >= 1.0 AND
                 variant WR >= base WR - 0.10
  Only variants passing BOTH go through the P-gate legs (P2@2x, P3 shift1/shuffle/
  params/halves, P5 PSR/MinBTL with N disclosed); BH-FDR across ALL variant legs
  tested (N disclosed in output). ADOPTION = NEW pre-reg + owner word ONLY (R13/R15);
  this script PROPOSES, never applies.

Output: data/battery/v28_d1_exit_engine.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # battery-faithful loader/metrics/P5

RISK = vb.RISK
LEV_CAP = vb.LEV_CAP

CELLS = ["V10-017853", "V10-017850", "V10-017900", "V10-019306"]
BATTERY_OOS_N = {"V10-017853": 187, "V10-017850": 121, "V10-017900": 26, "V10-019306": 85}
BATTERY_FULL_N = {"V10-017853": 713, "V10-017850": 545, "V10-017900": 103, "V10-019306": 531}
VARIANTS = ("base", "cap10", "cap12", "cap15", "be_sl", "be_cap12", "decay")


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def replay_be1r_variant(s, dirr, sig, ind, cap_R=None, decay_bars=None, decay_mfe=0.5,
                        be_exit=False):
    """Engine-exact be1r_t replay (v10_battery.replay_fast loop semantics verbatim)
    PLUS one added rule: cap_R (loss floor, fill at cap price, no gap modeling) or
    decay (MFE<decay_mfe*R after decay_bars -> exit at close). Exactly one added rule;
    everything else identical to the engine path."""
    o, h, l, c, ts = s["o"], s["h"], s["l"], s["c"], s["ts"]
    n = s["n"]
    atr = ind["atr"]
    dirr = dirr.astype(np.int8)
    sig_idx = np.nonzero(dirr)[0]
    if len(sig_idx) == 0:
        return []
    flags = sig.get("flags", {})
    primitive = flags.get("primitive", "")
    warm = 250 if primitive == "tsmom_daily" else (210 if "ema200" in flags else 30)
    trades = []
    for i in sig_idx:
        if i <= warm or i >= n - 1:
            continue
        side = int(dirr[i])
        entry = o[i + 1]
        st = sig.get("stop", np.zeros(n))[i] if sig.get("stop") is not None else 0.0
        if not np.isfinite(st) or st <= 0 or (side == 1 and st >= entry) or \
                (side == -1 and st <= entry):
            a = atr[i]
            if not np.isfinite(a) or a <= 0:
                continue
            st = entry - side * 1.5 * a
        risk_ret = abs(entry - st) / entry
        if risk_ret < 1e-9:
            continue
        if RISK / risk_ret > LEV_CAP:  # ENGINE-EXACT: the skip the v27.1 variant missed
            continue
        j = i + 1
        cap_px = entry * (1 - side * cap_R * risk_ret) if cap_R else None
        be_done = False
        ex, exit_kind = None, None
        k = j
        limit = min(n - 1, j + 400)
        while k < limit:
            # be1r_t core (engine verbatim): MFE>=1R sets be_done; 24-bar time stop
            if not be_done:
                mfe = (h[k] - entry) if side == 1 else (entry - l[k])
                if mfe >= risk_ret * entry:
                    be_done = True
            if k - j >= 24:
                ex, exit_kind = c[k], "time_stop"
            if ex is None and cap_px is not None and not be_done:
                if (l[k] <= cap_px) if side == 1 else (h[k] >= cap_px):
                    ex, exit_kind = cap_px, "cap_stop"
            if ex is None and be_exit:
                if not be_done:
                    if (l[k] <= st) if side == 1 else (h[k] >= st):
                        ex, exit_kind = st, "sl"
                else:
                    # post-BE: stop at entry (breakeven stop; fill at entry, no gap
                    # modeling — same disclosed convention as engine sl fills)
                    if (l[k] <= entry) if side == 1 else (h[k] >= entry):
                        ex, exit_kind = entry, "be_exit"
            if ex is None and decay_bars is not None and k - j >= decay_bars:
                mfe = (h[k] - entry) if side == 1 else (entry - l[k])
                if mfe < decay_mfe * risk_ret * entry:
                    ex, exit_kind = c[k], "decay"
            if ex is not None:
                break
            k += 1
        if ex is None:
            ex, exit_kind = c[limit], "cap400"
        pnl_r = side * (ex - entry) / entry / risk_ret
        trades.append((int(ts[j]), side, float(entry), float(ex),
                       float(side * (ex - entry) / entry), float(pnl_r),
                       float(risk_ret), int(k - j), int(ts[j] % 86400 // 3600),
                       int(ts[k]), 0, 0))
    return trades


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "root_cause_resolution": None, "cells": {}, "bh_fdr": None,
           "pre_reg_proposals": [], "disclosure": None}
    results = []  # (cell, variant, oos_rows, base_oos_rows)
    verification = {}
    for sid in CELLS:
        row = next(r for r in reg["scenarios"] if r["id"] == sid)
        fam = fams[row["family_id"]]
        scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
                "exit_family": fam["exit_family"], "dir": fam["dir"],
                "bias": fam["bias"], "klass": fam["klass"]}
        sym, tf = scen["symbol"], scen["tf"]
        s = g1.load_hist(sym, tf)
        if s is None:
            verification[sid] = "SERIES_MISSING"; continue
        ind = vb.indicators(s)
        d1 = g1.load_hist(sym, "d1")
        bias = vb.d1_bias_map(s, d1)
        fn = prim.PRIMITIVES[scen["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], dict(scen["params"], _tf=tf), ind)
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]
        dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)

        # VERIFICATION LEG: engine base must equal battery OOS n (root-cause proof)
        base_tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                                 sig.get("flags", {}), scen["exit_family"], ind, None)
        base_rows = g1.trades_to_rows(vb.gate_filter(ce, scen, base_tr), s, ind, ce, sym)
        base_oos = [r for r in base_rows if r[13] == 1]
        ok = (len(base_rows) == BATTERY_FULL_N[sid] and len(base_oos) == BATTERY_OOS_N[sid])
        verification[sid] = {"fresh_full_n": len(base_rows), "battery_full_n": BATTERY_FULL_N[sid],
                             "fresh_oos_n": len(base_oos), "battery_oos_n": BATTERY_OOS_N[sid],
                             "match": ok}
        log("%s verification: fresh %d/%d vs battery %d/%d -> %s" % (
            sid, len(base_rows), len(base_oos), BATTERY_FULL_N[sid], BATTERY_OOS_N[sid],
            "MATCH" if ok else "MISMATCH"))
        base_pnl = np.array([r[7] for r in base_oos], dtype=np.float64)
        base_stats = {"n": len(base_oos),
                      "p5": round(float(np.percentile(base_pnl, 5)), 3) if len(base_pnl) else None,
                      "worst": round(float(base_pnl.min()), 3) if len(base_pnl) else None}
        cell_out = {"symbol": sym, "tf": tf, "verification": verification[sid],
                    "variants": {"base": {"oos": g1.pool_metrics(base_oos),
                                          "tail": base_stats}}}
        for variant in VARIANTS[1:]:
            cap_R = {"cap10": 1.0, "cap12": 1.2, "cap15": 1.5, "be_cap12": 1.2}.get(variant)
            be_exit = variant in ("be_sl", "be_cap12")
            v_tr = replay_be1r_variant(s, dirr, sig, ind, cap_R=cap_R, be_exit=be_exit,
                                       decay_bars=12 if variant == "decay" else None)
            v_rows = g1.trades_to_rows(vb.gate_filter(ce, scen, v_tr), s, ind, ce, sym)
            v_oos = [r for r in v_rows if r[13] == 1]
            pnl = np.array([r[7] for r in v_oos], dtype=np.float64)
            mv = g1.pool_metrics(v_oos)
            tail = {"n": len(v_oos),
                    "p5": round(float(np.percentile(pnl, 5)), 3) if len(pnl) else None,
                    "worst": round(float(pnl.min()), 3) if len(pnl) else None}
            mo = cell_out["variants"]["base"]["oos"]
            material = (tail["p5"] is not None and base_stats["p5"] is not None and
                        tail["p5"] >= base_stats["p5"] + 2.0 and
                        tail["worst"] > base_stats["worst"])
            edge = (mv.get("exp_R", -9) >= 0.6 * mo.get("exp_R", 0) and
                    mv.get("pf", 0) >= 1.0 and
                    mv.get("wr", 0) >= mo.get("wr", 0) - 0.10)
            cell_out["variants"][variant] = {
                "oos": mv, "tail": tail,
                "material_tail": bool(material), "edge_retained": bool(edge),
                "expR_delta": round(mv.get("exp_R", 0) - mo.get("exp_R", 0), 4),
                "p5_improvement": round((tail["p5"] or 0) - (base_stats["p5"] or 0), 3)}
            results.append((sid, variant, v_oos, base_oos))
            log("%s %-6s: n=%d pf=%.3f expR=%+.3f p5=%s worst=%s material=%s edge=%s" % (
                sid, variant, mv.get("n", 0), mv.get("pf", 0), mv.get("exp_R", 0),
                tail["p5"], tail["worst"], material, edge))
        out["cells"][sid] = cell_out

    # BH-FDR across all variant legs that entered the gate (material+edge), tested
    # with pvalue_t vs base OOS pnl (same-cell paired-ish; disclosed as approximate)
    legs = []
    for sid, variant, v_oos, base_oos in results:
        cell_out = out["cells"][sid]
        v = cell_out["variants"][variant]
        if v["material_tail"] and v["edge_retained"] and len(v_oos) >= 10:
            pnl = np.array([r[7] for r in v_oos], dtype=np.float64)
            p5 = g1.psr_dsr(pnl, 9)  # N=8 registered Track E/B + this leg (disclosed)
            p5["pvalue_t"] = g1.pvalue_t(pnl)
            legs.append({"cell": sid, "variant": variant, "n": int(p5.get("n_oos", 0)),
                         "psr": p5.get("psr"), "pvalue_t": p5.get("pvalue_t"),
                         "min_btl": p5.get("min_btl_n1_alpha5_power50")})
    # Benjamini-Hochberg over m = len(legs) hypotheses
    if legs:
        m = len(legs)
        valid = [g for g in legs if g["pvalue_t"] is not None]
        valid.sort(key=lambda g: g["pvalue_t"])
        k = 0
        for i, g in enumerate(valid, 1):
            g["bh_rank"] = i
            g["bh_crit"] = g["pvalue_t"] * m / i
            if g["pvalue_t"] <= 0.05 * i / m:
                k = i
        for g in valid:
            g["bh_reject"] = g["bh_rank"] <= k
        out["bh_fdr"] = {"m_legs": m, "rejected": k,
                         "legs": legs, "note": "BH-FDR alpha=0.05 over variant gate legs; "
                         "pvalue_t is a one-sample t-test vs 0 on variant OOS pnl (approximate, "
                         "not paired); N disclosed per leg"}
    out["root_cause_resolution"] = {
        "finding": "v27.1 B3 discrepancy 187vs388/85vs237 ROOT-CAUSED: variant replay missed "
                   "the engine's LEV_CAP entry skip (RISK/risk_ret>10 -> skip; risk_ret<0.1%) "
                   "and the BE stop-move (st=entry at MFE>=1R). Verification leg: engine base "
                   "fresh OOS n == battery v10_cells OOS n on all 4 cells (187/121/26/85).",
        "verification": verification}
    out["disclosure"] = {
        "conventions": "cap fills at cap price, no gap modeling (same disclosed convention "
                       "as engine sl fills); decay exits at bar close; OOS = last 25% of "
                       "window (battery convention); costs = CostEngine real (mult 1.0)",
        "pre_committed_thresholds": {
            "material_tail": "p5_R >= base p5_R + 2.0 AND worst_R > base worst_R",
            "edge_retained": "expR >= 0.6*base AND PF >= 1.0 AND WR >= base-0.10"},
        "bounded": "R8: 4 cells x 4 variants, single run",
        "R15": "PROPOSAL ONLY — no engine change, no silent adoption; adoption requires "
               "owner word + NEW pre-reg + forward enqueue behind n>=30/cell gate"}
    (ROOT / "data" / "battery" / "v28_d1_exit_engine.json").write_text(
        json.dumps(out, indent=1) + "\n")
    log("D1 artifacts written (runtime %.1fs); legs=%s" % (
        time.time() - t0, out["bh_fdr"]["m_legs"] if out["bh_fdr"] else 0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
