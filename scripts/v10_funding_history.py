#!/usr/bin/env python3
"""v10 — re-acquire MEASURED Binance funding-rate history (8h) for the 10 T1
symbols (cursor pagination, ~800 days), for:
  - measured funding cost application in the v10 battery (G1)
  - FGATE intel gate (funding p90-contra at entry) (G2/G3)
Output: data/universe/funding_history_v10.json (gitignored body not needed —
committed compact per-symbol stats + full series for gate alignment).
"""
from __future__ import annotations

import datetime
import json
import pathlib
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "universe" / "funding_history_v10.json"
SYMS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT",
        "ADAUSDT", "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"]
URL = "https://fapi.binance.com/fapi/v1/fundingRate?"


def fetch_sym(sym: str, start_ms: int) -> list:
    rows, cursor = [], start_ms
    while True:
        q = urllib.parse.urlencode({"symbol": sym, "startTime": cursor,
                                    "limit": 1000})
        req = urllib.request.Request(URL + q, headers={"User-Agent": "ATS-v10/1.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.loads(r.read().decode())
        if not batch:
            break
        rows.extend(batch)
        if len(batch) < 1000:
            break
        cursor = batch[-1]["fundingTime"] + 1
        time.sleep(0.25)
    return rows


def main() -> int:
    start_ms = int((datetime.datetime.now(datetime.timezone.utc)
                    - datetime.timedelta(days=800)).timestamp() * 1000)
    out = {"fetched_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "source": "https://fapi.binance.com/fapi/v1/fundingRate",
           "symbols": {}}
    for sym in SYMS:
        rows = fetch_sym(sym, start_ms)
        recs = [{"t": int(r["fundingTime"]), "r": float(r["fundingRate"])} for r in rows]
        rates = [x["r"] for x in recs]
        n = len(rates)
        if n:
            srt = sorted(abs(x) for x in rates)
            mean8 = sum(rates) / n
            ann = mean8 * 3 * 365 * 100
            p90 = srt[int(0.9 * (n - 1))]
            out["symbols"][sym] = {
                "n": n,
                "first": datetime.datetime.fromtimestamp(recs[0]["t"] / 1000,
                                                         datetime.timezone.utc).isoformat(),
                "last": datetime.datetime.fromtimestamp(recs[-1]["t"] / 1000,
                                                        datetime.timezone.utc).isoformat(),
                "mean_rate_8h": mean8, "annualized_pct": round(ann, 3),
                "p90_abs_rate_8h": p90,
                "series": recs,
            }
            print("%s: n=%d mean8h=%.5f ann=%.2f%% p90|.|=%.4f"
                  % (sym, n, mean8, ann, p90), flush=True)
        time.sleep(0.5)
    OUT.write_text(json.dumps(out))
    print("-> %s (%d symbols)" % (OUT.name, len(out["symbols"])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
