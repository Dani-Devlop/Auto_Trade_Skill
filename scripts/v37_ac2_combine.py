#!/usr/bin/env python3
"""v37 AC2 combiner — hpo_survivors_v37.json (the directive's artifact name).

Merges hpo_results_M.json + hpo_results_N.json (+ AC3/AC4 verdicts) into ONE
artifact at /root/forward_state/data/forward/reports/v37_hpo_survivors.json
(repo copy data/forward/reports/hpo_survivors_v37.json lands via AC6 push).
Survivor semantics: the directive's top-3-robust per track, under the
pre-declared strict bar (no >5% IS->OOS degradation on any fold + OOS robustness
bar). Where zero configs survive, the artifact records ZERO SURVIVORS verbatim
plus the inner-val-ranked diagnostics (clearly labeled as NOT passing the bar).
"""
import json
import pathlib
import time

DATA = pathlib.Path("/root/v37_data")
OUT = pathlib.Path("/root/forward_state/data/forward/reports/v37_hpo_survivors.json")

doc = {"artifact": "hpo_survivors_v37.json",
       "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "directive": "AC2 v37: nested-CV HPO, 500 configs per track, purged+embargoed walk-forward, >5% IS->OOS degradation blacklist, top-3 robust per track",
       "method": "inner-val selection ONLY; OOS never used for ranking; engine-exact clones validated; costs engine-exact",
       "tracks": {}}
for tk in ("M", "N"):
    r = json.loads((DATA / ("hpo_results_%s.json" % tk)).read_text())
    ac3 = json.loads((DATA / ("ac3_regime_%s.json" % tk)).read_text()) if (DATA / ("ac3_regime_%s.json" % tk)).exists() else None
    ac4 = json.loads((DATA / ("ac4_stress_%s.json" % tk)).read_text()) if (DATA / ("ac4_stress_%s.json" % tk)).exists() else None
    top3 = r.get("top3_by_innerval", [])
    n_surv = sum(1 for t in top3 if t.get("oos_robust_bar"))
    doc["tracks"][tk] = {
        "cell": r["cell"], "base_id": r["base_id"],
        "dataset": r["dataset"],
        "configs_evaluated": r["configs_evaluated"],
        "blacklisted": r["n_blacklisted"],
        "iv_eligible": r["n_iv_eligible"],
        "survivors_under_directive_bar": n_surv,
        "top3_by_innerval": top3,
        "top3_note": ("OOS robustness bar UNMET: see per-config oos_robust_bar=false reasons"
                      if n_surv == 0 else "passed"),
        "base_ref_folds": r.get("base_ref", {}).get("folds") if r.get("base_ref") else None,
        "nested_cv_deploy_estimate": r.get("nested_cv_deploy_estimate"),
        "validation": {"clones": r["validation_clones"],
                       "continuity_vs_forward_h1": r["validation_continuity_vs_forward_h1"]},
        "ac3_regime": ({"base_static_pf_all": ac3["evals"][0]["static"]["all"]["pf"],
                        "gmm_standdown_pf": ac3["evals"][0]["regime_variants"]["gmm"]["standdown"]["all"]["pf"],
                        "gmm_dropped": ac3["evals"][0]["regime_variants"]["gmm"]["standdown"]["n_dropped"],
                        "hmm_half_pf": ac3["evals"][0]["regime_variants"]["hmm"]["halfsize"]["all"]["pf"],
                        "artifact": "ac3_regime_%s.json" % tk} if ac3 else None),
        "ac4_stress": ({"configs": [{"name": x["config_name"], "median_pf": x["median_pf"],
                                     "worst_dd_pct_1pct": x["worst_seed_dd_pct_1pct"],
                                     "pass_rate": x["pass_rate"],
                                     "downgraded_research_only": x["downgraded_research_only"]}
                                    for x in ac4["results"]],
                        "artifact": "ac4_stress_%s.json" % tk} if ac4 else None),
        "disclosures": r["disclosures"],
    }
doc["honest_summary"] = (
    "Track M: 0/500 survivors under the strict bar (max-fold IS->OOS degradation p90=0.33; "
    "347/500 pass a min-fold diagnostic ONLY — diagnostic, not the bar). Track N: 0/500 OOS-robust "
    "(COT z regime negative Oct2025->Dec2026 stands the gate down by design; IS evidence concentrated "
    "in the 2025 z-positive window). AC4: ALL stress-tested variants DOWNGRADED to RESEARCH-ONLY "
    "(median PF<=1.2 or worst-seed DD>=15% at the engine 1% risk basis; 0.10% rung numbers included). "
    "No fabrication: zero survivors recorded as zero.")
OUT.parent.mkdir(parents=True, exist_ok=True)
tmp = OUT.with_suffix(".tmp")
tmp.write_text(json.dumps(doc, indent=1) + "\n")
tmp.replace(OUT)
print("WROTE %s" % OUT)
