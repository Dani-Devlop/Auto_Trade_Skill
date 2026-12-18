#!/usr/bin/env python3
"""v32.1 P1 — Sequential (always-valid) confirmation engine per docs/preregistration/p1_sequential_v32.md.

Wald SPRT two legs (WR Bernoulli p0=0.50->p1=0.55; expR Gaussian mu0=0->mu1=+0.10R),
alpha=0.025/leg, beta=0.20/leg, bounds ln(A)=3.4657 / ln(B)=-1.5847, min-n floor 30,
DD<=15% checked every evaluation (breach=REJECT). Forward trades only (own track binds).
Aggregates only: (n, wins, meanR) are exact inputs for both LLRs.
Outputs data/forward/reports/v32_p1_sequential_status.json.
NEVER relaxes WR>=55/PF>=1.5/DD<=15 (R24): stop-time only; promotion gate unchanged.
"""
import json, math, pathlib
import numpy as np

# v37 AC6 FIX: ROOT was hardcoded to a specific agent checkout path, which breaks
# any fresh clone / device refresh (device /root/ats hit exactly that). Resolve
# from the script location (repo checkout) with an optional --root override.
import sys as _sys  # noqa: E402
_args = _sys.argv[1:]
ROOT = pathlib.Path(_args[_args.index("--root") + 1]) if "--root" in _args \
    else pathlib.Path(__file__).resolve().parents[1]
FWD = ROOT / "data" / "forward"
P0, P1 = 0.50, 0.55
ALPHA, BETA = 0.025, 0.20
DELTA = 0.10
SIGMA_DEFAULT = 3.0
LN_A = math.log((1 - BETA) / ALPHA)
LN_B = math.log(BETA / (1 - ALPHA))
MIN_N = 30
DD_BAR = 15.0

SIGMA_BATTERY = {}
try:
    d = np.load(ROOT / "data/battery/tracke_b2_oos_pnl.npz", allow_pickle=True)
    for k in d.files:
        SIGMA_BATTERY[k] = round(float(np.std(d[k])), 4)
except Exception:
    pass

BINDS = {"track_a": "2026-12-12T16:53:54Z", "track_b": "2026-12-12T16:53:54Z",
         "track_e": "2026-12-16T21:29:11Z", "track_f": "2026-12-17T09:32:37Z"}
counters = json.loads((FWD / "counters.json").read_text())
TE = counters.get("track_e_cells_forward") or {}
TF = counters.get("track_f_cells_forward") or {}
TG = counters.get("track_g_cells_forward") or {}
FAMS = {"V10-017850", "V10-017900", "V10-017853"}
TC = set((counters.get("scenarios_meta") or {}).get("track_c") or [])
TL = set((counters.get("scenarios_meta") or {}).get("track_l2") or [])  # v36 AC1
TM = set((counters.get("scenarios_meta") or {}).get("track_m") or [])  # v36 AC2
TN = set((counters.get("scenarios_meta") or {}).get("track_n") or [])  # v36 AC2
TK = set((counters.get("scenarios_meta") or {}).get("track_k") or [])  # v38 AD7 FIX: K was falling into the track_b fallback (latent mislabel, report-only)
TH = set((counters.get("scenarios_meta") or {}).get("track_h34") or [])  # v38 AD7 FIX (same)
B_RETIRED = set(["V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
                 "V10-022226", "V10-022227", "V10-026129", "V10-026130", "V10-026133",
                 "V10-026134", "V10-026168", "V10-026169", "V10-026179"])  # v38 AD1 RETIRE B: frozen ledger, excluded from P1 monitoring


def track_of(sc):
    if sc in TK: return "track_k"  # v38 AD7 FIX (was falling through to the track_b fallback)
    if sc in TH: return "track_h34"  # v38 AD7 FIX (same)
    if sc in B_RETIRED: return "track_b_retired"  # v38 AD1 RETIRE B: frozen ledger, NOT monitored by P1 (no accrual possible)
    if sc in TL: return "track_l2"  # v36 AC1 (checked BEFORE the FAMS catch: TRACKL2 id is not in FAMS, but L2 bind differs from A)
    if sc in TM: return "track_m"  # v36 AC2
    if sc in TN: return "track_n"  # v36 AC2
    if sc in TF: return "track_f"
    if sc in TG: return "track_g"
    if sc in TE: return "track_e"
    if sc in FAMS: return "track_a"
    if sc in TC: return "track_c"  # research, NEVER counts — excluded from P1
    return "unmapped"  # v38: honest label instead of silent track_b fallback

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

