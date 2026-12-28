#!/usr/bin/env python3
"""v58 VB1 MASSIVE MINING runner (R215; N=10000, W-series WA..WJ x 4 ks x 250
bases). Prereg sha16 asserted BEFORE evaluation. TAG collision-proof asserted
against ALL prior families modules. Gates VERBATIM (frozen tuple incl
base-relative leg). Survivors => staged INERT + registered FORWARD-ONLY shadow
per prereg (rc=7, no orders; demo/live owner-gated)."""
import hashlib
import json
import pathlib
import re
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
import v58_families_w as fw         # noqa: E402 (frozen W predicates)

PREREG = ROOT / "docs/preregistration/v58_vb_mining_prereg.json"
SHA_FILE = ROOT / "scripts/v58_vb_prereg_sha.txt"
OUT = ROOT / "data/battery/v58_vb1_mine.json"
V51_PREREG = ROOT / "docs/preregistration/v51_yf_research_prereg.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def gate_full(rows_oos, kept, base_m, gf, ce):
    f = mm(kept)
    c2x, shuf, p_t = {}, {}, None
    if f.get("n") and f.get("pf") is not None:
        c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in kept])
        rng = np.random.default_rng(gf["shuffle_seed"])
        m = rng.permutation(len(rows_oos))
        fake_ids = set(int(i) for i in m[:len(kept)])
        shuf = mm([r for i, r in enumerate(rows_oos) if i in fake_ids])
        pnl = np.array([r[7] for r in kept], dtype=np.float64)
        p_t = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else None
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
    return f, c2x, shuf, p_t, fails


def tag_collision_proof():
    prior = set()
    scanned = 0
    for p in sorted((ROOT / "scripts").glob("v*_families*.py")):
        if p.name == "v58_families_w.py":
            continue  # own module excluded (zero-overlap vs PRIOR sets only)
        txt = p.read_text()
        m = re.search(r"^TAGS\s*=\s*\((.*?)\)", txt, re.S | re.M)
        if m:
            tags = set(re.findall(r"[A-Z]{1,3}[A-Z0-9]{0,2}", m.group(1)))
            prior |= tags
            scanned += 1
    clash = prior & set(fw.TAGS)
    assert not clash, "TAG collision: %s" % clash
    return scanned, len(prior)


