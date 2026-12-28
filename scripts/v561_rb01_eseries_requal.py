#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RB0 A/B red-team proof + RB1 E-series re-qualification.

For each of the 17 bound Track-DA cells (E-series BH survivors, v54.1 ZC1):
  - recompute the base OOS rows (engine-exact, cc.corrected_bias_rows);
  - filter with the ORIGINAL (forming-bar, I-54.6-flawed) predicates AND the
    RB0 corrected copy (v561_families_e_completed, canonical completed-bar);
  - apply the VERBATIM frozen gates (50/1.5/1.2/15/1.5/0.05/0.05/1234) to both;
  - verdict per R221: REQUALIFIED_COMPLETED_BAR only if corrected legs pass;
    else VOID_I546_FORMING_BAR (retire/freeze; forward accrual unaffected);
  - audit forming-bar reads (violation count) for d1-reading tags.

No BH re-selection (the 17-cell set is fixed/bound, not re-mined). Sandbox
heavy compute per R101/R143; NO orders; counters untouched; rc=7 compatible.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
import v54_families_e as fe_orig    # noqa: E402 (flawed, kept frozen)
import v561_families_e_completed as fe_corr  # noqa: E402 (RB0)
import v561_completed_bar as cb     # noqa: E402
from v543_te1_mine_z1 import gate_full, mm  # noqa: E402

