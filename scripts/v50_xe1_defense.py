#!/usr/bin/env python3
"""v50.1 XE1 OVERFITTING-DEFENSE RE-RUN on Track AO (19 cells) + Track AQ (1
cell) — R125/R145: SPA-consistent verdict governs backtest-only promotion
(refused for AJ/AK in v49.1 WC; AO/AQ re-tested here with the IDENTICAL
machinery). Sandbox-side R101. Prereg = the ORIGINAL mining preregs (committed
BEFORE the runs: 7313d2c WH2 / 8ecb870 WH5); this is a RE-RUN of the defense,
not a new hypothesis search (no re-shopping). Honest disclosure: PBO CSCV is
NOT-COMPUTABLE for AQ (N=1 cell) — disclosed, not fudged."""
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
import v49_families_m as ffm        # noqa: E402
import v49_wc_defense as wc         # noqa: E402

OUT = ROOT / "data/battery/v50_xe1_defense_ao_aq.json"
out = {"schema": "v50.1-XE1-defense-AO-AQ", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "sandbox_side": True, "machinery": "v49_wc_defense (CSCV PBO S=16 / DSR null / Hansen SPA stationary bootstrap B=500 L=5 seed pinned) - IDENTICAL to v49.1 WC"}


def replay_ao():
    cells, bases, S = wc.load_universe(str(ROOT / "docs/preregistration/v49_wh2_mining_prereg_m1.json"), ffm, "AO")
    spec = json.loads((ROOT / "data/preregistration/trackao_cells_v49.json").read_text())
    surv_ids = [c["mine_id"] for c in spec["cells"]]
    cell_ids = [c["id"] for c in cells]
    missing = [s for s in surv_ids if s not in cell_ids]
    assert not missing, "AO survivor ids not replayed: %s" % missing
    # replay parity vs committed mine results (n + exp_R + pf)
    mine = json.loads((ROOT / "data/battery/v49_wh2_m1_mine.json").read_text())
    mine_by_id = {r["id"]: r["legs"]["filt_oos"] for r in mine["results"]}
    mism = []
    for c in cells:
        R = np.array([t[1] for t in c["trades"]])
        if not len(R):
            continue
        gw = R[R > 0].sum(); gl = abs(R[R <= 0].sum())
        pf = float(gw / gl) if gl > 0 else 999.0
        ref = mine_by_id.get(c["id"])
        if ref and (len(R) != ref.get("n") or abs(float(R.mean()) - ref["exp_R"]) > 1e-3 or abs(pf - ref["pf"]) > 1e-3):
            mism.append(c["id"])
    return cells, bases, S, surv_ids, mism


t0 = time.time()
cells, bases, S, surv_ids, mism = replay_ao()
print("AO replayed: %d cells, survivors %d, parity mismatches %d (%.0fs)" % (len(cells), len(surv_ids), len(mism), time.time() - t0))
M, dwin = wc.day_matrix(cells)
cell_ids = [c["id"] for c in cells]
surv_cols = [cell_ids.index(s) for s in surv_ids]
pbo, combos = wc.cscv_pbo(M)
dsr = wc.deflated_sharpe(cells, surv_ids, min_n_universe=50)
spa = wc.spa_white(M, surv_cols)
wc.prereg = json.loads((ROOT / "docs/preregistration/v49_wh2_mining_prereg_m1.json").read_text())
reg = wc.wc4_regime(cells, surv_ids, bases, S, wc.prereg)
stat = wc.wc5_stationarity(cells, surv_ids)
gate = (pbo < 0.5) and (dsr["median_deflated_edge"] > 0) and (spa["spa_consistent_p"] < 0.05)
out["AO"] = {"N_cells": len(cells), "n_survivors": len(surv_ids), "replay_parity_mismatches": len(mism),
             "day_window": dwin, "PBO": round(pbo, 4), "cscv_combos": combos,
             "deflated_sharpe": dsr, "SPA": spa, "wc4_regime": reg, "wc5_stationarity": stat,
             "wc6_gate": "PASS" if gate else "FAIL",
             "disposition": "BIND AO was owner-authorized BEFORE this re-run (XA0 executed 22:11:25Z); per R145 ANY SPA-consistent FAIL => exploratory => NO backtest-only promotion; forward accrual is the verdict authority; if FAIL: forward-only SERIES-PENDING register (XB5)"}
print("AO: PBO=%.4f DSR_med=%.4f SPA u/c/l=%.4f/%.4f/%.4f -> wc6 %s" % (
    pbo, dsr["median_deflated_edge"], spa["spa_upper_p"], spa["spa_consistent_p"], spa["spa_lower_p"], out["AO"]["wc6_gate"]))

# ---- AQ single cell (SPA+DSR computable; PBO NOT-COMPUTABLE N=1 disclosed) ----
t0 = time.time()
pr5 = json.loads((ROOT / "docs/preregistration/v49_wh5_seasonality_prereg.json").read_text())
spec_aq = json.loads((ROOT / "data/preregistration/trackaq_cells_v49.json").read_text())
sid = spec_aq["cells"][0]["base_sid"]
rows_all, _bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
sc = ab1.SCENS[sid]
b = {"rows_oos": [r for r in rows_all if r[13] == 1], "symbol": sc["symbol"], "tf": sc["tf"]}
lo, hi = (int(x) for x in spec_aq["cells"][0]["hour_band_utc"].split("-"))
kept = []
for r in b["rows_oos"]:
    ts = int(r[0])
    hr = (ts // 3600) % 24
    dow = time.gmtime(ts).tm_wday
    cls = "weekday" if dow < 5 else "weekend"
    inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
    if inb and cls == spec_aq["cells"][0]["dow_class"]:
        kept.append((int(r[0]), float(r[7]), int(r[12])))
aq_cells = [{"id": "TRACKAQ-001", "sid": sid, "symbol": b["symbol"], "tag": "SEAS", "k": "11_15-weekday", "trades": kept}]
Maq, dwin_aq = wc.day_matrix(aq_cells)
spa_aq = wc.spa_white(Maq, [0])
dsr_aq = wc.deflated_sharpe(aq_cells, ["TRACKAQ-001"], min_n_universe=50)
gate_aq = (dsr_aq["median_deflated_edge"] > 0) and (spa_aq["spa_consistent_p"] < 0.05)
out["AQ"] = {"N_cells": 1, "n_survivors": 1, "day_window": dwin_aq,
             "PBO": "NOT-COMPUTABLE (N=1 cell; CSCV requires multi-config universe - disclosed, R125 honesty)",
             "deflated_sharpe": dsr_aq, "SPA": spa_aq,
             "wc6_gate": "PASS (SPA+DSR legs; PBO leg n/a disclosed)" if gate_aq else "FAIL",
             "disposition": "single-survivor exploratory-grade carried (R113); BIND AQ owner-authorized BEFORE re-run (XA1 22:15:06Z); forward accrual is the verdict authority"}
print("AQ: SPA c=%.4f DSR_med=%.4f -> wc6 %s" % (spa_aq["spa_consistent_p"], dsr_aq["median_deflated_edge"], out["AQ"]["wc6_gate"]))

out["honesty"] = {"no_new_hypotheses": True, "re_run_of_defense_only": True,
                  "prereg_commits": {"AO": "7313d2c", "AQ": "8ecb870"},
                  "no_counters": True, "staging": "unchanged (AO/AQ already BOUND by owner word XA0/XA1)"}
OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT)
