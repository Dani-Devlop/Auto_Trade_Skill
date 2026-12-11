#!/usr/bin/env python3
"""Phase 2D-INTEL+ (v9 F3) — cost_model_measured.json builder.

MEASURED (real, sourced): Binance USD-M funding-rate history per symbol (8h
interval, since start-800d) -> mean/median/p90, annualized %, sample provenance.
ASSUMED (unchanged, disclosed): FX/metal session spread+commission+slippage+
rollover table from scripts/p2b_battery.py — histdata M1 is BID-ONLY so spread
is NOT measurable from it; MT5 broker calibration happens at 2C-C4 (owner VPS).

Never fabricates: any symbol without funding history is reported status=wait.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

import sentiment as se_f

ROOT = pathlib.Path(__file__).resolve().parents[1]

CRYPTO_MEASURE = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT"]

ASSUMED_TABLE = {
    "fx_major":  {"spread": 0.00010, "comm": 0.00006, "slip": 0.00003,
                  "asia_extra": 0.00006, "rollover_extra": 0.00030, "swap_per_bar": 0.0000015},
    "fx_cross":  {"spread": 0.00015, "comm": 0.00006, "slip": 0.00003,
                  "asia_extra": 0.00008, "rollover_extra": 0.00030, "swap_per_bar": 0.0000020},
    "metal":     {"spread": 0.00035, "comm": 0.00006, "slip": 0.00005,
                  "asia_extra": 0.00010, "rollover_extra": 0.00030, "swap_per_bar": 0.0000030},
    "crypto_t1": {"spread": 0.00040, "comm": 0.00100, "slip": 0.00015,
                  "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},
    "crypto_t2": {"spread": 0.00055, "comm": 0.00100, "slip": 0.00020,
                  "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},
    "crypto_t3": {"spread": 0.00120, "comm": 0.00100, "slip": 0.00040,
                  "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},
}


def pct(x, q):
    vals = sorted(v for v in x if v is not None)
    if not vals:
        return None
    i = max(0, min(len(vals) - 1, int(round(q * (len(vals) - 1)))))
    return vals[i]


def main() -> int:
    out = {
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "contract": "crypto funding = MEASURED (Binance fapi fundingRate history); "
                    "FX/metal/CFD spread-comm-slip-swap = ASSUMED (p2b_battery table) "
                    "because histdata ASCII M1 is bid-only (spread not measurable) and "
                    "MT5 calibration is blocked pending owner Windows VPS at 2C-C4; "
                    "broker symbol_info specs = UNTESTED-MT5-ONLY.",
        "assumed_tables_verbatim_from_p2b_battery": ASSUMED_TABLE,
        "measured_crypto_funding": {},
        "mt5_calibration_status": {
            "wine_in_sandbox": "NOT INSTALLED (which wine/wine64 -> none; dpkg -> none)",
            "sudo": "passwordless sudo unavailable -> cannot install wine",
            "python_MetaTrader5_pkg": "not installable headless here (Windows-only)",
            "verdict": "MT5 terminal bring-up BLOCKED-PENDING-OWNER-WINDOWS-VPS (v9 C1/F7); "
                       "no fake connections; investor creds also re-request needed (recycle #5 "
                       "lost them; only MT5_LOGIN placeholder on file)",
        },
        "histdata_bid_only_note": "data/universe/histdata/* = bid-only M1 bars; "
                                  "used for price replay + TF aggregation only.",
    }
    for sym in CRYPTO_MEASURE:
        try:
            fh = se_f.funding_history(sym)
        except Exception as e:
            out["measured_crypto_funding"][sym] = {"status": "wait", "detail": str(e)[:150]}
            continue
        if not fh.get("rate"):
            out["measured_crypto_funding"][sym] = {"status": fh["status"],
                                                   "dead_note": fh.get("dead_note")}
            continue
        rates = fh["rate"]
        mean = sum(rates) / len(rates)
        annual_pct = mean * 3 * 365 * 100.0  # 8h intervals
        out["measured_crypto_funding"][sym] = {
            "status": "measured", "n": len(rates),
            "first": datetime.datetime.fromtimestamp(fh["first"] / 1000,
                                                     datetime.timezone.utc).isoformat(),
            "last": datetime.datetime.fromtimestamp(fh["last"] / 1000,
                                                    datetime.timezone.utc).isoformat(),
            "mean_rate_8h": round(mean, 8),
            "median_rate_8h": round(pct(rates, 0.5), 8),
            "p90_abs_rate_8h": round(pct([abs(r) for r in rates], 0.9), 8),
            "annualized_pct": round(annual_pct, 3),
            "source": "https://fapi.binance.com/fapi/v1/fundingRate (MEASURED)",
        }
        print(sym, "n=%d mean8h=%.6f ann=%.2f%%" % (len(rates), mean, annual_pct))

    dst = ROOT / "data" / "universe" / "cost_model_measured.json"
    dst.write_text(json.dumps(out, indent=1))
    sha = hashlib.sha256(dst.read_bytes()).hexdigest()[:12]
    print("->", dst, "sha256_12", sha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
