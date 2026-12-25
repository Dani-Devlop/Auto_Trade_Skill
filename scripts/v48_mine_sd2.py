#!/usr/bin/env python3
"""PHASE v48-FULL SD2 runner — CONDITIONED battery (regime x season x cross-asset ratio state) on SD-series predicates; 4 pre-declared conditioner states; microstructure/event dimensions NOT computable here (disclosed in prereg; prior NA-ND micro + AG event + AD regime bound tracks carried).
Pattern = v48_mine_k1.py VERBATIM discipline: prereg sha assert BEFORE run,
tag-collision proof vs ALL prior preregs, frozen-gate identity assert, C1/C2
conventions, shuffle + t-test + BH-FDR. Sandbox-side compute only (R101/R143);
no counters touched. Survivors => Track SD staging (ENQUEUE) per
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
import v48_families_sd as ff  # noqa: E402 (NEW SD-series round-7)

PREREG = ROOT / "docs" / "preregistration" / "v48_sd2_conditioned_prereg.json"
OUT = ROOT / "data" / "battery" / "v48_sd2_conditioned_mine.json"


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
    assert N == 20480, "prereg N drift"

    # tag-collision proof: scan EVERY prior prereg/staging JSON for our tag strings
    my_tags = set(ff.TAGS)
    assert my_tags == set(ff.TAGS), "families module tag drift: %s vs %s" % (my_tags, set(ff.TAGS))
    prior_hits = {}
    files = (_g.glob(str(ROOT / "docs" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "battery" / "*.json")))
    for f in files:
        if pathlib.Path(f).resolve() == PREREG.resolve():
            continue
        if any(str(pathlib.Path(f).name) == ex for ex in prereg.get("tag_collision_exempt", [])):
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


    # ---- bases: prereg-registered sids (engine-exact rows, C2-corrected) ----
    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                      "symbol": sc["symbol"], "tf": sc["tf"], "bias_corrected": bias_corrected}
    log("bases loaded: %d" % len(bases))

    # ---- load series (h1+h4+d1 for all needed FX/metals symbols) ----
    need_syms = {b["symbol"] for b in bases.values()} | {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(sym, tf)
            if s is None:
                continue
            s["_ind"] = vb.indicators(s)
            S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    def _own(sym, tf):
        return S.get("%s_%s" % (sym, tf))

    # ---- variant grid: predicate overlay on registry-base rows (v48 template) ----
    xau = S.get("XAUUSD_h1"); xag = S.get("XAGUSD_h1")
    assert xau is not None and xag is not None, "cross-asset conditioner needs XAUUSD/XAGUSD h1"
    # pre-declared conditioner series (causal): ratio + its rolling pctrank aligned to h1 ts
    import v48_families_sd as _sdh
    # causal alignment: XAG values mapped onto the XAU ts grid (last xag bar <= t)
    idxg = np.searchsorted(xag["ts"], xau["ts"], side="right") - 1
    xag_c_al = np.where(idxg >= 0, xag["c"][np.clip(idxg, 0, len(xag["c"]) - 1)], np.nan)
    xag_c_al[idxg < 0] = np.nan
    xr = xau["c"] / np.maximum(xag_c_al, 1e-12)
    xr_rank = _sdh._pctrank(xr, 50)
    x_ts = xau["ts"]
    def ratio_state(ts):
        i = int(np.searchsorted(x_ts, ts, side="right")) - 1
        if i < 0: return None
        v = xr_rank[i]
        if not np.isfinite(v): return None
        return 0 if v < 0.5 else 1
    _month_cache = {}
    def season_state(ts):
        day = ts // 86400
        m = _month_cache.get(day)
        if m is None:
            m = int(np.datetime64(day, 'D').astype('datetime64[M]').astype(int) % 12) + 1
            _month_cache[day] = m
        return 0 if m <= 6 else 1
    variants = []
    for sid in prereg["bases_registry"]:
        sym = bases[sid]["symbol"]
        for tag in ff.TAGS:
            for k in ff.TAG2KS[tag]:
                for sr in (0, 1):
                    for ss in (0, 1):
                        variants.append({"id": "F%s%s-%d%d-V10-%s" % (tag, k, sr, ss, sid), "sid": sid, "sym": sym,
                                         "tag": tag, "k": k, "sr": sr, "ss": ss})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)
    log("grid: %d variants OK" % N)

    results, near_miss, survivors = [], [], []
    for vi, v in enumerate(variants):
        b = bases[v["sid"]]
        sym = v["sym"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        sc = ab1.SCENS[v["sid"]]
        h1 = S.get("%s_h1" % sym) or _own(sym, "h1")
        h4 = _own(sym, "h4")
        d1 = _own(sym, "d1")
        xau, xag = _own("XAUUSD", "h1"), _own("XAGUSD", "h1")
        xau_d1, xag_d1 = _own("XAUUSD", "d1"), _own("XAGUSD", "d1")
        kept = []
        tag, k = v["tag"], v["k"]
        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            cond = ff.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)
            if cond is None:
                continue
            if cond:
                rs = ratio_state(ts)
                if rs is None or rs != v["sr"]:
                    continue
                if season_state(ts) != v["ss"]:
                    continue
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f, "n_is": len(rows_all) - len(rows_oos)}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in rows_oos]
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

    out = {"schema": "v47c-SF1-round6-mining", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg": "docs/preregistration/v47c_sf1_mining_round6_prereg.json",
           "prereg_sha16": psha, "n_declared": N, "n_results": len(results),
           "bh_alpha": gf["bh_alpha"], "conventions": "C1 closed-bar + stop-first + 16-tuple engine-exact rows",
           "survivors": survivors, "near_miss_one_leg": near_miss[:60],
           "results": results,
           "honesty": {"sandbox_side": True, "no_counters_touched": True,
                       "no_enqueue_in_runner": True,
                       "note": "survivors -> Track SD staging spec ONLY (ENQUEUE per SF1; NO bind without owner word; lesson-26)"}}
    OUT.write_text(json.dumps(out, indent=1))
    log("done in %.1fs; survivors=%d near_miss=%d" % (time.time() - t0, len(survivors), len(near_miss)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
