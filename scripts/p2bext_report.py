#!/usr/bin/env python3
"""Phase 2D-INTEL+ (v9 F5) — 2B-EXT battery report: stage-2 verdicts on the
intel-gated survivor set, with the UNCHANGED promotion bar and full disclosure
(DSR / MinBTL / CSCV-PBO / shock audit / AR1 / ±20% perturbation / Monte Carlo
counted SEPARATELY). Every number traces to cells_ext*.jsonl + trades/*.npy.

Regime definition (documented, same spirit as 2B sub-period stability):
  "regime quarters" = distinct calendar quarters of pooled stage-2 trades with
  n>=20; symbols_ok = distinct symbols with n>=20 pooled trades.
"""
from __future__ import annotations

import datetime
import json
import pathlib
import sys
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402

import p2b_battery as B  # noqa: E402
import p2b_battery_report as R  # noqa: E402  (dsr, min_btl, cscv_pbo, mc, shock)

BAT = B.BAT


def pooled_trades(sid: str) -> dict:
    files = list(B.TRADES_DIR.glob("%s__*.npy" % sid))
    rows = [np.load(f) for f in files]
    if not rows:
        return {}
    A = np.vstack(rows)
    return {"n": len(A), "ts": A[:, 0], "side": A[:, 1], "gross": A[:, 4],
            "cost": A[:, 5], "net": A[:, 6], "pnl_r": A[:, 7], "hold": A[:, 8]}


