#!/usr/bin/env python3
"""PHASE 4C SG1 runner — BOOK-BASED STRATEGIES mining (R166), N=448.
Pattern = v48_mine_k1.py VERBATIM discipline: prereg sha assert BEFORE run,
tag-collision proof vs ALL prior preregs, frozen-gate identity assert, C1/C2
conventions, shuffle + t-test + BH-FDR. Sandbox-side compute only (R101/R143);
no counters touched. Survivors => Track GC staging + BIND IMMEDIATELY per
R166(4) (binding executed as a SEPARATE commit after this run)."""
import glob as _g
import hashlib
import json
import pathlib
import re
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
import v47c_families_book as fb     # noqa: E402 (NEW book strategies)

PREREG = ROOT / "docs" / "preregistration" / "v47c_sg1_book_strategies_prereg.json"
OUT = ROOT / "data" / "battery" / "v47c_sg1_book_mine.json"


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
    log("prereg sha16 %s (committed BEFORE run per R13)" % psha)
    N = prereg["n_declared"]
    assert N == 298, "prereg N drift"

    # tag-collision proof: scan EVERY prior prereg/staging JSON for our tag strings
    my_tags = {s["tag"] for s in prereg["strategies_fixed_order"]}
    assert my_tags == set(fb.TAGS), "families module tag drift: %s vs %s" % (my_tags, set(fb.TAGS))
    prior_hits = {}
    files = (_g.glob(str(ROOT / "docs" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "battery" / "*.json")))
    for f in files:
        if pathlib.Path(f).resolve() == PREREG.resolve():
            continue
        try:
            txt = pathlib.Path(f).read_text()
        except Exception:
            continue
        for t in my_tags:
            if re.search(r"\b%s\b" % t, txt):
                prior_hits.setdefault(t, []).append(pathlib.Path(f).name)
    assert not prior_hits, "tag collision with prior preregs: %s" % prior_hits
    log("tag-collision proof OK (%d new tags vs %d files scanned)" % (len(my_tags), len(files)))

    gf = prereg["gates"] if isinstance(prereg["gates"], dict) else dict(
        zip(("filt_n_min", "filt_pf_min", "filt_pf_vs_base", "filt_dd_max",
             "cost2x_pf_min", "p_t_max", "bh_alpha", "shuffle_seed"),
            (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)))
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    ce = vb.CostEngine()

    # ---- load series ----
    S = {}
    for sym in prereg["data"]["crypto_h1_bases"] + prereg["data"]["metals_h1_bases"]:
        s = vb.load_series(sym, "h1")
        if s is None:
            log("MISSING series %s h1" % sym)
            continue
        s["_ind"] = vb.indicators(s)
        S[sym] = s
    log("series loaded: %d" % len(S))

    # ---- registry-exact baseline per (symbol, h1) ----
    base_by_symtf = {}
    for sid in sorted(ab1.SCENS):
        sc = ab1.SCENS[sid]
        key = (sc["symbol"], sc["tf"])
        if key not in base_by_symtf:
            base_by_symtf[key] = sid
    bases = {}
    for sym in S:
        sid = base_by_symtf.get((sym, "h1"))
        if sid:
            try:
                rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
                bases[sym] = {"rows": rows_all, "sid": sid, "bias_corrected": bias_corrected}
                log("baseline %s <- registry %s rows=%d bias_corrected=%s" % (sym, sid, len(rows_all), bias_corrected))
                continue
            except Exception as ex:
                log("registry baseline %s failed (%r) -> daily-hold fallback" % (sym, ex))
        bases[sym] = {"rows": fb.baseline_daily_hold(sym, S[sym], ce), "sid": None, "bias_corrected": False}
        log("baseline %s <- daily-hold rows=%d" % (sym, len(bases[sym]["rows"])))

    # ---- variant grid ----
    variants = []
    for strat in prereg["strategies_fixed_order"]:
        tag = strat["tag"]
        for k in fb.TAG2KS[tag]:
            for sym in prereg["data"]["crypto_h1_bases"]:
                variants.append({"id": "%s-%s-%s" % (tag, k, sym), "tag": tag, "k": k, "sym": sym})
            if tag != "BKI":  # VWAP crypto-only (metals volume ABSENT R45)
                for sym in prereg["data"]["metals_h1_bases"]:
                    variants.append({"id": "%s-%s-%s" % (tag, k, sym), "tag": tag, "k": k, "sym": sym})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)
    log("grid: %d variants OK" % N)

    results, near_miss, survivors = [], [], []
    for vi, v in enumerate(variants):
        sym = v["sym"]
        s = S[sym]
        base_rows = bases[sym]["rows"]
        rows_all = fb.simulate(v["tag"], v["k"], s, s["_ind"], ce)
        rows_oos = [r for r in rows_all if r[13] == 1]
        base_oos = [r for r in base_rows if r[13] == 1]
        f = mm(rows_oos)
        base_m = mm(base_oos)
        legs = {"base_oos": base_m, "filt_oos": f, "n_is": len(rows_all) - len(rows_oos)}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in rows_oos]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(base_oos)) if base_oos else []
            fake_ids = set(int(i) for i in m[:len(rows_oos)])
            sh = [r for i, r in enumerate(base_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in rows_oos], dtype=np.float64)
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
        if vi % 100 == 99:
            log("evaluated %d/%d" % (vi + 1, N))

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

    out = {"schema": "v47c-SG1-book-mining", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg": "docs/preregistration/v47c_sg1_book_strategies_prereg.json",
           "prereg_sha16": psha, "n_declared": N, "n_results": len(results),
           "bh_alpha": gf["bh_alpha"], "conventions": "C1 closed-bar + stop-first + 16-tuple engine-exact rows",
           "survivors": survivors, "near_miss_one_leg": near_miss[:60],
           "results": results,
           "honesty": {"sandbox_side": True, "no_counters_touched": True,
                       "no_enqueue_in_runner": True,
                       "note": "survivors -> Track GC staging + BIND IMMEDIATELY per R166(4) owner instruction (separate commit; forward-accrual-only; promotion STILL forward-gated R142/R145)"}}
    OUT.write_text(json.dumps(out, indent=1))
    log("done in %.1fs; survivors=%d near_miss=%d" % (time.time() - t0, len(survivors), len(near_miss)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