SPEC = ROOT / "data/preregistration/trackda_cells_v54.json"
V51_PREREG = ROOT / "docs/preregistration/v51_yf_research_prereg.json"
OUT = ROOT / "data/battery/v561_rb01_eseries_requal.json"
D1_TAGS = {"EC", "EF", "EJ", "EN", "EP"}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def close(a, b, tol):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def main():
    gf = json.loads(V51_PREREG.read_text())["gates"]
    assert (gf["filt_n_min"], gf["filt_pf_min"], gf["filt_pf_vs_base"],
            gf["filt_dd_max"], gf["cost2x_pf_min"], gf["p_t_max"],
            gf["bh_alpha"], gf["shuffle_seed"]) == (50, 1.5, 1.2, 15, 1.5,
                                                    0.05, 0.05, 1234)
    spec = json.loads(SPEC.read_text())
    cells = spec["cells"]
    assert len(cells) == 17
    sha_orig = hashlib.sha256((ROOT / "scripts/v54_families_e.py").read_bytes()).hexdigest()[:16]
    sha_corr = hashlib.sha256((ROOT / "scripts/v561_families_e_completed.py").read_bytes()).hexdigest()[:16]
    assert sha_orig == spec["predicates_module_sha16"], \
        f"original module drift: {sha_orig}"
    log("module shas: orig %s == spec-pin, corr %s" % (sha_orig, sha_corr))
    ce = vb.CostEngine()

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

    need_syms = sorted({c["symbol"] for c in cells} | {"XAUUSD", "XAGUSD"})
    S = {}
    for sym in need_syms:
        for tf in ("h1", "h4", "d1"):
            s = own(sym, tf)
            if s is not None:
                S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d entries" % len(S))

    _bases = {}

    def base_rows(sid):
        if sid not in _bases:
            rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
            _bases[sid] = [r for r in rows_all if r[13] == 1]
        return _bases[sid]

    out_cells = []
    counts = {"REQUALIFIED_COMPLETED_BAR": 0, "VOID_I546_FORMING_BAR": 0,
              "GATE_FAIL_BOTH": 0}
    tA = time.time()
    for ci, c in enumerate(cells):
        sid = c["base_sid"]
        sym, tag, k = c["symbol"], c["tag"], c["k"]
        h1 = S.get("%s_h1" % sym)
        h4 = S.get("%s_h4" % sym)
        d1 = S.get("%s_d1" % sym)
        xau, xag = S.get("XAUUSD_h1"), S.get("XAGUSD_h1")
        xau_d1, xag_d1 = S.get("XAUUSD_d1"), S.get("XAGUSD_d1")
        rows_oos = base_rows(sid)
        base_m = mm(rows_oos)

        kept_o, kept_c, viol = [], [], 0
        for r in rows_oos:
            ts, dirn = int(r[0]), (1 if r[1] == 1 else -1)
            co = fe_orig.fam_cond(tag, k, ts, dirn, h1, h4, d1,
                                  xau, xag, xau_d1, xag_d1)
            cc_ = fe_corr.fam_cond(tag, k, ts, dirn, h1, h4, d1,
                                   xau, xag, xau_d1, xag_d1)
            if co:
                kept_o.append(r)
                if tag in D1_TAGS and d1 is not None:
                    j_flawed = int(__import__("numpy").searchsorted(
                        d1["ts"], ts, side="right")) - 1
                    if not cb.completed_at(d1["ts"], j_flawed, ts, 86400):
                        viol += 1
            if cc_:
                kept_c.append(r)
        fo, c2o, sho, pto, fails_o = gate_full(rows_oos, kept_o, base_m, gf, ce)
        fc, c2c, shc, ptc, fails_c = gate_full(rows_oos, kept_c, base_m, gf, ce)

        # parity sanity: original legs must reproduce the bind-time metrics
        spec_f = c["filt_oos"]
        parity = (fo.get("n") == spec_f.get("n")
                  and close(fo.get("wr"), spec_f.get("wr"), 5e-4)
                  and close(fo.get("pf"), spec_f.get("pf"), 5e-4)
                  and close(fo.get("exp_R"), spec_f.get("exp_R"), 5e-4))

        if fails_c:
            verdict = "VOID_I546_FORMING_BAR" if fails_o == [] else "GATE_FAIL_BOTH"
        else:
            verdict = "REQUALIFIED_COMPLETED_BAR" if fails_o == [] else \
                "GATE_FAIL_BOTH"
        counts[verdict] += 1
        out_cells.append({
            "id": c["id"], "mine_id": c["mine_id"], "base": sid,
            "symbol": sym, "tf": c["tf"], "tag": tag, "k": k,
            "orig_filt": fo, "orig_fails": fails_o,
            "corr_filt": fc, "corr_fails": fails_c,
            "orig_vs_spec_parity": parity,
            "forming_violations_under_flawed": viol if tag in D1_TAGS else None,
            "verdict": verdict,
        })
        log("cell %2d/%d %s [%s %s] orig n=%s pf=%s -> corr n=%s pf=%s : %s"
            % (ci + 1, len(cells), c["id"], tag, k, fo.get("n"),
               fo.get("pf"), fc.get("n"), fc.get("pf"), verdict))

    out = {
        "schema": "v561-rb01-eseries-requal",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "phase": "6C-FULL (v56.1)",
        "spec": "data/preregistration/trackda_cells_v54.json (sha16 %s)" %
                spec["predicates_module_sha16"],
        "modules": {"orig_flawed": "v54_families_e.py (sha16 %s)" % sha_orig,
                    "corrected": "v561_families_e_completed.py (sha16 %s)" % sha_corr,
                    "canonical": "v561_completed_bar.py"},
        "gates": "VERBATIM frozen tuple (50/1.5/1.2/15/1.5/0.05/0.05/1234)",
        "method": "per-bound-cell re-qualification under R221 (no BH "
                  "re-selection; fixed bound set), forming-violation audit "
                  "for d1-reading tags",
        "counts": counts,
        "cells": out_cells,
        "runtime_s": round(time.time() - tA, 1),
        "disclosures": [
            "R221: no bind/reliance of any survivor until completed-bar "
            "re-qualification passes; voided cells retire/freeze verbatim",
            "forward accrual unaffected (live reads carry no future info)",
            "5 non-d1 tags (EB/EE/EI/EK/EO) expected unchanged: corrected "
            "legs == original legs (no d1 read)",
        ],
    }
    OUT.write_text(json.dumps(out, indent=1))
    print("WROTE", OUT.name, "| counts:", counts,
          "| parity mismatches:",
          sum(1 for x in out_cells if not x["orig_vs_spec_parity"]))


if __name__ == "__main__":
    main()