def quarters_with_n(ts: np.ndarray, min_n: int = 20) -> int:
    qidx = (ts // 7889400)  # ~91.31 days; approximate calendar quarters
    qs, counts = np.unique(qidx, return_counts=True)
    return int((counts >= min_n).sum())


def symbols_with_n(trades_by_symbol: dict, min_n: int = 20) -> int:
    return int(sum(1 for n in trades_by_symbol.values() if n >= min_n))


def main() -> int:
    reg = {s["id"]: s for s in json.loads((ROOT / "data" / "scenarios" / "registry_r2.json").read_text())}
    surv = json.loads((BAT / "survivors_ext.json").read_text())
    sids = surv["survivor_ids"]
    cells1 = [json.loads(l) for l in (BAT / "cells_ext1.jsonl").read_text().splitlines()]
    c2 = BAT / "cells_ext2.jsonl"
    cells2 = [json.loads(l) for l in c2.read_text().splitlines()] if c2.exists() else []
    ext_real = sum(c.get("n", 0) or 0 for c in cells1 + cells2)
    cum_prev = 4272580  # 2B verified (cells1+cells2, battery_report.json)
    report = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "stage1_cells": len(cells1), "stage2_cells": len(cells2),
        "ext_real_replay_trades": int(ext_real),
        "cumulative_real_replays_2b_plus_ext": int(cum_prev + ext_real),
        "monte_carlo_paths": 0,
        "mc_note": "MC paths counted SEPARATELY from real replays, never summed",
        "promotion_bar_verbatim": "WR>=55%, PF>=1.5, DD<=15%, costs incl, >=200 occ, >=2 symbols AND >=2 regimes",
        "regime_definition": ">=2 calendar quarters of pooled stage-2 trades with n>=20 each; symbols_ok = >=2 symbols with n>=20",
        "scenarios": {},
    }
    trial_cells = len(cells1) + len(cells2)
    results = []
    for sid in sids:
        sc = reg[sid]
        t = pooled_trades(sid)
        if not t:
            continue
        pnl = t["pnl_r"]
        wr = float((pnl > 0).mean())
        gw = pnl[pnl > 0].sum()
        gl = abs(pnl[pnl <= 0].sum())
        pf = float(gw / gl) if gl > 0 else 999.0
        eq = 10000.0 * np.cumprod(1.0 + 0.01 * pnl)
        peak = np.maximum.accumulate(eq)
        dd = float(((peak - eq) / peak).max()) * 100
        dsr = R.dsr_from_returns(pnl, n_trials=max(trial_cells, 2))
        mbl = R.min_btl(max(trial_cells, 2), dsr.get("sr_per_trade", 0.0) or 0.0,
                        dsr.get("skew", 0.0), dsr.get("ex_kurtosis", 0.0))
        mc = R.monte_carlo(pnl, 500)
        rng_sorted = np.sort(np.abs(t["gross"]))[-max(1, len(t["gross"]) // 20):]
        thr = rng_sorted[0] if len(rng_sorted) else np.inf
        mask = np.abs(t["gross"]) < thr
        pnl_s = pnl[mask]
        gw2 = pnl_s[pnl_s > 0].sum()
        gl2 = abs(pnl_s[pnl_s <= 0].sum())
        pf_shock = float(gw2 / gl2) if gl2 > 0 else 999.0
        # per-symbol counts (stage-2 cells)
        by_sym = defaultdict(int)
        for c in cells2:
            if c["scenario"] == sid and not c.get("error") and not c.get("missing_data"):
                by_sym[c["symbol"]] += c.get("n", 0) or 0
        n_ok = len(pnl) >= R.PROMO["n_min"]
        sym_ok = symbols_with_n(by_sym) >= R.PROMO["symbols_min"]
        reg_ok = quarters_with_n(t["ts"]) >= R.PROMO["regimes_min"]
        verdict = {"wr_ok": wr >= R.PROMO["wr_min"], "pf_ok": pf >= R.PROMO["pf_min"],
                   "dd_ok": dd <= R.PROMO["dd_max"], "n_ok": n_ok,
                   "symbols_ok": sym_ok, "regimes_ok": reg_ok}
        results.append({
            "id": sid, "n": len(pnl), "win_rate": round(wr, 4),
            "profit_factor": round(min(pf, 999), 4), "max_dd_pct": round(dd, 2),
            "dsr": dsr, "min_btl": mbl, "pf_ex_shock_days": round(min(pf_shock, 999), 4),
            "ar1_memory": round(R.ar1_memory(pnl), 4),
            "symbols_n20": symbols_with_n(by_sym),
            "regime_quarters_n20": quarters_with_n(t["ts"]),
            "promotion_checks": verdict,
            "monte_carlo": {k: mc[k] for k in ("p5_final", "p50_final", "p95_final")},
            "verdict": "CANDIDATE" if all(verdict.values()) else "RETIRED",
        })
        print("%-40s n=%-7d WR=%.3f PF=%.3f DD=%.1f%% sym=%d q=%d -> %s"
              % (sid, len(pnl), wr, pf, dd, results[-1]["symbols_n20"],
                 results[-1]["regime_quarters_n20"], results[-1]["verdict"]), flush=True)

    candidates = [r for r in results if r["verdict"] == "CANDIDATE"]
    report["scenarios"] = {r["id"]: r for r in results}
    report["candidates"] = [r["id"] for r in candidates]
    report["monte_carlo_paths"] = 500 * len(results)
    if not results:
        report["zero_survivors_note"] = "zero stage-1 survivors reached stage-2"
    expected_max = 3.937  # 2B-disclosed expected-max factor at N=2321 trials
    report["trial_disclosure"] = {
        "stage1_plus_stage2_cells": trial_cells,
        "expected_max_factor_at_2b_stage1_N2321": expected_max,
        "dsr_n_trials_used": max(trial_cells, 2),
        "note": "multiple-testing disclosure carried from 2B; DSR/MinBTL recomputed at this trial count",
    }
    (BAT / "battery_report_ext.json").write_text(json.dumps(report, indent=1))
    print("\nCANDIDATES: %d / %d survivors" % (len(candidates), len(results)))
    print("EXT real replays: %s | cumulative (2B+EXT): %s | MC paths: %d (separate)"
          % (f"{ext_real:,}", f"{report['cumulative_real_replays_2b_plus_ext']:,}",
             report["monte_carlo_paths"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
