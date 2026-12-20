#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MC DEEP REGIME RESEARCH RUN N=48 (prereg
e9110f2f757aeff3, committed BEFORE run, R13).

Deterministic ATR-state transition-timing gating on the 6 SAME registry metals
bases. Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 48, shuffle seed 1234,
IS 0.75. Survivors => Track AB staging SEPARATE commit ONLY (deterministic states
=> device-computable, unlike frozen GMM/HMM classes). No orders; counters untouched.
"""
from __future__ import annotations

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

PREREG = ROOT / "docs" / "preregistration" / "v48_regime_prereg_mc.json"
OUT = ROOT / "data" / "battery" / "v48_mc_regime.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def state_age_cache(s):
    """Deterministic per-bar state (-1/0/+1) and dwell age, cached on the series
    dict (identical values every call — parity between run and any executor
    staging). pct = pctile_lt over trailing 300 ATR values INCLUDING current bar."""
    if "_v48_mc_state" in s:
        return s["_v48_mc_state"], s["_v48_mc_age"]
    atr = s["_ind"]["atr"]
    n = len(atr)
    pct = np.full(n, np.nan)
    if n >= 300:
        sw = np.lib.stride_tricks.sliding_window_view(atr, 300)
        pct[299:] = (sw < atr[299:, None]).mean(axis=1)
    state = np.zeros(n, dtype=np.int8)
    state[np.isfinite(pct) & (pct <= 1.0 / 3.0)] = -1
    state[np.isfinite(pct) & (pct >= 2.0 / 3.0)] = 1
    age = np.zeros(n, dtype=np.int64)
    run = 0
    prev = 0
    for i in range(n):
        st = int(state[i])
        if st == 0:
            run = 0
        elif st == prev:
            run += 1
        else:
            run = 1
        age[i] = run
        prev = st
    s["_v48_mc_state"] = state
    s["_v48_mc_age"] = age
    return state, age


def keep(state, age, j, want_state, mode, F):
    """prereg variant_rule verbatim; j = C1 index of the bar containing ts.
    Fail-closed hardening (script-only, prereg semantics unchanged — the 48
    declared variants always pass valid state/mode): unknown state/mode values
    => None (drop), mirroring the v48_families unknown-tag convention."""
    if want_state not in ("hi", "lo") or mode not in ("fresh", "stale"):
        return None  # unknown state/mode => drop (fail-closed, disclosed)
    st = int(state[j])
    if st == 0:
        return False  # neutral is neither hi nor lo => filter drops
    want = 1 if want_state == "hi" else -1
    if st != want:
        return False
    a = int(age[j])
    if mode == "fresh":
        return 1 <= a < F
    return a >= F


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    assert psha == "e9110f2f757aeff3", "prereg drift: %s" % psha
    N = prereg["n_declared"]
    assert N == 48, "prereg N drift"
    log("prereg sha16 %s verified; N declared %d" % (psha, N))
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    ce = vb.CostEngine()

    S = {}
    for sym in sorted({ab1.SCENS[sid]["symbol"] for sid in prereg["bases_registry"]}):
        s = vb.load_series(sym, "h1")
        if s is not None:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
            S[sym] = s
    log("h1 series loaded: %d" % len(S))

    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                      "symbol": sc["symbol"], "tf": sc["tf"], "bias_corrected": bias_corrected}
        log("base %s %s %s oos=%d" % (sid, sc["symbol"], sc["tf"], len(bases[sid]["rows_oos"])))

    results, near_miss, survivors = [], [], []
    for v in prereg["variants_fixed_order"]:
        b = bases[v["sid"]]
        sym = b["symbol"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        s = S[sym]
        state, age = state_age_cache(s)
        dur = cc.DUR["h1"]
        kept = []
        for r in rows_oos:
            j = cc.fidx_bisect(s["ts"], r[0], dur)
            if j < 299:
                continue  # pctile unavailable (fail-closed, disclosed)
            if keep(state, age, j, v["state"], v["mode"], v["F"]):
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(rows_oos))
            fake_ids = set(int(i) for i in m[:len(kept)])
            sh = [r for i, r in enumerate(rows_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl))
        legs["cost2x"] = c2x
        legs["shuffle"] = shuf
        legs["p_t"] = p_t
        fails = []
        if (f.get("n") or 0) < gf["filt_n_min"]:
            fails.append("filt.n<50")
        if (f.get("pf") or 0) < gf["filt_pf_min"]:
            fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < gf["filt_pf_vs_base"] * (base_m.get("pf") or 0):
            fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > gf["filt_dd_max"]:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < gf["cost2x_pf_min"]:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)):
            fails.append("shuffle>=filt")
        if p_t is None or p_t > gf["p_t_max"]:
            fails.append("p_t>0.05")
        vid = "RV3%s_%s_F%d-V10-%s" % (v["state"], v["mode"], v["F"], v["sid"])
        rec = {"id": vid, "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": vid, "fails": fails})

    pvals = [r["legs"]["p_t"] if r["verdict"] == "PASS_pending_BH" else 1.0 for r in results]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")

    # regime atlas addendum (deterministic, descriptive — feeds MC3/MC4 reporting)
    atlas = {}
    for sym, s in sorted(S.items()):
        st, ag = state_age_cache(s)
        fin = np.isfinite(s["_ind"]["atr"])
        dwell = [int(d) for d in np.bincount(ag[st != 0])[1:] if True] if (st != 0).any() else []
        atlas[sym] = {
            "n_bars": int(s["n"]),
            "pct_hi_frac": round(float((st == 1)[fin].mean()), 6) if fin.any() else None,
            "pct_lo_frac": round(float((st == -1)[fin].mean()), 6) if fin.any() else None,
            "neutral_frac": round(float((st == 0)[fin].mean()), 6) if fin.any() else None,
            "median_dwell_hi": int(np.median(ag[st == 1])) if (st == 1).any() else None,
            "median_dwell_lo": int(np.median(ag[st == -1])) if (st == -1).any() else None,
            "p90_dwell_hi": int(np.percentile(ag[st == 1], 90)) if (st == 1).any() else None,
            "p90_dwell_lo": int(np.percentile(ag[st == -1], 90)) if (st == -1).any() else None,
            "max_dwell_hi": int(ag[st == 1].max()) if (st == 1).any() else None,
        }

    out = {
        "schema": "v48-3M-MC-regime",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v48_regime_prereg_mc.json",
        "prereg_commit": "BEFORE run (R13; sha16 e9110f2f757aeff3 asserted)",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar filters; deterministic rolling-ATR-pctile states (own h1); predicates shared with any future Track AB staging via v48_regime_mc.keep/state_age_cache",
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results": results,
        "state_atlas_addendum": atlas,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track AB staging SEPARATE commit only (mechanical order, UNBOUND) IF survivors",
                    "atlas_is_descriptive": "state atlas is descriptive (MC1/MC4 addendum); gates apply ONLY to the 48 gated variants"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:16]))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
