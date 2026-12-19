#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA0 — REMEDIATION RE-RUN (prereg 1a448c0 committed BEFORE run, R13).

Re-runs the 3L IE3 mining grid N=228 (6 bases x 16 families x ks — prereg
v313l_mining_prereg_ie3.json sha-verified UNCHANGED) with the corrected
feature-completion conventions (C1 completed-bar filters; C2 bias-at-entry base
rows for the ONE bias-d1 base V10-005713; the 5 bias=any bases use
ab1.registry_rows UNCHANGED). Gates/seed/IS/BH-alpha VERBATIM frozen (R10 —
prereg asserts identity vs the 3L prereg). Output:
data/battery/v33_ia0_remediation_mine.json. Track W spec v2 staging is a
SEPARATE commit. No orders; counters untouched; every affected cell UNBOUND.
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
import v27_b1_tracke_gate as g1     # noqa: E402 (pool_metrics, rerow_cost, pvalue_t)
import v35_ab1_walkforward as ab1   # noqa: E402 (registry_rows, SCENS)
import v33_conventions as cc        # noqa: E402 (C1/C2 corrected conventions)

PREREG = ROOT / "docs" / "preregistration" / "v33_remediation_prereg_ia0.json"
PREREG_3L = ROOT / "data" / "preregistration" / "v313l_mining_prereg_ie3.json"
OUT = ROOT / "data" / "battery" / "v33_ia0_remediation_mine.json"
IS_FRAC = 0.75


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    log("remediation prereg sha16 %s" % psha)

    # R10: gates/seed/IS/N identity vs the 3L prereg being corrected
    pr3l = json.loads(PREREG_3L.read_text())
    N = pr3l["n_declared"]
    assert N == 228, "3L prereg N drifted"
    gf = prereg["gates_frozen_unchanged"]
    assert gf["shuffle_seed"] == pr3l["shuffle_seed"] and gf["bh_alpha"] == 0.05
    assert prereg["corrected_conventions"]["C1_completed_bar_index"].startswith("For a series")
    log("3L prereg identity OK (N=%d, seed=%s, alpha 0.05)" % (N, pr3l["shuffle_seed"]))
    ce = vb.CostEngine()

    # ---- feature series (own h1/h4/d1 per base symbol + metal leads h1) --------
    need_syms = {ab1.SCENS[sid]["symbol"] for sid in pr3l["bases_registry"]}
    need_syms |= {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf, dur in (("h1", cc.DUR["h1"]), ("h4", cc.DUR["h4"]), ("d1", cc.DUR["d1"])):
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
                S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    def own(sym, tf):
        return S.get("%s_%s" % (sym, tf))

    # ---- bases (C2-corrected rows for the ONE bias-d1 base) --------------------
    bases = {}
    for sid in pr3l["bases_registry"]:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        oos = [r for r in rows_all if r[13] == 1]
        bases[sid] = {"rows_oos": oos, "symbol": sc["symbol"], "tf": sc["tf"],
                      "bias_corrected": bias_corrected}
        log("base %s %s %s: rows_all=%d oos=%d bias_corrected=%s" %
            (sid, sc["symbol"], sc["tf"], len(rows_all), len(oos), bias_corrected))

    # ---- variant enumeration (mechanical, 3L prereg order) ---------------------
    variants = []
    for sid in pr3l["bases_registry"]:
        sym = bases[sid]["symbol"]
        for fam in pr3l["families_fixed_order"]:
            for k in fam["ks"]:
                vid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
                variants.append({"id": vid, "sid": sid, "sym": sym,
                                 "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)
    log("grid: %d variants OK" % len(variants))

    # ---- per-variant evaluation (C1 filters) -----------------------------------
    results, near_miss, survivors = [], [], []
    for v in variants:
        b = bases[v["sid"]]
        sym = v["sym"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        h1, h4, d1 = own(sym, "h1"), own(sym, "h4"), own(sym, "d1")
        xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
        kept = []
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            if tag == "LLX":
                cond = cc.ret_cond_c1(xau, ts, int(k), side, cc.DUR["h1"]) if xau else None
            elif tag == "LLA":
                cond = cc.ret_cond_c1(xag, ts, int(k), side, cc.DUR["h1"]) if xag else None
            elif tag == "O1":
                cond = cc.ret_cond_c1(h1, ts, int(k), side, cc.DUR["h1"]) if h1 else None
            elif tag in ("H4", "R6"):
                cond = cc.ret_cond_c1(h4, ts, int(k), side, cc.DUR["h4"]) if h4 else None
            elif tag == "VP":
                cond = cc.vp_cond_c1(h1, ts, k) if h1 else None
            elif tag == "SE":
                cond = cc.session_cond(ts, k)
            elif tag == "AD":
                cond = cc.adx_cond_c1(h1, ts, k, cc.DUR["h1"]) if h1 else None
            elif tag == "E5":
                cond = cc.slope_aligned_c1(h1, ts, 50, 6, side) if h1 else None
            elif tag == "E4":
                cond = cc.slope_sign_mode_c1(h4, ts, 20, 6, k) if h4 else None
            elif tag == "DC":
                cond = cc.donchian_cond_c1(h1, ts, 20, k) if h1 else None
            elif tag == "GP":
                cond = cc.gap_cond_verbatim(d1, ts, k) if d1 else None
            elif tag == "DW":
                cond = cc.dow_cond(ts, k)
            elif tag == "M2":
                cond = cc.mom_cond_d1_c1(d1, ts, 20, k, side) if d1 else None
            elif tag == "VS":
                cond = cc.vol_cond_c1(h1, ts, k) if h1 else None
            elif tag == "AT":
                cond = cc.atrma_cond_c1(h1, ts, k) if h1 else None
            else:
                cond = None
            if cond is None:
                continue
            if cond:
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(pr3l["shuffle_seed"])
            m = rng.permutation(len(rows_oos))
            keep_n = len(kept)
            fake_ids = set(int(i) for i in m[:keep_n])
            sh = [r for i, r in enumerate(rows_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl))
        legs["cost2x"] = c2x
        legs["shuffle"] = shuf
        legs["p_t"] = p_t

        fails = []
        if (f.get("n") or 0) < 50:
            fails.append("filt.n<50")
        if (f.get("pf") or 0) < 1.5:
            fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0):
            fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > 15:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < 1.5:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)):
            fails.append("shuffle>=filt")
        if p_t is None or p_t > 0.05:
            fails.append("p_t>0.05")
        rec = {"id": v["id"], "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": v["id"], "fails": fails})

    # ---- BH-FDR across ALL N (alpha 0.05) --------------------------------------
    pvals = [rec["legs"]["p_t"] if rec["verdict"] == "PASS_pending_BH" else 1.0
             for rec in results]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * 0.05:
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

    v1 = json.loads((ROOT / "data" / "battery" / "v313l_ie3_mine.json").read_text())
    v1_surv = set(v1["survivors"])
    v2_surv = set(survivors)
    out = {
        "schema": "v33-IA0-remediation-mine",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v33_remediation_prereg_ia0.json",
        "prereg_sha16": psha,
        "lineage_3l": {"prereg": "data/preregistration/v313l_mining_prereg_ie3.json",
                       "run": "data/battery/v313l_ie3_mine.json",
                       "commit": "4d65ba5"},
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": {"C1": "completed-bar filters (all 16 families; GP/SE/DW verbatim-safe)",
                        "C2": "bias-at-entry rows for bias-d1 base V10-005713 (self-parity asserted vs registry_rows with original bias)"},
        "survivors_v2": survivors,
        "survivors_v1_count": len(v1_surv),
        "removed_v1_to_v2": sorted(v1_surv - v2_surv),
        "added_v1_to_v2": sorted(v2_surv - v1_surv),
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True,
                    "no_orders": True,
                    "staging": "Track W spec v2 SEPARATE commit (mechanical, prereg order)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS v1=%d -> v2=%d (removed %d, added %d)" %
        (len(v1_surv), len(v2_surv), len(v1_surv - v2_surv), len(v2_surv - v1_surv)))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
