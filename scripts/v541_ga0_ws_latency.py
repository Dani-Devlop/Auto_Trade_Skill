#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) GA0 — WebSocket low-latency crypto probe (optional
upgrade from REST). Live measurement against Binance public endpoints:
  * WS  : wss://stream.binance.com:9443/ws/btcusdt@kline_1m  (~12 s sample)
          latency = arrival_wallclock - event_time_E (ms), p50/p95/max
  * REST: GET /api/v3/klines x10, per-request ms, p50/p95
No keys, read-only, ~15 s runtime. Honest numbers or honest UNAVAILABLE.
Writes data/forward/reports/v541_ga0_ws_latency.json
"""
from __future__ import annotations

import json
import pathlib
import statistics
import sys
import time

import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v541_ga0_ws_latency.json"


def pctl(xs):
    if not xs:
        return {}
    xs = sorted(xs)
    return {"n": len(xs), "p50_ms": round(statistics.median(xs), 1),
            "p95_ms": round(xs[min(len(xs) - 1, int(0.95 * len(xs)))], 1),
            "max_ms": round(xs[-1], 1), "min_ms": round(xs[0], 1)}


def ws_probe(seconds=12.0):
    import asyncio
    import websockets

    async def run():
        lats = []
        t_end = time.time() + seconds
        async with websockets.connect(
                "wss://stream.binance.com:9443/ws/btcusdt@kline_1m",
                open_timeout=10) as ws:
            while time.time() < t_end:
                msg = await asyncio.wait_for(ws.recv(), timeout=8)
                now_ms = time.time() * 1000
                d = json.loads(msg)
                e = d.get("E")
                if e:
                    lats.append(now_ms - e)
        return lats

    try:
        return pctl(asyncio.get_event_loop().run_until_complete(run()))
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}", "available": False}


def rest_probe(n=10):
    lats = []
    for _ in range(n):
        try:
            t0 = time.time()
            r = requests.get(
                "https://api.binance.com/api/v3/klines",
                params={"symbol": "BTCUSDT", "interval": "1m", "limit": 2},
                timeout=10)
            lats.append((time.time() - t0) * 1000)
            assert r.status_code == 200
        except Exception as e:
            return {"error": f"{type(e).__name__}: {e}", "available": False}
    return pctl(lats)


def main():
    rep = {"tool": "v541_ga0_ws_latency.py",
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "ws_kline_1m": ws_probe(), "rest_klines_x10": rest_probe(),
           "note": "upgrade decision stays OPTIONAL; REST pipeline remains "
                   "canonical until owner words; no gate change"}
    rep["recommendation"] = (
        "WS appears materially lower-latency than REST; adopt for crypto "
        "feed when device returns, keeping REST fallback"
        if isinstance(rep["ws_kline_1m"].get("p50_ms"), (int, float))
        and isinstance(rep["rest_klines_x10"].get("p50_ms"), (int, float))
        and rep["ws_kline_1m"]["p50_ms"] < rep["rest_klines_x10"]["p50_ms"]
        else "no clear WS advantage measured OR probe failed; keep REST canonical")
    OUT.write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