def llr_wr(n, w):
    if n == 0 or w is None:
        return 0.0
    return w * math.log(P1 / P0) + (n - w) * math.log((1 - P1) / (1 - P0))

def llr_r(n, mean_r, sigma):
    if n == 0 or mean_r is None or sigma <= 0:
        return 0.0
    return (DELTA / (sigma ** 2)) * (n * mean_r) - n * (DELTA ** 2) / (2 * sigma ** 2)

status = {"generated_utc": "2026-12-17T21:25:00Z", "prereg": "docs/preregistration/p1_sequential_v32.md",
          "bounds": {"ln_A": round(LN_A, 4), "ln_B": round(LN_B, 4)},
          "params": {"P0": P0, "P1": P1, "alpha_leg": ALPHA, "beta_leg": BETA,
                     "Delta_R": DELTA, "sigma_default": SIGMA_DEFAULT, "min_n": MIN_N, "dd_bar_pct": DD_BAR,
           "track_g_sigma_note": "G cells use 3.0R default per p1_sequential_v32.md (per-family sigma pinned at first G gate rerun)"},
          "sigma_battery_oos": SIGMA_BATTERY, "cells": [], "track_status": {}}

for sc, r in sorted(last.items()):
    tr = track_of(sc)
    if tr in ("track_c", "track_b_retired"):
        continue  # P1 applies to COUNTED tracks only (C never counts; B retired+frozen v38 AD1)
    n = int(r.get("n") or 0)
    wr = r.get("win_rate")
    w = int(round(n * wr)) if (wr is not None and n) else None
    mean_r = r.get("expectancy_R")
    sigma = SIGMA_BATTERY.get(sc, SIGMA_DEFAULT)
    lw = llr_wr(n, w)
    lr = llr_r(n, mean_r, sigma)
    dd = r.get("max_dd_pct")
    action = "HOLD"
    if dd is not None and dd > DD_BAR and n >= MIN_N:
        action = "REJECT-DD-BREACH"
    elif n >= MIN_N:
        if lw >= LN_A and lr >= LN_A:
            action = "CONFIRM-BOTH-LEGS->FULL-GATE"
        elif lw <= LN_B or lr <= LN_B:
            action = "REJECT-LEG-CROSS"
    c = {"scenario": sc, "track": tr, "n": n, "wins_est": w, "wr": wr, "mean_R": mean_r,
         "sigma_used": sigma, "dd_pct": dd,
         "LLR_WR": round(lw, 3), "LLR_expR": round(lr, 3),
         "dist_to_confirm_WR": round(LN_A - lw, 3), "dist_to_reject_WR": round(lw - LN_B, 3),
         "dist_to_confirm_expR": round(LN_A - lr, 3), "dist_to_reject_expR": round(lr - LN_B, 3),
         "min_n_reached": n >= MIN_N, "action": action,
         "note": "no action below n=30; CONFIRM requires BOTH legs + DD bar; promotion gate (FULL B6 + C3 PBO) unchanged"}
    status["cells"].append(c)

for tr in ("track_a", "track_b", "track_e", "track_f", "track_g", "track_k", "track_h34", "track_l2", "track_m", "track_n"):  # v38 AD7: K/H34 added (were silently missing from the summary)
    cc = [c for c in status["cells"] if c["track"] == tr]
    status["track_status"][tr] = {
        "n_cells": len(cc),
        "any_action": [c["scenario"] for c in cc if c["action"] != "HOLD"],
        "closest_to_confirm_WR": sorted(cc, key=lambda c: c["dist_to_confirm_WR"])[:2],
        "closest_to_reject_WR": sorted(cc, key=lambda c: c["dist_to_reject_WR"])[:2],
        "min_n_floor_reached": any(c["min_n_reached"] for c in cc)}

(FWD / "reports" / "v32_p1_sequential_status.json").write_text(json.dumps(status, indent=1))
for tr, st in status["track_status"].items():
    print(tr, "cells=%d" % st["n_cells"], "actions=%s" % st["any_action"])
print("bounds ln_A=%.4f ln_B=%.4f; sigma battery: %s" % (LN_A, LN_B, SIGMA_BATTERY))
top = sorted(status["cells"], key=lambda c: c["dist_to_confirm_WR"])[:3]
print("closest to WR-confirm:", [(c["scenario"], c["n"], c["LLR_WR"], c["dist_to_confirm_WR"]) for c in top])
print("written", FWD / "reports" / "v32_p1_sequential_status.json")