def main():
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert psha == SHA_FILE.read_text().strip(), "prereg drift: %s" % psha
    prereg = json.loads(PREREG.read_text())
    gf = json.loads(V51_PREREG.read_text())["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234)
    assert prereg["predicates_module_sha16"] == \
        hashlib.sha256((ROOT / "scripts/v58_families_w.py").read_bytes()).hexdigest()[:16]
    scanned, nprior = tag_collision_proof()
    log("prereg sha16 %s verified BEFORE run; gates frozen; module sha verified; "
        "tag scan %d modules / %d prior tags, zero clash" % (psha, scanned, nprior))
    ce = vb.CostEngine()

    _base_cache = {}

    def load_bases(ids):
        res = {}
        for sid in ids:
            if sid in _base_cache:
                res[sid] = _base_cache[sid]
                continue
            try:
                rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
                sc = ab1.SCENS[sid]
                _base_cache[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                                    "symbol": sc["symbol"], "tf": sc["tf"],
                                    "bias_corrected": bc}
            except Exception as e:
                _base_cache[sid] = {"rows_oos": None, "error": type(e).__name__ + ": " + str(e)[:110],
                                    "symbol": None, "tf": None}
            res[sid] = _base_cache[sid]
        return res

    _sers = {}

    def own(sym, tf):
        key = (sym, tf)
        if key not in _sers:
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
                cc.ensure_x(s)
            _sers[key] = s
        return _sers[key]

    bases2 = load_bases(prereg["bases_registry"])
    need_syms = {b["symbol"] for b in bases2.values() if b.get("symbol")} | {"XAUUSD", "XAGUSD"}
    S2 = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = own(sym, tf)
            if s is not None:
                S2["%s_%s" % (sym, tf)] = s
    log("series loaded: %d (missing tfs => fam_cond None => variant fails, disclosed)"
        % len(S2))

    tags = list(fw.TAGS)
    ks_grid = prereg["ks_grid"]
    variants = []
    for sid in prereg["bases_registry"]:
        sym = (bases2[sid].get("symbol") or "?")
        for t in tags:
            for k in ks_grid[t]:
                variants.append({"id": "%s%s-V10-%s" % (t, k, sid), "sid": sid,
                                 "sym": sym, "tag": t, "k": k})
    assert len(variants) == prereg["n_declared"], len(variants)
    log("grid: %d variants OK" % len(variants))

    res, res_all = [], []
    tA = time.time()
    for vi, v in enumerate(variants):
        b = bases2[v["sid"]]
        rows_oos = b["rows_oos"]
        if rows_oos is None:
            res_all.append({"id": v["id"], "base": v["sid"], "sym": v["sym"], "tag": v["tag"],
                            "k": v["k"], "verdict": "ERROR", "error": b.get("error", "?"),
                            "fails": ["base.load_error"]})
            continue
        if not rows_oos:
            res_all.append({"id": v["id"], "base": v["sid"], "sym": v["sym"], "tag": v["tag"],
                            "k": v["k"], "verdict": "FAIL", "fails": ["base.n_oos_0"]})
            continue
        base_m = mm(rows_oos)
        h1, h4, d1 = S2.get("%s_h1" % v["sym"]), S2.get("%s_h4" % v["sym"]), S2.get("%s_d1" % v["sym"])
        xau, xag = S2.get("XAUUSD_h1"), S2.get("XAGUSD_h1")
        xau_d1, xag_d1 = S2.get("XAUUSD_d1"), S2.get("XAGUSD_d1")
        kept = []
        for r in rows_oos:
            cond = fw.fam_cond(v["tag"], v["k"], int(r[0]),
                               (1 if r[1] == 1 else -1), h1, h4, d1,
                               xau, xag, xau_d1, xag_d1)
            if cond is None:
                continue
            if cond:
                kept.append(r)
        f, c2x, shuf, p_t, fails = gate_full(rows_oos, kept, base_m, gf, ce)
        rec = {"id": v["id"], "base": v["sid"], "sym": v["sym"], "tag": v["tag"],
               "k": v["k"], "legs": {"base_oos": base_m, "filt_oos": f,
                                     "cost2x": c2x, "shuffle": shuf, "p_t": p_t},
               "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        res_all.append(rec)
        if not fails:
            res.append(rec)
        if vi % 500 == 499:
            log("evaluated %d/%d (%.0fs)" % (vi + 1, len(variants), time.time() - tA))

    pvals = [r["legs"]["p_t"] if r.get("verdict") == "PASS_pending_BH" else 1.0
             for r in res_all]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    rej = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                rej[i] = True
    surv = [res_all[i] for i in range(len(res_all)) if rej[i]]
    log("BH-FDR: survivors=%d / gate-passers=%d / N=%d"
        % (len(surv), len(res), len(res_all)))

    out = {"schema": "v58-vb1-mining-runs",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "sandbox_side": True, "phase": "5G-FULL (v58)",
           "prereg_sha16": psha, "n_declared": prereg["n_declared"],
           "gates_source": "docs/preregistration/v51_yf_research_prereg.json#gates (VERBATIM frozen)",
           "results": res_all, "gate_passers": len(res),
           "bh_survivors": [{"id": s["id"], "base": s["base"], "sym": s["sym"],
                             "tag": s["tag"], "k": s["k"],
                             "filt_oos": s["legs"]["filt_oos"],
                             "p_t": s["legs"]["p_t"]} for s in surv],
           "disclosures": [
               "bases zero-overlap vs ALL prior preregs (mechanical scan; 565 used sids excluded)",
               "tags WA..WJ zero-overlap (%d modules / %d prior tags scanned, runner assert)" % (scanned, nprior),
               "missing series tf => fam_cond None => variant fails (computability, disclosed)",
               "survivors: INERT staging + FORWARD-ONLY shadow registration (rc=7, no orders; demo/live owner-gated)"]}
    OUT.write_text(json.dumps(out, indent=1))
    print("WROTE", OUT.name, "| gate-passers:", len(res), "| BH survivors:", len(surv))


if __name__ == "__main__":
    main()
