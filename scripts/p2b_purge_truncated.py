#!/usr/bin/env python3
"""Purge battery cells that ran on truncated series, delete their npz, re-run.

Purge rule (disclosed): a cell is invalid when its recorded span_days is
below 90% of the symbol's expected span (25mo, or young-coin adjusted).
Applies to stage-2 survivor cells AND stage-1 screen cells; both re-run.
"""
import json
import pathlib
import sys

sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_battery as B

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"

YOUNG = {"WIFUSDT": 650, "BONKUSDT": 760, "FLOKIUSDT": 760, "SUIUSDT": 540,
         "APTUSDT": 600, "TONUSDT": 680, "PEPEUSDT": 730}
FX_SPAN = {"1h": 730, "15m": 60, "1d": 1460, "1wk": 1460}
CRYPTO_SPAN = {"1m": 759, "5m": 759, "15m": 759, "1h": 759, "4h": 759, "1d": 759}


def expected_span(sym, tf):
    if sym in B.FX or sym in B.METALS:
        return FX_SPAN.get(tf, 730)
    return int(CRYPTO_SPAN[tf] * min(YOUNG.get(sym, 759), 759) / 759)


def purge(path):
    if not path.exists():
        return []
    kept, purged = [], []
    for line in path.read_text().splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        exp = expected_span(r["symbol"], r["tf"])
        span = r.get("span_days", -1)
        rows = r.get("rows", 0)
        if span >= 0 and span < 0.9 * exp and not r.get("missing_data") and "error" not in r:
            purged.append((r["scenario"], r["symbol"], r["tf"]))
            npz = BAT / "trades" / ("%s__%s__%s.npy" % (r["scenario"], r["symbol"], r["tf"])).replace("/", "_")
            npz.unlink(missing_ok=True)
        else:
            kept.append(line)
    path.write_text("\n".join(kept) + ("\n" if kept else ""))
    return purged


def main():
    p1 = purge(BAT / "cells1.jsonl")
    p2 = purge(BAT / "cells2.jsonl")
    print("purged stage1 cells:", len(p1), "| stage2 cells:", len(p2))
    for p in p2[:12]:
        print("  stage2 purge:", p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
