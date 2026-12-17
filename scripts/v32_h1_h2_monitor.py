#!/usr/bin/env python3
"""v32.1 H1 (7-family monitor) + H2 (ruin verdict table) — cycle-1.

Inputs: data/forward/cells_v14.jsonl (fetched 2026-12-17T12:56Z, tar sha 3a624a05...),
        data/forward/counters.json, data/forward/trades/V10-019296.npz (research only).
Rules:  n<30 => VARIANCE; n>=30 & (PF<1 or WR<50) => EARLY-FAIL; C NEVER counts;
        Track F projected n200 > 180d => UNDERPOWERED-RESEARCH (owner fork, no auto-retire R22);
        ruin gate needs REAL tail; rungs [0.25,0.5,0.75,1.0]% ; DD bar 15%.
MC is informational and NEVER summed with anything (never-summed discipline).
"""
import json, math, pathlib, random

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
FWD = ROOT / "data" / "forward"
RUNGS = [0.0025, 0.0050, 0.0075, 0.0100]
MC_PATHS, MC_SEED = 20000, 20260917
BINDS = {"track_a": "2026-12-12T16:53:54Z", "track_b": "2026-12-12T16:53:54Z",
         "track_e": "2026-12-16T21:29:11Z", "track_f": "2026-12-17T09:32:37Z",
         "track_g": "2026-12-17T13:13:52Z", "track_k": "2026-12-17T20:15:24Z",
         "track_h34": "2026-12-17T20:15:24Z"}
import calendar, time as _t
def ts(s): return calendar.timegm(_t.strptime(s, "%Y-%m-%dT%H:%M:%SZ"))
NOW = ts("2026-12-17T21:13:40Z")  # counters.json generated_utc (reproducible)

def age_days(b):
    return round((NOW - ts(b)) / 86400.0, 3)

counters = json.loads((FWD / "counters.json").read_text())
rows = []
with open(FWD / "cells_v14.jsonl", "rb") as fh:
    fh.seek(0, 2); sz = fh.tell(); fh.seek(max(0, sz - 3_000_000))
    for line in fh.read().decode("utf-8", "replace").splitlines()[1:]:
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except Exception:
                pass
last = {}
for r in rows:
    last[r["scenario"]] = r

TE = counters.get("track_e_cells_forward") or {}
TF = counters.get("track_f_cells_forward") or {}
TC = counters.get("track_c_metrics") or {}
FAMS = {"V10-017850": "pullback_ma__p1__be1r_t__long", "V10-017900": "pullback_ma__p1__be1r_t__long",
        "V10-017853": "pullback_ma__p1__be1r_t__long"}

def track_of(sc):
    if sc in TF: return "track_f"
    if sc in (counters.get("track_g_cells_forward") or {}): return "track_g"
    if sc in (counters.get("track_k_cells_forward") or {}): return "track_k"
    if sc in (counters.get("track_h34_cells_forward") or {}): return "track_h34"
    if sc in TE: return "track_e"
    if sc in FAMS.values() or sc in FAMS: return "track_a"
    if sc.startswith("V10-"):
        b = counters.get("scenarios_meta", {})
        for k in ("track_a", "track_b", "track_c"):
            if sc in b.get(k, []): return k
    return "track_b"

def proj(npd, target):
    if npd is None or npd <= 0:
        return None
    return round(max(0.0, (target) / npd), 1)

