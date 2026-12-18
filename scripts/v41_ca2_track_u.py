#!/usr/bin/env python3
"""v41.1 CA2 TRACK U EVAL — executes the FROZEN pre-registration verbatim.

Reads data/preregistration/v41_ca2_track_u_prereg.json (committed BEFORE this
run, sha16 575b83c3b7f8213e — asserted). Declared family: ADX14 gate >= {25,30,35}
on registry cell V10-017853 (XAUUSD m15 pullback long), OOS rows only, gate legs
verbatim v36/BA1, BH-FDR within the 3 declared trials, shuffle seed 1234.
Output: data/battery/v41_ca2_track_u.json. Research only; no orders; no executor
changes inside THIS script (the enqueue patch, if any, is a separate commit).
"""
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402  (load_series, indicators, CostEngine)
import v27_b1_tracke_gate as g1     # noqa: E402  (pool_metrics, rerow_cost, pvalue_t)
import v35_ab1_walkforward as ab1   # noqa: E402  (registry_rows, SCENS)

PREREG = ROOT / "data" / "preregistration" / "v41_ca2_track_u_prereg.json"
OUT = ROOT / "data" / "battery" / "v41_ca2_track_u.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def main():
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert psha == "575b83c3b7f8213e", "prereg hash changed after commit - ABORT (R10)"
    prereg = json.loads(PREREG.read_text())
    log("prereg sha16 %s verified" % psha)

    base_id = prereg["eval"]["base_id"]
    ths = prereg["eval"]["thresholds"]
    seed = prereg["eval"]["shuffle_seed"]
    i_ts, i_side, i_pnl, i_oos = (prereg["eval"]["ts_index"], prereg["eval"]["side_index"],
                                  prereg["eval"]["pnl_index"], prereg["eval"]["oos_flag_index"])

    rows_all = ab1.registry_rows(base_id)
    oos = [r for r in rows_all if r[i_oos] == 1]
    is_rows = [r for r in rows_all if r[i_oos] != 1]
    base_m, base_is = mm(oos), mm(is_rows)
    log("base %s: all=%d is=%d oos=%d | oos PF %s n=%s expR %s dd %s"
        % (base_id, len(rows_all), len(is_rows), len(oos),
           base_m.get("pf"), base_m.get("n"), base_m.get("exp_R"), base_m.get("dd_pct_at_rung")))

    # engine-exact ADX14 on the base series (same machinery the executor uses per cycle)
    sc = ab1.SCENS[base_id]
    s = vb.load_series(sc["symbol"], sc["tf"])
    ind = vb.indicators(s)
    adx = ind["adx14"]
    pos = np.searchsorted(s["ts"], np.array([r[i_ts] for r in rows_all]), side="right") - 1
    pos = np.clip(pos, 0, s["n"] - 1)
    adx_at_entry = adx[pos]

    ce = vb.CostEngine()
    trials = []
    for th in ths:
        keep = [r for r, a in zip(rows_all, adx_at_entry)
                if np.isfinite(a) and a >= th]
        keep_oos = [r for r in keep if r[i_oos] == 1]
        fm = mm(keep_oos)
        t = {"threshold_adx": th, "kept_all": len(keep), "kept_oos": len(keep_oos),
             "filt_oos": fm, "base_oos": base_m}
        legs = {}
        if fm.get("n"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in keep_oos]
            legs["cost2x"] = mm(rows_2x)
            rng = np.random.default_rng(seed)
            perm = rng.permutation(len(oos))
            fake = np.zeros(len(oos), dtype=bool)
            fake[perm[:len(keep_oos)]] = True
            legs["shuffle"] = mm([r for r, f in zip(oos, fake) if f])
            pnl = np.array([r[i_pnl] for r in keep_oos], dtype=np.float64)
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
            # historical cadence (kept_oos trades over the OOS window length in days,
            # from the actual OOS row ts span) — accrual-max input (CA3)
            ts_oos = [r[i_ts] for r in keep_oos]
            t["hist_cadence_per_day"] = round(len(ts_oos) / max((max(ts_oos) - min(ts_oos)) / 86400.0, 1e-9), 4)
        t["legs"] = legs
        c2x, shuf = legs.get("cost2x", {}), legs.get("shuffle", {})
        fails = []
        if fm.get("n", 0):
            if fm["n"] < 50:
                fails.append("n<50")
            if (fm.get("pf") or 0) < 1.5:
                fails.append("pf<1.5")
            if (fm.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0):
                fails.append("pf<1.2x_base")
            if (fm.get("dd_pct_at_rung") or 99) > 15.0:
                fails.append("dd>15")
            if (c2x.get("pf") or 0) < 1.5:
                fails.append("cost2x.pf<1.5")
            if (c2x.get("exp_R") or -9) <= 0:
                fails.append("cost2x.expR<=0")
            if not ((shuf.get("pf") or 9) < (fm.get("pf") or 0)):
                fails.append("shuffle>=filt")
            if t.get("pvalue_t") is None:
                fails.append("p_t:none")
            elif t["pvalue_t"] > 0.05:
                fails.append("p_t>0.05")
        else:
            fails.append("filt_n=0")
        t["gate_pass"] = len(fails) == 0
        t["failing_legs"] = fails
        trials.append(t)
        log("U ADX>=%-3d filt oos n=%-4s pf=%-8s expR=%-8s dd=%-6s p_t=%-9s pass=%s %s"
            % (th, fm.get("n"), fm.get("pf"), fm.get("exp_R"), fm.get("dd_pct_at_rung"),
               t.get("pvalue_t"), t["gate_pass"], ",".join(fails[:4])))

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
    passing = [t for t in trials if t["gate_pass"] and t["bh_reject"]]
    # pre-declared selection rule: smallest passing threshold only (nested dedup)
    enqueue = None
    if passing:
        best = min(passing, key=lambda t: t["threshold_adx"])
        enqueue = {"threshold_adx": best["threshold_adx"],
                   "track_id": "TRACKU-001-ADX%d-XAUUSD" % best["threshold_adx"],
                   "filt_oos": best["filt_oos"], "hist_cadence_per_day": best.get("hist_cadence_per_day")}
    log("BH: %d valid, rank k=%d | gate+BH passing: %s | ENQUEUE (pre-declared smallest): %s"
        % (m, k, [t["threshold_adx"] for t in passing], enqueue and enqueue["track_id"]))

    out = {"phase": "v41.1 CA2", "prereg_sha16": psha, "base": base_id,
           "base_oos_metrics": base_m, "base_is_metrics_disclosed_not_gating": base_is,
           "n_declared": len(trials), "trials": trials,
           "bh": {"n_valid": m, "bh_rejected_rank": k},
           "gate_bh_passing_thresholds": [t["threshold_adx"] for t in passing],
           "enqueue_decision": enqueue,
           "honesty": {"no_orders": True, "forward_counters_touched": False,
                       "is_rows_transparency_only": True,
                       "adx_forward_computable": "engine-native ind[adx14] on base m15 series"}}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("artifact written: %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
