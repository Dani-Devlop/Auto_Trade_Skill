#!/usr/bin/env python3
"""v57.3 WA2/WA3 — MASSIVE WALK-FORWARD RUN (R224): 84 bound cells x FX15 +
metals + crypto50 (+indices best-effort), anchored purged+embargo walk-forward,
engine-exact, NO lookahead. Compute-budget honesty: wall-clock cap, ACHIEVED
counts disclosed vs targets (never fake). BH-FDR alpha 0.05 across full grid.
Prereg sha16 asserted BEFORE run (R13)."""
import hashlib, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v573_wa1_engine as wa        # noqa: E402

OUT = ROOT / "data/battery/v573_wa_run.json"
CAP_MIN = 60
SPEC = {
    "AJ": ("trackaj_cells_v471.json", "25876d975839b407"),
    "AK": ("trackak_cells_v48.json", "b44ee00f9d619f2e"),
    "AO": ("trackao_cells_v49.json", "9a2171488842fd5b"),
    "AQ": ("trackaq_cells_v49.json", "a196cc8b38f78f2a"),
    "AD": ("trackad_cells_v49.json", "df66400fd5c96e27"),
    "AS": ("trackas_cells_v51.json", "c8939121535e2e80"),
    "AT": ("trackat_cells_v51.json", "e9ce7255136a4c21"),
    "AU": ("trackau_cells_v51.json", "2ecb5b40d776eafe"),
    "BE1": ("trackbe1_cells_v53_2.json", "a29a8c8393da89fa"),
}

def log(m): print(time.strftime("%H:%M:%S"), m, flush=True)


def load_cells():
    cells = []
    for trk, (fn, sha) in SPEC.items():
        p = ROOT / "data/preregistration" / fn
        real = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        assert real == sha, "spec drift %s: %s" % (fn, real)
        d = json.loads(p.read_text())
        for c in d["cells"]:
            c = dict(c)
            c["_track"] = trk
            if trk == "AU":
                c["_weights_w6_plus_bias"] = [float(x) for x in d["weights_w6_plus_bias"]]
            cells.append(c)
    return cells


def symbols_order():
    pr = wa.prereg()[0]
    syms = []
    syms += [("FX", s) for s in pr["symbols"]["fx15"]]
    syms += [("METAL", s) for s in pr["symbols"]["metals"]]
    man = json.loads((ROOT / "data/universe/manifest_v573_wa.json").read_text())
    c_ok = sorted({k.rsplit("_", 1)[0] for k in man["crypto"] if k.endswith("_d1")})
    syms += [("CRYPTO", s) for s in c_ok if s in pr["symbols"]["crypto50"]]
    idx = sorted(man.get("indices", {}).keys())
    syms += [("INDEX", s) for s in idx]
    return syms, man


