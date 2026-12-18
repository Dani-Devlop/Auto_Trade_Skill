#!/usr/bin/env python3
"""v38 AD5/AD8 — N>=30 AUTO-FIRE readiness checker + computable gate bundle.

Device-runnable (/usr/bin/python3 3.8.15 + numpy 1.19.5). READ-ONLY over
/root/forward_state except ONE output artifact (R2/R8). No orders (R1: pass-set=0).
NO promotion (R25: dossier + owner words only).

Fire rule (pre-declared here): ANY counted cell (A/E/F/G/K/H34/L2/M/N — B retired
frozen 34, C never counts) reaching n>=30 triggers the COMPUTABLE bundle:
  1. P1 SPRT legs  (prereg docs/preregistration/p1_sequential_v32.md verbatim):
     P0 .50 P1 .55 | alpha .025 beta .20 -> LN_A +3.4657 / LN_B -1.5844 |
     Delta_R .10 | sigma 3.0 default | min-n 30 | DD-breach (>15% at n>=30) = REJECT
  2. DD gate       : forward max_dd_pct <= 15 at rung
  3. PF gate       : realized forward PF > 1.2 (v37 AC4 stress-gate convention)
  4. ruin proxy    : circular block bootstrap (block 20, 10k paths, seed 20261218)
     on the cell R-series (trades/<sid>.npz col 7) at RISK 1% equity basis:
     PASS iff median DD < 15% AND P(DD >= 15%) < 1%
  5. stress legs   : slippage/partial-fill/disconnect injections = PENDING at n=30
     (listed, not blocking the flag; full harness at dossier stage)
CONFIRM-CANDIDATE iff 1-4 ALL pass. Final confirm still requires: forward accrual to
the cell's pre-registered bar (FULL B6 / R14 riders), dossier, owner words.

Output: <root>/v38_autofire_latest.json (+ stdout summary). Exit codes: 0 ok,
3 data missing, 4 fire condition met (still read-only).
"""
from __future__ import annotations
import collections
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv \
    else pathlib.Path("/root/forward_state")
FWD = ROOT / "data" / "forward"
SEED = 20261218
N_BOOT = 10000
BLOCK = 20
MIN_N = 30
P0, P1 = 0.50, 0.55
ALPHA, BETA = 0.025, 0.20
DELTA = 0.10
SIGMA_DEFAULT = 3.0
LN_A = math.log((1 - BETA) / ALPHA)
LN_B = math.log(BETA / (1 - ALPHA))
DD_BAR = 15.0
PF_BAR = 1.2
RISK = 0.01
RETIRED = {"track_b"}


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def llr_wr(n, w):
    if n == 0 or w is None:
        return 0.0
    return w * math.log(P1 / P0) + (n - w) * math.log((1 - P1) / (1 - P0))


def llr_r(n, mean_r, sigma):
    if n == 0 or mean_r is None or sigma <= 0:
        return 0.0
    return (DELTA / (sigma ** 2)) * (n * mean_r) - n * (DELTA ** 2) / (2 * sigma ** 2)


def latest_cells():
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
    return last


def r_series(scen):
    p = FWD / "trades" / ("%s.npz" % scen)
    if not p.exists():
        return None
    try:
        z = np.load(p, allow_pickle=True)
        t = z["trades"]
        return np.asarray(t)[:, 7].astype(float)
    except Exception:
        return None


def dd_at_risk(pnl, risk=RISK):
    eq = 1.0
    peak = 1.0
    mdd = 0.0
    for x in pnl:
        eq *= (1.0 + risk * float(x))
        peak = max(peak, eq)
        mdd = max(mdd, (peak - eq) / peak)
    return mdd


