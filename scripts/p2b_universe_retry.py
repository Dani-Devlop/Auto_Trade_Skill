#!/usr/bin/env python3
"""B2 retry: recover binance cells lost to transient rate-limit failures.

Sequential single-worker re-fetch (polite pacing) of the cells missing from
the manifest; existing csv.gz files are left untouched. After this, run
scripts/p2b_coverage_rebuild.py to rebuild manifest + coverage from disk.
"""
import sys
import time

sys.path.insert(0, ".")
sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

MISSING = [
    ("LINKUSDT", "5m"), ("LINKUSDT", "4h"), ("AVAXUSDT", "15m"), ("AVAXUSDT", "4h"),
    ("DOTUSDT", "1m"), ("DOTUSDT", "15m"), ("DOTUSDT", "4h"),
    ("LTCUSDT", "1m"), ("LTCUSDT", "5m"), ("LTCUSDT", "15m"), ("LTCUSDT", "1h"),
    ("BCHUSDT", "5m"), ("BCHUSDT", "15m"), ("BCHUSDT", "1h"),
    ("TRXUSDT", "1m"),
]

def main() -> int:
    ok = fail = 0
    for sym, tf in MISSING:
        for attempt in (1, 2, 3):
            try:
                res = U.fetch_binance_cell(sym, tf, U.DAYS_BACK)
            except Exception as exc:  # noqa: BLE001
                res = {"ok": False, "detail": "%s: %s" % (type(exc).__name__, exc)}
            if res.get("ok"):
                r = res["record"]
                print("OK   retry %-9s %-4s rows=%-8d (attempt %d)"
                      % (sym, tf, r["rows"], attempt), flush=True)
                ok += 1
                break
            print("fail retry %-9s %-4s attempt %d: %s"
                  % (sym, tf, attempt, str(res.get("detail"))[:120]), flush=True)
            time.sleep(8 * attempt)
        else:
            fail += 1
        time.sleep(2.0)
    print("RETRY DONE: ok=%d fail=%d" % (ok, fail))
    return 0 if fail == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