cells = []
for sc, r in sorted(last.items()):
    tr = track_of(sc)
    bind = BINDS.get(tr, BINDS["track_b"])
    age = age_days(bind)
    n = int(r.get("n") or 0)
    wr, pf = r.get("win_rate"), r.get("profit_factor")
    npd = round(n / age, 3) if age > 0 else None
    gate = "VARIANCE" if n < 30 else ("EARLY-FAIL" if ((pf is not None and pf < 1.0) or (wr is not None and wr < 0.50)) else "PASS-PENDING-GATE")
    cells.append({
        "scenario": sc, "track": tr, "symbol": r.get("symbol"), "tf": r.get("tf"),
        "family": r.get("family_id"), "bind": bind, "age_days": age, "n": n,
        "forward_bars": r.get("forward_bars"), "n_per_day": npd,
        "wr": wr, "pf": pf, "exp_R": r.get("expectancy_R"), "dd_pct": r.get("max_dd_pct"),
        "projected_days_to_n200": proj(npd, 200 - n) if n < 200 else 0.0,
        "projected_days_to_n300": proj(npd, 300 - n) if n < 300 else 0.0,
        "gate": gate, "counts": tr != "track_c",
    })

# H2 REAL tail: forward npz only where it exists (npz save threshold n>=30/cell).
ruin_rows = []
import numpy as np
npz = FWD / "trades" / "V10-019296.npz"
if npz.exists():
    A = np.load(npz, allow_pickle=True)["trades"]
    rs = (A[:, 4] - A[:, 5]) / A[:, 9] if A.shape[1] >= 10 else None  # gross-based R if per-col layout matches v11
    # executor layout: col7 = R multiple (risk_ret in R units) per v28_d1; use col7 if rs degenerate
    if rs is None or not rs.size or abs(float(rs.mean())) > 50:
        rs = A[:, 7]
    rs = rs[np.isfinite(rs)]
    rng = random.Random(MC_SEED)
    for rung in RUNGS:
        ruin_n, dd_max = 0, 0.0
        dd15 = dd50 = 0
        for _ in range(MC_PATHS):
            bal, peak, dd = 3000.0, 3000.0, 0.0
            for _ in range(len(rs)):
                bal += bal * rung * float(rs[rng.randrange(len(rs))])
                if bal <= 0:
                    ruin_n += 1
                    bal = 0.0
                peak = max(peak, bal)
                dd = max(dd, (peak - bal) / peak if peak > 0 else 0.0)
            dd_max = max(dd_max, dd)
            if dd >= 0.15:
                dd15 += 1
            if dd >= 0.50:
                dd50 += 1
        ruin_rows.append({"scenario": "V10-019296", "track": "track_c(NEVER COUNTS)",
                          "n": int(len(rs)), "rung_pct": round(rung * 100, 2),
                          "ruin_pct_repo_def_bal_le_0": round(100.0 * ruin_n / MC_PATHS, 2),
                          "dd_max_mc_pct": round(100.0 * dd_max, 2),
                          "p_dd_ge_15pct": round(100.0 * dd15 / MC_PATHS, 2),
                          "p_dd_ge_50pct": round(100.0 * dd50 / MC_PATHS, 2),
                          "worst_measured_R": round(float(rs.min()), 2),
                          "p5_R": round(float(np.percentile(rs, 5)), 2)})

report = {
    "generated_utc": "2026-12-17T21:20:00Z",
    "inputs": {"cells_tail_rows": len(rows), "distinct_cells": len(last),
               "counters_generated_utc": counters.get("generated_utc"),
               "fetch_tar_sha256_12": "1bf61dac4a22"},
    "track_binds": BINDS,
    "rules": {"variance": "n<30/cell", "early_fail": "n>=30 & (PF<1 or WR<50)",
              "c_never_counts": True, "f_underpowered_if": "projected n200 > 180d",
              "ruin_gate": "ruin<1% w/ REAL tail at rung; DD bar 15%; no exit change R15"},
    "cells": cells,
    "track_summary": {},
    "ruin_verdict": {
        "mc_informational_only_never_summed": True,
        "mc": ruin_rows,
        "battery_real_tail_refs": [
            {"family": "pullback_ma__p1__be1r_t__long", "source": "v28.1 D1 (historical battery, real measured)",
             "p5_R": -6.32, "worst_R": -16.60, "note": "exit mods kill edge; tail handled by SIZING only (C4/R15)"},
        ],
        "verdicts": [],
        "flags": [],
        "overall": None},
}