def ruin_proxy(pnl):
    pnl = np.asarray(pnl, dtype=float)
    n = len(pnl)
    if n < 10:
        return {"disclosure": "n<10"}
    rng = np.random.default_rng(SEED)
    nb = max(1, n // BLOCK)
    dds = np.empty(N_BOOT)
    for i in range(N_BOOT):
        starts = rng.integers(0, n, nb)
        x = np.concatenate([pnl[(s + np.arange(BLOCK)) % n] for s in starts])
        dds[i] = dd_at_risk(x)
    return {"median_dd_pct": round(float(np.median(dds)) * 100, 3),
            "p_dd_ge_15_pct": round(float((dds >= 0.15).mean()) * 100, 4),
            "worst_dd_pct": round(float(dds.max()) * 100, 3)}


def main():
    counters = json.loads((FWD / "counters.json").read_text())
    meta = counters.get("scenarios_meta") or {}
    last = latest_cells()
    binds = {"track_a": counters.get("forward_start_utc")}
    for tr in ("e", "f", "g", "k", "h34", "l2", "m", "n", "p", "r", "t"):  # v41.1 CA9: p/r/t added (tracks enqueued since v39/v41)
        binds["track_%s" % tr] = counters.get("track_%s_bound_utc" % tr)
    g_research = counters.get("track_g_status") == "RESEARCH"  # v41.1 CA7/R47: owner word RECLASSIFY G RESEARCH
    now = time.time()
    cells = []
    fires = []
    for track, sids in sorted(meta.items()):
        if track in RETIRED or track == "track_c":
            continue
        for sid in sids:
            r = last.get(sid) or {}
            n = int(r.get("n") or 0)
            b = binds.get(track)
            # v41.1 CA9 (R47): G cells are RESEARCH — listed for transparency, NEVER fired.
            if track == "track_g" and g_research:
                cells.append({"scenario": sid, "track": track, "n": n,
                              "wr": r.get("win_rate"), "pf": r.get("profit_factor"),
                              "exp_R": r.get("expectancy_R"), "dd_pct": r.get("max_dd_pct"),
                              "bind_utc": b, "status": "RESEARCH (owner word v41.1 RECLASSIFY G RESEARCH; R47) — excluded from auto-fire",
                              "trades_per_day": None, "eta_days_to_30": None})
                continue
            eta = None
            rate = None
            if b:
                try:
                    bt = time.mktime(time.strptime(b, "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
                    days = max(1e-9, (now - bt) / 86400.0)
                    rate = n / days
                    eta = round(max(0.0, (MIN_N - n) / rate), 1) if n < MIN_N else 0.0
                except Exception:
                    pass
            cell = {"scenario": sid, "track": track, "n": n,
                    "wr": r.get("win_rate"), "pf": r.get("profit_factor"),
                    "exp_R": r.get("expectancy_R"), "dd_pct": r.get("max_dd_pct"),
                    "bind_utc": b, "trades_per_day": round(rate, 4) if rate else None,
                    "eta_days_to_30": eta}
            if n >= MIN_N:
                rs = r_series(sid)
                sigma = SIGMA_DEFAULT
                lw = llr_wr(n, int(round(n * (r.get("win_rate") or 0.0))))
                lr = llr_r(n, r.get("expectancy_R"), sigma)
                dd = r.get("max_dd_pct")
                legs = {
                    "sprt_wr": {"llr": round(lw, 3), "state": "CONFIRM" if lw >= LN_A else ("REJECT" if lw <= LN_B else "HOLD")},
                    "sprt_expR": {"llr": round(lr, 3), "state": "CONFIRM" if lr >= LN_A else ("REJECT" if lr <= LN_B else "HOLD")},
                    "dd_gate_pct": {"value": dd, "pass": bool(dd is not None and dd <= DD_BAR)},
                    "pf_gate": {"value": r.get("profit_factor"), "pass": bool((r.get("profit_factor") or 0) > PF_BAR)},
                    "ruin_proxy_1pct": ruin_proxy(rs) if rs is not None else {"disclosure": "no trades npz"},
                    "stress_injections": "PENDING (full harness at dossier stage)",
                }
                rp = legs["ruin_proxy_1pct"]
                ruin_ok = bool(rp.get("p_dd_ge_15_pct") is not None and rp["p_dd_ge_15_pct"] < 1.0
                               and rp.get("median_dd_pct") is not None and rp["median_dd_pct"] < DD_BAR)
                breach = bool(dd is not None and dd > DD_BAR)
                flag = (not breach) and legs["sprt_wr"]["state"] != "REJECT" \
                    and legs["sprt_expR"]["state"] != "REJECT" \
                    and legs["dd_gate_pct"]["pass"] and legs["pf_gate"]["pass"] and ruin_ok
                cell["fire_bundle"] = legs
                cell["confirm_candidate_flag"] = bool(flag)
                fires.append(cell)
            cells.append(cell)
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "root": str(ROOT), "min_n": MIN_N,
           "sprt": {"P0": P0, "P1": P1, "alpha": ALPHA, "beta": BETA, "delta_R": DELTA,
                    "sigma_default": SIGMA_DEFAULT, "LN_A": round(LN_A, 4), "LN_B": round(LN_B, 4),
                    "dd_bar_pct": DD_BAR, "prereg": "docs/preregistration/p1_sequential_v32.md"},
           "excluded": {"track_b": "RETIRED frozen n=35 (v38 AD1 owner word; count corrected v38 AD6)",
                        "track_c": "never counts",
                        "track_g": "RESEARCH (owner word v41.1 RECLASSIFY G RESEARCH, R47) — listed, never fired"},
           "cells": cells, "fires": fires,
           "n_cells_counted": len(cells),
           "n_at_or_above_30": len(fires),
           "confirm_candidates": [c["scenario"] for c in fires if c.get("confirm_candidate_flag")],
           "note": "READ-ONLY check; CONFIRM-CANDIDATE flag = computable legs only; "
                   "full bar + dossier + owner words still required (R25)"}
    (ROOT / "v38_autofire_latest.json").write_text(json.dumps(out, indent=1) + "\n")
    # v41.1 CA9: AUTO-DOSSIER on CONFIRM (never promote — R25). One dossier file per
    # confirm-candidate, generated mechanically from the fire bundle; the TG/PROPOSE
    # step is performed by the pipeline tg layer reading this artifact.
    if out["confirm_candidates"]:
        ddir = ROOT / "dossiers_autofire"
        ddir.mkdir(parents=True, exist_ok=True)
        for c in fires:
            if not c.get("confirm_candidate_flag"):
                continue
            p = ddir / ("confirm_dossier_%s_%s.md" % (c["scenario"], out["generated_utc"].replace(":", "")))
            p.write_text(json.dumps(c, indent=1) + "\n")
            log("AUTO-DOSSIER written (PROPOSE, not promote): %s" % p)
    log("counted cells: %d | at/above n=%d: %d | confirm-candidates: %s"
        % (len(cells), MIN_N, len(fires), out["confirm_candidates"] or "none"))
    for c in sorted(cells, key=lambda x: -(x["n"] or 0))[:12]:
        log("  %-26s %-9s n=%-3s pf=%-8s dd=%-7s eta_days=%s"
            % (c["scenario"], c["track"], c["n"], c["pf"], c["dd_pct"], c["eta_days_to_30"]))
    sys.exit(4 if fires else 0)


if __name__ == "__main__":
    main()
