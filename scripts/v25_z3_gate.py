#!/usr/bin/env python3
"""Z3 gate decision per variant (pre-registered gate from trackd_grid_v25.json) + P5
multiple-testing summary (BH-FDR from results file, coarse CSCV PBO from OOS pnl arrays).
Writes data/battery/trackd_v25_gate.json. NO decisions outside the pre-registered gate.
"""
import json, pathlib, sys
import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT / "scripts"))
from v25_z3_trackd_backtest import cscv_pbo, bh_fdr  # noqa: E402

G = json.loads((ROOT / "docs" / "preregistration" / "trackd_grid_v25.json").read_text())
R = json.loads((ROOT / "data" / "battery" / "trackd_v25_results.json").read_text())
res = R["results"]
gate = G["gate"]

rows = {}
for vid, r in res.items():
    if "oos" not in r:
        rows[vid] = {"status": "NO_TRADES", "fail_reasons": ["no trades"]}
        continue
    oos, full, p5, sens, bias = r["oos"], r["full"], r["p5"], r["cost_sensitivity"], r["bias_tests"]
    fails = []
    if oos["n"] < gate["oos_min_n"]:
        fails.append("oos_n<%d (n=%d)" % (gate["oos_min_n"], oos["n"]))
    if oos.get("wr", 0) < gate["oos_wr_min"]:
        fails.append("oos_wr<%.2f (%.3f)" % (gate["oos_wr_min"], oos.get("wr", 0)))
    if oos.get("pf", 0) < gate["oos_pf_min"]:
        fails.append("oos_pf<%.2f (%.3f)" % (gate["oos_pf_min"], oos.get("pf", 0)))
    if oos.get("exp_R", 0) <= gate["oos_expR_min"]:
        fails.append("oos_expR<=%.2f (%.3f)" % (gate["oos_expR_min"], oos.get("exp_R", 0)))
    if full.get("dd_pct_at_rung", 0) > gate["dd_rung_full_max_pct"]:
        fails.append("dd_rung>%.1f%% (%.1f)" % (gate["dd_rung_full_max_pct"], full.get("dd_pct_at_rung", 0)))
    # P2 costs: exp_R_oos > 0 at all multipliers
    for m in ("0.5", "1.0", "2.0"):
        e = sens.get(m, {}).get("oos", {}).get("exp_R")
        if e is None or e <= 0:
            fails.append("P2_cost_%sx_expR<=0 (%s)" % (m, e))
    # P3 bias: shift1 must collapse (expR below half of base), shuffle must collapse (<=0)
    sh = bias.get("shift1_oos", {})
    if sh.get("exp_R", 0) > oos.get("exp_R", 0) * 0.5:
        fails.append("P3_shift1_no_collapse (shift expR=%.3f)" % sh.get("exp_R", 0))
    sf = bias.get("shuffle_oos", {})
    if sf.get("exp_R", 0) > 0:
        fails.append("P3_shuffle_no_collapse (%.3f)" % sf.get("exp_R", 0))
    for side in ("lo", "hi"):
        pb = bias.get("params_%s_oos" % side, {})
        if pb.get("wr", 0) < 0.52 or pb.get("pf", 0) < 1.2:
            fails.append("P3_params_%s (wr=%.3f pf=%.3f)" % (side, pb.get("wr", 0), pb.get("pf", 0)))
    for half in ("oos_h1", "oos_h2"):
        h = bias.get(half, {})
        if h.get("exp_R", 0) <= 0:
            fails.append("P3_%s_expR<=0 (%.3f)" % (half, h.get("exp_R", 0)))
    # P4 coverage: >=2 regimes (n>=10 each) AND >=2 sessions (n>=10 each) in OOS
    rc = {k: v for k, v in oos.get("regime_counts", {}).items() if v >= 10}
    sc = {k: v for k, v in oos.get("session_counts", {}).items() if v >= 10}
    if len(rc) < 2:
        fails.append("P4_regimes<2 (%s)" % oos.get("regime_counts"))
    if len(sc) < 2:
        fails.append("P4_sessions<2 (%s)" % oos.get("session_counts"))
    # P5 DSR
    dsr = p5.get("dsr")
    if dsr is None or dsr < 0.95:
        fails.append("P5_DSR<0.95 (%s)" % dsr)
    rows[vid] = {"status": "PASS" if not fails else "FAIL",
                 "fail_reasons": fails[:12],
                 "oos": {k: oos.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung", "sr_per_trade")},
                 "full": {k: full.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                 "dsr": dsr, "psr": p5.get("psr"), "pvalue_t": p5.get("pvalue_t")}

npass = sum(1 for v in rows.values() if v["status"] == "PASS")
pvals = {vid: r["p5"]["pvalue_t"] for vid, r in res.items()
         if "oos" in r and r["oos"].get("n", 0) >= 20 and (r.get("p5") or {}).get("pvalue_t") is not None}
fdr = bh_fdr(pvals, 0.10)
try:
    pnl = np.load(ROOT / "data" / "battery" / "trackd_v25_oos_pnl.npz")
    var_pnls = {k: pnl[k] for k in pnl.files if len(pnl[k]) >= 20}
    pbo = cscv_pbo(var_pnls)
except Exception as e:  # noqa: BLE001
    pbo = {"pbo": None, "note": "cscv failed: %s" % e}

out = {"generated_utc": R["generated_utc"], "grid_sha256": R["grid_sha256"],
       "n_trials": R["n_trials"], "n_pass": npass, "n_fail": len(rows) - npass,
       "decision_summary": ("ALL %d variants FAIL the pre-registered gate -> Track D cycle-1 = "
                            "HONEST ZERO, none enqueued to forward confirmation (per grid on_fail: "
                            "retire verbatim + lesson). PASS SET remains 0." % (len(rows) - npass))
                            if npass == 0 else "%d/%d pass" % (npass, len(rows)),
       "variants": rows,
       "multiple_testing": {"bh_fdr_q010": fdr, "cscv_pbo": pbo,
                            "n_trials_disclosed": R["n_trials"]}}
(ROOT / "data" / "battery" / "trackd_v25_gate.json").write_text(json.dumps(out, indent=1) + "\n")
print(out["decision_summary"])
for vid, v in rows.items():
    print(vid, v["status"], "| oos n=%s wr=%s pf=%s expR=%s | %s" % (
        v.get("oos", {}).get("n"), v.get("oos", {}).get("wr"), v.get("oos", {}).get("pf"),
        v.get("oos", {}).get("exp_R"), "; ".join(v["fail_reasons"][:3])))
print("BH-FDR rejections:", [k for k, d in fdr.items() if d["rej_fdr"]])
print("PBO:", pbo.get("pbo"))
