#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IB1 MASSIVE MINING RUN N=576 (prereg
b577f4119161ea8e, committed BEFORE run, R13).

24 entirely NEW filter families (tags UA..UX) on the SAME 6 registry metals bases
as 3M IA1 / 3L IB1 / 3M MB1, under the corrected completed-bar conventions (C1/C2).
ALL family predicates live in v49_families.fam_cond (single source of truth shared
with any future executor Track AC staging — parity by construction). Gates VERBATIM
frozen set + BH-FDR alpha 0.05 across ALL 576, shuffle seed 1234, IS 0.75.
Survivors => Track AC staging SEPARATE commit ONLY. No orders; counters untouched.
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
import v33_conventions as cc        # noqa: E402 (C1/C2 + corrected bias rows)
import v49_families as ff           # noqa: E402 (NEW 24 families)

PREREG = ROOT / "docs" / "preregistration" / "v49_mining_prereg_nib1.json"
OUT = ROOT / "data" / "battery" / "v49_nib1_mine.json"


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
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    assert psha == "b577f4119161ea8e", "prereg drift: %s" % psha
    N = prereg["n_declared"]
    assert N == 576, "prereg N drift"
    log("prereg sha16 %s verified; N declared %d" % (psha, N))

    # tag-collision proof (zero-overlap vs ALL prior preregs)
    import glob as _g
    prior_tags = set()
    for f in _g.glob(str(ROOT / "docs" / "preregistration" / "*.json")) + \
             _g.glob(str(ROOT / "data" / "preregistration" / "*.json")):
        if pathlib.Path(f).resolve() == PREREG.resolve():
            continue
        try:
            d = json.loads(pathlib.Path(f).read_text())
        except Exception:
            continue
        st = set()

        def _walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("families_fixed_order", "families") and isinstance(v, list):
                        for it in v:
                            if isinstance(it, dict) and "tag" in it:
                                st.add(str(it["tag"]))
                    _walk(v)
            elif isinstance(o, list):
                for x in o:
                    _walk(x)
        _walk(d)
        prior_tags |= st
    my_tags = {f["tag"] for f in prereg["families_fixed_order"]}
    collide = my_tags & prior_tags
    assert not collide, "tag collision with prior preregs: %s" % collide
    assert my_tags == set(ff.TAGS), "families module tag drift"
    log("tag-collision proof OK (%d new tags vs %d prior tags)" % (len(my_tags), len(prior_tags)))

    # gates identity vs the frozen gate set (R10)
    gf = prereg["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    ce = vb.CostEngine()

    # ---- feature series + precomputed indicators --------------------------------
    need_syms = {ab1.SCENS[sid]["symbol"] for sid in prereg["bases_registry"]}
    need_syms |= {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(sym, tf)
            if s is None:
                continue
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
            S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    def own(sym, tf):
        return S.get("%s_%s" % (sym, tf))

    # ---- bases (C2-corrected rows for the one bias-d1 base) ---------------------
    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                      "symbol": sc["symbol"], "tf": sc["tf"], "bias_corrected": bias_corrected}
        log("base %s %s %s oos=%d bias_corrected=%s" %
            (sid, sc["symbol"], sc["tf"], len(bases[sid]["rows_oos"]), bias_corrected))

    # ---- grid (mechanical, prereg order) ----------------------------------------
    variants = []
    for sid in prereg["bases_registry"]:
        sym = bases[sid]["symbol"]
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                variants.append({"id": "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid),
                                 "sid": sid, "sym": sym, "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)
    log("grid: %d variants OK" % N)

    # ---- per-variant evaluation (C1, shared fam_cond) ----------------------------
    results, near_miss, survivors = [], [], []
    for v in variants:
        b = bases[v["sid"]]
        sym = v["sym"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        h1, h4, d1 = own(sym, "h1"), own(sym, "h4"), own(sym, "d1")
        xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
        xau_d1, xag_d1 = own("XAUUSD", "d1"), own("XAGUSD", "d1")
        kept = []
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            cond = ff.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)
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
        rec = {"id": v["id"], "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": v["id"], "fails": fails})

    # ---- BH-FDR over ALL N -------------------------------------------------------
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

    out = {
        "schema": "v49-3N-MB1-mine",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v49_mining_prereg_nib1.json",
        "prereg_commit": "BEFORE run (R13; sha16 b577f4119161ea8e asserted)",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "conventions": "C1 completed-bar filters (windows end at C1); C2 bias-at-entry rows for bias-d1 base; predicates = v49_families.fam_cond (shared with any future executor Track AC staging)",
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "enqueue": "Track AC staging SEPARATE commit only (mechanical order, UNBOUND)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors[:16]))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
