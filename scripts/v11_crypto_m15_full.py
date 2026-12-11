#!/usr/bin/env python3
"""v11 data completion — crypto m15 full-span files.

The v10 battery's load_series() reads {SYM}_m15_full.csv.gz for crypto m15
scenarios. v10_binance_m1.py derives only m30/h1/h4/d1 'full' files; the m15
base (concat of the sha-verified monthly dumps) must be assembled here with
the identical ops used for every other full file: concat -> drop_duplicates
('ts') -> sort_values('ts'). Monthly inputs are already verified byte-identical
to the committed manifest, so the resulting bars reproduce the v10 run.
"""
from __future__ import annotations

import hashlib
import json
import pathlib

import pandas as pd

REPO = pathlib.Path("/home/z/my-project/workspace/v11/Auto_Trade_Skill")
BNV = REPO / "data" / "universe" / "binance_vision"
SYMS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT",
        "ADAUSDT", "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"]
MONTHS = [(2024, 12)] + [(2025, m) for m in range(1, 13)] + \
         [(2026, m) for m in range(1, 12)]


def sha12(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12]


def main() -> int:
    man_path = BNV / "manifest_binance_v10.json"
    man = json.loads(man_path.read_text())
    for sym in SYMS:
        parts = []
        for (y, m) in MONTHS:
            f = BNV / ("%s_15m_%04d-%02d.csv.gz" % (sym, y, m))
            if f.exists():
                parts.append(pd.read_csv(f, compression="gzip"))
        if not parts:
            print("%s: NO monthly parts" % sym)
            continue
        full = pd.concat(parts, ignore_index=True).drop_duplicates("ts") \
            .sort_values("ts")
        out = BNV / ("%s_m15_full.csv.gz" % sym)
        payload = full.to_csv(index=False).encode()
        import gzip
        with gzip.open(out, "wb") as fh:
            fh.write(payload)
        print("%s m15_full: %d rows, span %d..%d, sha12 %s"
              % (sym, len(full), int(full["ts"].iloc[0]), int(full["ts"].iloc[-1]),
                 hashlib.sha256(payload).hexdigest()[:12]), flush=True)
        man.setdefault("symbols", {}).setdefault(sym, {})["m15"] = \
            {"sha256_12": hashlib.sha256(payload).hexdigest()[:12],
             "rows": len(full)}
    man["updated_at_utc"] = pd.Timestamp.utcnow().isoformat()
    man_path.write_text(json.dumps(man, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