def main():
    pr, psha = wa.prereg()
    cells = load_cells()
    syms, man = symbols_order()
    log("prereg sha16 %s verified; cells=%d symbols=%d" % (psha, len(cells), len(syms)))
    t0 = time.time()
    res_all, passers = [], []
    bar_tests = fold_tests = 0
    rows_cache = {}
    done = skipped = 0
    by_base = {}
    for c in cells:
        by_base.setdefault(c["base_sid"], []).append(c)
    fold_cache = {}
    for grp, symbol in syms:
      if time.time() - t0 > CAP_MIN * 60:
        log("BUDGET CAP hit before %s — stopping (achieved disclosed)" % symbol)
        break
      for sid, group in sorted(by_base.items()):
            sc = wa.ab1.SCENS.get(sid)
            rows = None
            base_err = None
            if sc is None:
                base_err = "base.registry_missing"
            elif time.time() - t0 > CAP_MIN * 60:
                base_err = "budget_cap_skipped"
                skipped += len(group)
            else:
                rows, base_err = wa.rows_for(sid, symbol)
            folds = None
            if rows and sc is not None:
                key = (symbol, sc["tf"])
                if key not in fold_cache:
                    s = wa._wa_load_series(symbol, sc["tf"])
                    if s is None:
                        fold_cache[key] = ([], None)
                    else:
                        fold_cache[key] = (wa.wf_folds(s["n"]), s["ts"])
                folds, ts_arr = fold_cache[key]
            for c in group:
                done += 1
                rec = {"cell": c["id"], "track": c["_track"], "base": sid,
                       "symbol": symbol, "verdict": "FAIL", "fails": [], "n_test": 0}
                if base_err == "base.registry_missing":
                    rec["fails"].append("base.registry_missing")
                    res_all.append(rec); continue
                if base_err == "budget_cap_skipped":
                    rec["fails"].append("budget_cap_skipped")
                    res_all.append(rec); continue
                if rows is None:
                    rec["fails"].append("computability.%s" % (base_err or "engine_error"))
                    res_all.append(rec); continue
                if not rows:
                    rec["fails"].append("engine.n_rows_0")
                    res_all.append(rec); continue
                if not folds:
                    rec["fails"].append("wf.folds_too_short")
                    res_all.append(rec); continue
                try:
                    kept = wa.filter_rows(c['_track'], c, rows, symbol)
                except Exception as e:  # noqa: BLE001
                    rec["fails"].append("filter.%s:%s" % (type(e).__name__, str(e)[:80]))
                    res_all.append(rec); continue
                per_fold, pooled = wa.fold_eval(kept, folds, ts_arr)
                bt = sum(f["bar_tests"] for f in per_fold)
                bar_tests += bt; fold_tests += len(folds)
                m = g1.pool_metrics(pooled)
                sp = wa.sharpe_pt(pooled)
                rec.update({"n_test": m.get("n", 0), "wr": m.get("wr"), "pf": m.get("pf"),
                            "exp_R": m.get("exp_R"), "dd_pct_at_rung": m.get("dd_pct_at_rung"),
                            "sharpe_pt": sp, "folds": len(folds), "bar_tests": bt,
                            "fold_tests": len(folds), "per_fold_n": [f.get("n", 0) for f in per_fold]})
                pnl = np.array([r[7] for r in pooled], dtype=np.float64)
                rec["p_t"] = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else 1.0
                fails = []
                if (m.get("exp_R") or -9) <= 0: fails.append("exp<=0")
                if (m.get("pf") or 0) <= 1.5: fails.append("pf<=1.5")
                if (m.get("dd_pct_at_rung") or 99) >= 15: fails.append("dd>=15")
                if (m.get("wr") or 0) <= 0.5: fails.append("wr<=0.5")
                if (sp or 0) <= 1.0: fails.append("sharpe<=1.0")
                if not fails:
                    rec["verdict"] = "PASS_pending_BH"
                    if rec["n_test"] < 30:
                        rec["thin_n"] = True
                    passers.append(rec)
                else:
                    rec["fails"] = fails
                res_all.append(rec)
                if done % 250 == 0:
                    log("evaluated %d combos | bar_tests=%d | gate-passers=%d (%.0fs)"
                        % (done, bar_tests, len(passers), time.time() - t0))
      for k in [k for k in list(rows_cache) if k[1] == symbol]:
        rows_cache.pop(k, None)
      fold_cache.clear()
      if time.time() - t0 > CAP_MIN * 60:
        log("BUDGET CAP hit after %s — stopping (achieved disclosed)" % symbol)
        break
    # BH-FDR alpha 0.05 across the FULL evaluated grid
    pvals = [r.get("p_t", 1.0) if r.get("verdict") == "PASS_pending_BH" else 1.0
             for r in res_all]
    m_ = len(pvals)
    order = sorted(range(m_), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / m_) * 0.05:
            kmax = rank
    surv = []
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                surv.append(res_all[i])
    el = time.time() - t0
    out = {"schema": "v573-wa-walkforward-run", "phase": "4C-FULL-MASSIVE+WF (v57.3)",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg_sha16": psha, "sandbox_side": True,
           "cells_declared": len(cells), "symbols_order": [s for _, s in syms],
           "combos_attempted": done, "combos_declared_total": len(cells) * len(syms),
           "bar_tests_achieved": bar_tests, "fold_tests_achieved": fold_tests,
           "targets_R224": pr["test_units"]["targets"],
           "gate_passers": len(passers), "bh_survivors": [
               {k: r[k] for k in ("cell", "track", "base", "symbol", "n_test", "wr",
                                  "pf", "exp_R", "dd_pct_at_rung", "sharpe_pt", "p_t",
                                  "bar_tests", "thin_n") if k in r} for r in surv],
           "budget": {"cap_min": CAP_MIN, "elapsed_s": round(el, 1),
                      "hit_cap": el > CAP_MIN * 60, "combos_skipped_by_cap": skipped},
           "results": res_all,
           "disclosures": [
               "engine-exact registry retarget (symbol swap ONLY); sha-pinned predicate modules asserted at load",
               "anchored WF train40/test20/step20/max8/embargo24; purge = entry-ts in test window only; frozen cells (NO refit, NO selection)",
               "bar_test unit maps to R224 'tests'; fold_test disclosed separately; ACHIEVED vs target verbatim (never fake)",
               "budget cap %d min wall clock; combos beyond cap => budget_cap_skipped disclosed" % CAP_MIN,
               "missing series / engine errors => computability FAIL disclosed (never fabricated)",
               "Sharpe unit = per-trade mean(net_r)/std(net_r) (prereg-pinned)",
               "gates R224 VERBATIM; NO n>=30 added; forward n>=30 verdict gates R142/R145 UNCHANGED",
               "never summed with historical 8,125,655; forward counters untouched"]}
    OUT.write_text(json.dumps(out, indent=1))
    log("WROTE %s | combos=%d/%d | bar_tests=%d | gate-passers=%d | BH survivors=%d (%.0fs)"
        % (OUT.name, done, len(cells) * len(syms), bar_tests, len(passers), len(surv), el))


if __name__ == "__main__":
    main()
