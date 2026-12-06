#!/usr/bin/env python3
"""R3 research data download: execute the acquisition plan, record verbatim
results, write data/manifest.json. Idempotent (safe to re-run)."""
from __future__ import annotations

import json
import sys
import time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

from learning import data_sources as ds  # noqa: E402

FX_DAILY = ["EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "USDCAD=X",
            "USDCHF=X", "NZDUSD=X", "XAUUSD=X", "EURJPY=X"]
FX_1H = FX_DAILY
FX_15M = ["EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "XAUUSD=X"]
CRYPTO_1D = ["BTCUSDT", "ETHUSDT", "PAXGUSDT"]  # PAXG = tokenized gold (XAU proxy)
CRYPTO_1H = ["BTCUSDT", "ETHUSDT"]

results = {"ok": [], "fail": []}


def run(name: str, fn, *args, skip_if=None, **kw):
    if skip_if is not None and skip_if.exists() and skip_if.stat().st_size > 200:
        print("SKIP %-38s cached (%d bytes)" % (name, skip_if.stat().st_size))
        return
    t0 = time.time()
    try:
        res = fn(*args, **kw)
    except Exception as exc:  # noqa: BLE001 - record, never crash the batch
        res = {"ok": False, "detail": "%s: %s" % (type(exc).__name__, exc)}
    dur = round(time.time() - t0, 1)
    if res.get("ok"):
        rec = res["record"]
        results["ok"].append({"step": name, "record": rec, "seconds": dur})
        print("OK   %-38s rows=%-7d %s .. %s (%ss)"
              % (name, rec.get("rows", -1), rec.get("first_ts", "")[:10],
                 rec.get("last_ts", "")[:10], dur))
    else:
        results["fail"].append({"step": name, "detail": res.get("detail"), "seconds": dur})
        print("FAIL %-38s %s (%ss)" % (name, res.get("detail"), dur))
    time.sleep(2.0)  # pacing: Yahoo throttles rapid bursts (HTTP 429)


def main() -> int:
    print("== R3 data acquisition ==")
    for sym in CRYPTO_1D:
        run("binance-1d %s" % sym, ds.fetch_binance_save, sym, "1d", 3300,
            skip_if=ds.RAW / "binance" / ("%s_1d.csv" % sym))
    for sym in CRYPTO_1H:
        run("binance-1h %s" % sym, ds.fetch_binance_save, sym, "1h", 730,
            skip_if=ds.RAW / "binance" / ("%s_1h.csv" % sym))
    for pair in ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "EURJPY"]:
        run("frankfurter-1d %s" % pair, ds.fetch_frankfurter_save, pair,
            skip_if=ds.RAW / "frankfurter" / ("%s_1d.csv" % pair))
    for sym in FX_DAILY:
        run("yahoo-daily %s" % sym, ds.fetch_yahoo_save, sym, "1d", 7400,
            skip_if=ds.RAW / "yahoo" / ("%s_1d.csv" % sym.replace("=", "")))
    for sym in FX_1H:
        run("yahoo-1h %s" % sym, ds.fetch_yahoo_save, sym, "1h", 730,
            skip_if=ds.RAW / "yahoo" / ("%s_1h.csv" % sym.replace("=", "")))
    for sym in FX_15M:
        run("yahoo-15m %s" % sym, ds.fetch_yahoo_save, sym, "15m", 60,
            skip_if=ds.RAW / "yahoo" / ("%s_15m.csv" % sym.replace("=", "")))
    for sym in ["eurusd", "gbpusd", "xauusd"]:
        run("stooq-daily %s" % sym, ds.try_stooq, sym, skip_if=ds.RAW / "stooq" / ("%s_d.csv" % sym))
    run("histdata eurusd 2023", ds.try_histdata, "eurusd", "2023",
        skip_if=ds.RAW / "histdata" / "eurusd_M1_2023.zip")
    run("dukascopy EURUSD tick 2024-06-03", ds.try_dukascopy, "EURUSD", 2024, 6, 3,
        skip_if=ds.RAW / "dukascopy" / "EURUSD_20240603_00h.bi5")
    run("dukascopy GBPUSD tick 2024-06-03", ds.try_dukascopy, "GBPUSD", 2024, 6, 3,
        skip_if=ds.RAW / "dukascopy" / "GBPUSD_20240603_00h.bi5")
    manifest = ds.write_manifest()
    n_files = len(manifest["files"])
    total_rows = sum(f.get("rows", 0) for f in manifest["files"])
    print("manifest: %d files, %d rows total -> data/manifest.json" % (n_files, total_rows))
    with open("data/fetch_results.json", "w") as fh:
        json.dump(results, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