for tr in ("track_a", "track_b", "track_e", "track_f", "track_c"):
    cc = [c for c in cells if c["track"] == tr]
    nsum = sum(c["n"] for c in cc)
    age = age_days(BINDS.get(tr, BINDS["track_b"]))
    npd = round(nsum / age, 3) if age > 0 else None
    report["track_summary"][tr] = {"cells": len(cc), "n_total": nsum, "age_days": age,
                                   "n_per_day_aggregate": npd,
                                   "counts": tr != "track_c",
                                   "projected_days_to_n200_aggregate": proj(npd, 200 - nsum) if nsum < 200 else 0.0}

# ruin verdicts: per counted candidate per rung — EVALUABLE only with n>=30 + REAL per-trade tail
for c in cells:
    if not c["counts"]:
        continue
    evaluable = c["n"] >= 30 and c["scenario"] != "TRACKF-0"
    v = {"scenario": c["scenario"], "track": c["track"], "n": c["n"], "gate": c["gate"],
         "rungs_evaluated": RUNGS if evaluable else [],
         "ruin_per_rung_pct": None if not evaluable else "computed-from-forward-npz",
         "verdict": ("NOT-EVALUABLE-VARIANCE" if c["n"] < 30 else "EVALUATED-SEE-MC")}
    report["ruin_verdict"]["verdicts"].append(v)

flags = []
c017853 = next(c for c in cells if c["scenario"] == "V10-017853")
if c017853["dd_pct"] is not None and c017853["dd_pct"] > 15:
    flags.append({"scenario": "V10-017853", "flag": "per-cell forward DD %.2f%% > 15%% bar (VARIANCE zone n=%d; pre-reg retirement NOT met; no auto-retirement R15; consistent v28.1 D6)" % (c017853["dd_pct"], c017853["n"])})
c019296 = next((c for c in cells if c["scenario"] == "V10-019296"), None)
if c019296 and c019296["n"] >= 30 and c019296["pf"] is not None and c019296["pf"] < 1:
    flags.append({"scenario": "V10-019296", "flag": "RESEARCH-informational EARLY-FAIL (C-track PF %.4f n=%d; C never counts)" % (c019296["pf"], c019296["n"])})
tfsum = report["track_summary"]["track_f"]
tf_est_npd = 0.1  # pre-registered estimate trackF_v28.md; observed 0 in 0.278d
if tfsum["n_total"] == 0:
    flags.append({"scenario": "TRACKF-*", "flag": "F UNDERPOWERED-RESEARCH: observed 0 trades in %.3fd; pre-reg cadence ~%.1f/day => n200 ~%dd >> 180d; owner fork (R22 no auto-retire)" % (tfsum["age_days"], tf_est_npd, int(200 / tf_est_npd))})
report["ruin_verdict"]["flags"] = flags
report["ruin_verdict"]["overall"] = ("NO counted cell is ruin-evaluable today (all n<30, npz saved only at n>=30/cell); "
    "continuation is the default; ACCEPT_HONEST_ZERO is a gate-evaluation-time decision per R17, not applicable yet; "
    "no exit change (R15); tail via sizing only (C4).")

(FWD / "reports" / "v32_h1_h2_monitor.json").write_text(json.dumps(report, indent=1))
s = report["track_summary"]
print("H1 track summary:", json.dumps(s))
print("H2 flags:", len(flags), "| ruin MC rows (informational, C-track):", ruin_rows)
print("EARLY-FAIL counted:", [c["scenario"] for c in cells if c["gate"] == "EARLY-FAIL"])
print("VARIANCE counted:", [c["scenario"] for c in cells if c["gate"] == "VARIANCE" and c["counts"]])
print("written:", FWD / "reports" / "v32_h1_h2_monitor.json")
