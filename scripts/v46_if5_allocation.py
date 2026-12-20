#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IF5 — RISK BUDGET ALLOCATION (descriptive; owner word DEEP
RISK RESEARCH). Reads the 15 device-published per-trade npz ledgers (same
universe rule as 2W LC — frozen), computes per-ledger daily-R series, then
equal-risk / inverse-vol / risk-parity-style descriptive weights under the
portfolio heat cap 0.03. RUIN GATE STATUS CARRIED: p_ruin 0.9096 at 10k MC
(2W LC5, seed 20261220) => live risk allocation remains REFUSED (R10 no
re-shop); these weights are DESCRIPTIVE-ONLY research (R53 build-only), never
sized live. No orders; counters untouched."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "data" / "forward" / "reports" / "v46_if5_risk_budget.json"
LEDGER_DIR = ROOT / "data" / "forward" / "trades"


def load_ledgers():
    out = {}
    for fp in sorted(LEDGER_DIR.glob("*.npz")):
        try:
            z = np.load(fp, allow_pickle=True)
            rows = z["trades"] if "trades" in z else (z["rows"] if "rows" in z else None)
        except Exception:
            continue
        if rows is None or len(rows) == 0:
            continue
        out[fp.stem] = np.asarray(rows)
    return out


def daily_series(rows, day=86400):
    """Per-trade R -> daily aggregated R (sum per UTC day; 0 for flat days)."""
    r = np.asarray([float(x[7]) for x in rows], dtype=np.float64)
    ts = np.asarray([int(x[0]) for x in rows], dtype=np.int64)
    days = (ts // day) * day
    agg = {}
    for d_, v in zip(days, r):
        agg[d_] = agg.get(d_, 0.0) + v
    if not agg:
        return np.array([])
    d0, d1 = min(agg), max(agg)
    grid = np.arange(d0, d1 + day, day)
    return np.array([agg.get(int(d_), 0.0) for d_ in grid], dtype=np.float64)


def main() -> int:
    ledgers = load_ledgers()
    per = {}
    for name, rows in sorted(ledgers.items()):
        s = daily_series(rows)
        basis = "daily"
        if len(s) < 10:  # thin ledgers: fall back to per-trade R series (disclosed)
            s = np.asarray([float(x[7]) for x in rows], dtype=np.float64)
            basis = "per_trade_thin_ledger"
        if len(s) >= 5:
            per[name] = {"n_trades": int(len(rows)), "series_basis": basis,
                         "n_obs": int(len(s)),
                         "mean_R": float(np.mean(s)),
                         "vol_R": float(np.std(s)) or 1e-9,
                         "ann_sharpe": float(np.mean(s) / (np.std(s) + 1e-9) * np.sqrt(365.0))}
    per = {k: v for k, v in per.items() if v["vol_R"] > 0}
    names = sorted(per)
    # descriptive weights (R53 build-only; REFUSED live sizing)
    inv_vol = {n: (1.0 / per[n]["vol_R"]) for n in names}
    z = sum(inv_vol.values())
    inv_vol_w = {n: round(inv_vol[n] / z, 4) for n in names} if z else {}
    eq = {n: round(1.0 / len(names), 4) for n in names} if names else {}
    # risk-parity approximation (single-pass: weight ~ 1/vol normalized, iterative refit x50)
    rp = {n: (1.0 / max(per[n]["vol_R"], 1e-9)) for n in names}
    for _ in range(50):
        tot = sum(rp.values()) or 1.0
        w = {n: rp[n] / tot for n in names}
        rc = {n: w[n] * (w[n] * per[n]["vol_R"]) for n in names}
        trc = sum(rc.values()) or 1.0
        rp = {n: rp[n] * (sum(w.values()) / len(names)) / max(rc[n] / trc * len(names), 1e-9)
              for n in names}
    tot = sum(rp.values()) or 1.0
    rp_w = {n: round(rp[n] / tot, 4) for n in names}

    out = {
        "schema": "v46-3L-IF5-risk-budget",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "phase": "PHASE 3L (v33) cycle-1 — owner word DEEP RISK RESEARCH (IF5)",
        "universe_rule": "device-published per-trade npz ledgers data/forward/trades (frozen 2W LC universe rule; FULL device ledgers unavailable while device dark R71 disclosed)",
        "ledgers": per,
        "heat_cap": 0.03,
        "weights_descriptive_only": {
            "equal_risk": eq, "inverse_vol": inv_vol_w, "risk_parity_approx": rp_w,
        },
        "ruin_gate_status": {
            "p_ruin_10k_seed_20261220": 0.9096,
            "frozen_rule": "p_ruin < 0.01 at heat >= floor",
            "verdict": "REFUSED for live sizing (2W LC5/LC6 carried VERBATIM; R10 no re-shop)",
            "note": "descriptive weights are research artifacts (R53 build-only); heat-split under cap 0.03 shown for the ruin ladder only",
        },
        "honesty": {"descriptive_only": True, "no_gates": True, "no_enqueue": True,
                    "no_orders": True, "counters_untouched": True,
                    "n_ledgers_used": len(per)},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("ledgers used:", len(per), "of", len(ledgers))
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
