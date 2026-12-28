#!/usr/bin/env python3
"""v58 VA all-pairs battery runner (R214). Prereg sha16 asserted BEFORE run.
Mechanical 888-cell grid (12 families x 74 symbols, d1). Frozen gate tuple
VERBATIM; BH-FDR alpha 0.05; pooled family promotion bar for VA4 binding.
Honest zero disclosed verbatim. No orders; counters untouched."""
import calendar
import hashlib
import json
import pathlib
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

PREREG = ROOT / "docs/preregistration/v58_va_allpairs_prereg.json"
SHA_FILE = ROOT / "scripts/v58_va_prereg_sha.txt"
OUT = ROOT / "data/battery/v58_va_results.json"
V51_GATES = ROOT / "docs/preregistration/v51_yf_research_prereg.json"
ALIAS = {"SPX500": "SPXUSD", "NSD100": "NSXUSD", "JP225": "JPXJPY"}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def _extend(ce):
    """Mechanical class-default extension per prereg cost_policy (disclosed)."""
    cm = json.loads((ROOT / "data/universe/cost_model_v10.json").read_text())
    ps = cm["per_symbol"]
    pre = json.loads(PREREG.read_text())
    fx_new = [s for s in pre["universe"]["fx"] if s not in ps]
    fxcls = [v for v in ps.values() if v.get("class") == "fx_cross"]
    med_pips = float(np.median([v["rt_typical_pips"] for v in fxcls]))
    med_swap = float(np.median([v.get("swap_night_frac", 5e-06) for v in fxcls]))
    for sym in fx_new:
        ce.per_symbol[sym] = {"class": "fx_cross", "unit": "pip",
                              "pip_size": 0.01 if sym.endswith("JPY") else 0.0001,
                              "rt_typical_pips": med_pips, "swap_night_frac": med_swap,
                              "provenance": "V58-CLASS-DEFAULT-MEDIAN (prereg, ASSUMED-TYPICAL)"}
    spx = dict(ps["SPXUSD"])
    for sym in pre["universe"]["indices"]:
        base = ALIAS.get(sym, sym)
        if base not in ps:
            ce.per_symbol[base] = dict(spx)
            ce.per_symbol[base]["provenance"] = "V58-CLASS-DEFAULT-SPXUSD-COPY (prereg)"
    met = dict(ps["XAUUSD"])
    for sym in ("XPTUSD", "XPDUSD"):
        if sym not in ps:
            ce.per_symbol[sym] = dict(met)
            ce.per_symbol[sym]["provenance"] = "V58-CLASS-DEFAULT-XAUUSD-COPY (prereg)"
    for sym in pre["universe"]["crypto"]:
        if sym not in ce.sym_tier:
            ce.sym_tier[sym] = "t1_core" if sym in ("BTCUSDT", "ETHUSDT") else "t1_alt"
    # committed-entry gap completion (mechanical, disclosed): US30/GER40 legacy
    # per_symbol entries lack swap_night_frac (battery never ran them on d1);
    # fill with class-median conservative default, never touching the file
    cls_swaps = [v.get("swap_night_frac") for v in ps.values()
                 if v.get("swap_night_frac") is not None]
    med_swap_all = float(np.median(cls_swaps)) if cls_swaps else 5e-06
    for sym, cfg in ce.per_symbol.items():
        if "swap_night_frac" not in cfg:
            cfg["swap_night_frac"] = med_swap_all
            cfg["provenance"] = (cfg.get("provenance", "") +
                                 " | V58-COMMITTED-GAP-COMPLETED class-median swap (disclosed)")
    return ce


_ORIG_CE_INIT = vb.CostEngine.__init__


def _patched_ce_init(self):
    _ORIG_CE_INIT(self)
    _extend(self)


vb.CostEngine.__init__ = _patched_ce_init


