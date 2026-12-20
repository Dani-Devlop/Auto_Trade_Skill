#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — MA3 SANDBOX SOAK INBOX HELPER (committed, reproducible).

Appends N synthetic signals (label MOCK_SANDBOX) to data/forward/shadow/signals_inbox.jsonl
with schema IDENTICAL to v45_shadow_engine.mock_inbox output. Symbols are restricted to
crypto bases that have REAL committed exchange M1 bars in-repo (label EXCHANGE_M1 at fill
time) because the device bridge is down (device dark 48.19h) and metals have no in-repo M1.

THIS IS ENGINE-MACHINERY VALIDATION ONLY (R52 sandbox arm):
  - NOT a demo track record, NOT production proof, NOT device proof.
  - The R52 sustained record (REAL broker demo quotes from the MT5 bridge wire M1 +
    SYMBOLINFO median spreads, >=24h or >=100 signals, risk manager + kill-switch,
    tamper-evident journal) is produced ON DEVICE after the owner deploys
    deploy/Dockerfile. Status stays PENDING_DEVICE_RUN until then (R51: never fake
    device access).
No orders; counters untouched; rc=7 lock active (engine-structural).
"""
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
INBOX = ROOT / "data" / "forward" / "shadow" / "signals_inbox.jsonl"
BARS = ROOT / "data" / "forward" / "bars"

# crypto symbols with REAL committed exchange M1 bars in-repo (verified 2026-12-20)
REAL_M1_SYMS = ["BTCUSDT", "ETHUSDT", "XRPUSDT"]


def _read_bars_gz(sym):
    import gzip
    arrs = []
    for p in sorted(BARS.glob("bnc_%s_m1_*.csv.gz" % sym)):
        with gzip.open(p, "rt") as fh:
            next(fh)  # header
            for line in fh:
                arrs.append(line.strip().split(","))
    if not arrs:
        return None
    a = np.array(arrs, dtype=np.float64)  # ts,o,h,l,c,v
    return a[a[:, 0].argsort()]


def main() -> int:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261220
    rng = np.random.RandomState(seed)
    made, skipped = 0, 0
    out = []
    per = {}
    for i in range(n):
        sym = REAL_M1_SYMS[i % len(REAL_M1_SYMS)]
        a = _read_bars_gz(sym)
        if a is None or len(a) < 1000:
            skipped += 1
            continue
        j = int(rng.randint(200, len(a) - 700))
        out.append({
            "key": "MOCK|%s|%d|%d" % (sym, seed, i),
            "scenario": "MOCK-%s-%d" % (sym, i % 4),
            "track": "mock",
            "symbol": sym,
            "side": int(rng.randint(1, 3)),
            "ts_in": float(a[j, 0]),
            "risk_ret": round(float(rng.uniform(0.002, 0.006)), 6),
            "exit_family": ["be1r_t", "R2", "R3"][i % 3],
            "label": "MOCK_SANDBOX",
        })
        per[sym] = per.get(sym, 0) + 1
        made += 1
    INBOX.parent.mkdir(parents=True, exist_ok=True)
    with INBOX.open("a") as fh:
        for r in out:
            fh.write(json.dumps(r) + "\n")
    print(json.dumps({"appended": made, "skipped_no_bars": skipped, "per_symbol": per,
                      "seed": seed, "label": "MOCK_SANDBOX",
                      "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