def main():
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert psha == SHA_FILE.read_text().strip(), "prereg drift: %s" % psha
    pre = json.loads(PREREG.read_text())
    gf = json.loads(V51_GATES.read_text())["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_dd_max"],
            gf["cost2x_pf_min"], gf["p_t_max"], gf["bh_alpha"], gf["shuffle_seed"]) == \
        (50, 1.5, 15, 1.5, 0.05, 0.05, 1234), "frozen gate drift"
    log("prereg sha16 %s verified BEFORE run; gates frozen" % psha)

    ce = vb.CostEngine()  # patched __init__ applies prereg class-default extension

    scens, order = {}, []
    for cls in ("fx", "crypto", "metals", "indices"):
        for sym in pre["universe"][cls]:
            base = ALIAS.get(sym, sym)
            for fid in pre["families"]:
                sid = "V58VA-%04d" % (len(order) + 1)
                scens[sid] = {"id": sid, "family_id": fid, "symbol": base, "tf": "d1",
                              "session": "all", "regime": "all", "intel_gate": "none",
                              "display_symbol": sym, "asset_class": cls}
                order.append(sid)
    assert len(order) == pre["n_declared"], len(order)
    ab1.SCENS.update(scens)
    _cache = {}

    def load(sid):
        if sid in _cache:
            return _cache[sid]
        try:
            rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
        except Exception as e:
            _cache[sid] = ("ERROR", type(e).__name__ + ": " + str(e)[:110])
            return _cache[sid]
        _cache[sid] = ("OK", [r for r in rows_all if r[13] == 1])
        return _cache[sid]

    # completed-bar trim cutoff: last completed d1 bar = run date 00:00Z (UTC)
    cutoff = calendar.timegm(time.gmtime()[:3] + (0, 0, 0, 0, 0, 0))
    res_all = []
    tA = time.time()
    for i, sid in enumerate(order):
        st, payload = load(sid)
        if st == "ERROR":
            res_all.append({"id": sid, "symbol": scens[sid]["display_symbol"],
                            "family_id": scens[sid]["family_id"],
                            "verdict": "ERROR", "error": payload})
            continue
        rows_oos = [r for r in payload if r[0] < cutoff]
        base_m = mm(rows_oos)
        c2x, p_t, shuf = {}, None, {}
        if base_m.get("n") and base_m.get("pf") is not None:
            c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in rows_oos])
            pnl = np.array([r[7] for r in rows_oos], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else None
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(rows_oos))
            fake = set(int(x) for x in m[:max(1, len(rows_oos) // 2)])
            shuf = mm([r for j, r in enumerate(rows_oos) if j in fake])
        fails = []
        if (base_m.get("n") or 0) < gf["filt_n_min"]:
            fails.append("filt.n<50")
        if (base_m.get("pf") or 0) < gf["filt_pf_min"]:
            fails.append("filt.pf<1.5")
        if (base_m.get("dd_pct_at_rung") or 99) > gf["filt_dd_max"]:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < gf["cost2x_pf_min"]:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if p_t is None or p_t > gf["p_t_max"]:
            fails.append("p_t>0.05")
        rec = {"id": sid, "symbol": scens[sid]["display_symbol"],
               "family_id": scens[sid]["family_id"], "asset_class": scens[sid]["asset_class"],
               "legs": {"oos": base_m, "cost2x": c2x, "shuffle": shuf, "p_t": p_t},
               "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        res_all.append(rec)
        if (i + 1) % 100 == 0:
            log("evaluated %d/%d (%.0fs)" % (i + 1, len(order), time.time() - tA))

    gate_passers_pre = sum(1 for r in res_all if r.get("verdict") == "PASS_pending_BH")
    pvals = [r["legs"]["p_t"] if r.get("verdict") == "PASS_pending_BH" else 1.0
             for r in res_all]
    order_p = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order_p, start=1):
        if pvals[i] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    surv_idx = set()
    if kmax > 0:
        for rank, i in enumerate(order_p, start=1):
            if rank <= kmax:
                surv_idx.add(i)
    for i, r in enumerate(res_all):
        if r.get("verdict") == "PASS_pending_BH" and i not in surv_idx:
            r["verdict"] = "FAIL_BH"
        elif r.get("verdict") == "PASS_pending_BH":
            r["verdict"] = "BH_SURVIVOR"

    # pooled per-family promotion bar (VA4)
    fam_rows = {}
    for sid in order:
        st, payload = load(sid)
        if st == "OK":
            rows_oos = [r for r in payload if r[0] < cutoff]
            fam_rows.setdefault(scens[sid]["family_id"], []).extend(rows_oos)
    pooled = {}
    for fid, rows in sorted(fam_rows.items()):
        m = mm(rows)
        c2x = mm([g1.rerow_cost(r, ce, 2.0) for r in rows])
        pnl = np.array([r[7] for r in rows], dtype=np.float64)
        p_t = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else None
        by_sym = {}
        for r in rows:
            by_sym[r[15]] = by_sym.get(r[15], 0) + 1
        syms10 = sum(1 for v in by_sym.values() if v >= 10)
        mid = 1735689600  # 2025-01-01 boundary (ts_in col 0)
        h1p = float(sum(r[7] for r in rows if r[0] < mid))
        h2p = float(sum(r[7] for r in rows if r[0] >= mid))
        checks = {"n>=200": (m.get("n") or 0) >= 200,
                  "syms10>=2": syms10 >= 2,
                  "wr>=0.55": (m.get("wr") or 0) >= 0.55,
                  "pf>=1.5": (m.get("pf") or 0) >= 1.5,
                  "dd<=15": (m.get("dd_pct_at_rung") or 99) <= 15,
                  "cost2x.pf>=1.5": (c2x.get("pf") or 0) >= 1.5,
                  "cost2x.expR>0": (c2x.get("exp_R") or -9) > 0,
                  "p_t<=0.05": p_t is not None and p_t <= 0.05,
                  "both_halves_netpos": h1p > 0 and h2p > 0}
        pooled[fid] = {"pooled": m, "cost2x": c2x, "p_t": p_t,
                       "symbols_with_10": syms10, "half_pnl": {"2024H2_2025H1": h1p, "2025H2_2026": h2p},
                       "checks": checks, "verdict": "PASS_PENDING_STAGING" if all(checks.values()) else "FAIL"}

    out = {"schema": "v58-va-results", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "phase": "5G-FULL (v58)", "prereg_sha16": psha, "n_declared": pre["n_declared"],
           "gates_source": "docs/preregistration/v51_yf_research_prereg.json#gates (VERBATIM frozen)",
           "results": res_all,
           "counts": {"cells": len(res_all),
                      "errors": sum(1 for r in res_all if r["verdict"] == "ERROR"),
                      "gate_passers": gate_passers_pre,
                      "bh_survivors": sum(1 for r in res_all if r["verdict"] == "BH_SURVIVOR")},
           "pooled_families": pooled,
           "bind_candidates": [f for f, v in pooled.items() if v["verdict"] == "PASS_PENDING_STAGING"],
           "disclosures": [
               "filt==base (NO predicate filter in VA): filt_pf_vs_base + shuffle-vs-filt computed mechanically but non-discriminative (prereg N/A scope, NOT relaxation)",
               "intel_gate=none (prereg disclosure: COT/funding fail-open for new symbols)",
               "completed-bar trim at run-date 00:00Z UTC (R220)",
               "class-default cost entries for new symbols (prereg cost_policy, ASSUMED-TYPICAL disclosed)",
               "d1 replay semantics UNVALIDATED: registry_v10 contains ZERO d1 scenarios (battery tfs m15/m30/h1/h4 only); replay_fast fills intrabar stops at stop price WITHOUT gap adjustment => d1 holds across weekend gaps UNDERSTATE losses (long bias in uptrends); cell-level BH survivors are ENGINE-UNVALIDATED findings, NOT staged and NOT bound; a gap-adjusted d1 replay prereg is required before any d1 finding is trusted",
               "DATA_SHORT symbols (cells ERROR, disclosed verbatim): MATICUSDT 12 cells (254 rows 2024-01-01->2024-09-10, Binance renamed MATIC->POL; prereg POLUSDT fallback did NOT trigger because fetch guard was 50 rows vs battery 300-row floor — fetch-logic shortfall disclosed). US30's earlier 10 ERROR cells were RESOLVED via the disclosed swap-gap completion below (750-row series loads fine)",
               "committed cost-model gap completed mechanically: legacy US30 (and GER40) per_symbol entries lacked swap_night_frac (battery never ran them on d1); class-median conservative setdefault applied per CostEngine instance, committed file untouched (disclosed)",
               "binding action for PASS families: staged INERT + FORWARD-ONLY shadow (rc=7, no orders; demo/live owner-gated)",
               "counters namespace untouched: hist 8,125,655 never_summed"]}
    OUT.write_text(json.dumps(out, indent=1))
    print("WROTE", OUT.name, "| cells:", out["counts"]["cells"],
          "| gate-passers:", out["counts"]["gate_passers"],
          "| BH survivors:", out["counts"]["bh_survivors"],
          "| pooled PASS:", out["bind_candidates"])


if __name__ == "__main__":
    main()
