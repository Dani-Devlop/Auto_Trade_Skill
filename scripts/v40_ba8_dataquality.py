#!/usr/bin/env python3
"""v40 BA8 DATA-QUALITY CROSS-VALIDATION — sandbox-feasible scope (declared):
  A) broker M1 vs collector Yahoo m15/h1 (XAU/XAG/CHFJPY, overlap 2026-12-13..16): close bps
     divergence, return corr, high/low range ratio; feeds R35.
  B) broker M1 internal integrity: OHLC violations, dup ts, gap audit; snapshot vs _live continuity.
  C) histdata 22-symbol integrity: OHLC violations, dup ts, zero-volume share, weekend gap sanity.
  D) binance m1 forward bars integrity (gap audit).
  SKIPPED with disclosure: histdata-vs-yahoo 2024-25 (no local yahoo archive from that era;
  device-side task when SSH returns).
Output: data/battery/v40_ba8_dataquality.json.
"""
import glob
import gzip
import json
import pathlib
import sys
import time
from collections import Counter

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402

OUT = ROOT / "data" / "battery" / "v40_ba8_dataquality.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def read_csv(path):
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as fh:
        lines = [ln.split(",") for ln in fh.read().splitlines()[1:] if ln.strip()]
    a = np.array([[float(x) for x in r[:6]] for r in lines], dtype=np.float64)
    return a


def integrity(a, name):
    ts, o, h, l, c, v = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5]
    viol_ohlc = int(np.sum((h < np.maximum(o, c)) | (l > np.minimum(o, c)) | (h < l) | (o <= 0)))
    dup = int(np.sum(np.diff(ts) == 0))
    unsorted = int(np.sum(np.diff(ts) < 0))
    dt = np.diff(ts)
    pos = dt[dt > 0]
    med = float(np.median(pos)) if len(pos) else 60.0
    gaps_3x = int(np.sum(dt > 3 * med))
    zvol = float(np.mean(v <= 0)) if len(v) else None
    zero_rng = float(np.mean((h - l) <= 0))
    return {"source": name, "n": len(ts), "ohlc_violations": viol_ohlc, "dup_ts": dup,
            "unsorted": unsorted, "gaps_gt_3x_median": gaps_3x,
            "zero_volume_share": round(zvol, 5) if zvol is not None else None,
            "zero_range_share": round(zero_rng, 5),
            "first": time.strftime("%Y-%m-%d %H:%M", time.gmtime(int(ts[0]))),
            "last": time.strftime("%Y-%m-%d %H:%M", time.gmtime(int(ts[-1])))}


def agg(a, sec):
    """Aggregate m1 rows to sec-second buckets (h1=3600, m15=900)."""
    ts, o, h, l, c, v = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5]
    b = ts // sec * sec
    out = []
    for t in np.unique(b):
        m = b == t
        out.append((t, o[m][0], h[m].max(), l[m].min(), c[m][-1], v[m].sum()))
    a2 = np.array(out)
    return a2


def compare(a, b, sec, tag):
    A, B = agg(a, sec), agg(b, sec)
    ta = dict((int(r[0]), r) for r in A)
    tb = dict((int(r[0]), r) for r in B)
    common = sorted(set(ta) & set(tb))
    if len(common) < 20:
        return {"tag": tag, "n_common": len(common), "note": "insufficient overlap"}
    ca = np.array([ta[t][4] for t in common])
    cb = np.array([tb[t][4] for t in common])
    bps = (ca - cb) / cb * 1e4
    ra = np.diff(np.log(ca))
    rb = np.diff(np.log(cb))
    rng_a = np.array([ta[t][2] - ta[t][3] for t in common])
    rng_b = np.array([tb[t][2] - tb[t][3] for t in common])
    return {"tag": tag, "n_common": len(common),
            "mean_close_bps": round(float(np.mean(np.abs(bps))), 2),
            "p95_abs_close_bps": round(float(np.percentile(np.abs(bps), 95)), 2),
            "pct_gt_5bps": round(float(np.mean(np.abs(bps) > 5)) * 100, 1),
            "ret_corr": round(float(np.corrcoef(ra, rb)[0, 1]), 4) if len(ra) > 3 else None,
            "range_ratio_broker_vs_yahoo": round(float(np.mean(rng_a / np.maximum(rng_b, 1e-9))), 3),
            "window": [time.strftime("%m-%d %H:%M", time.gmtime(common[0])),
                       time.strftime("%m-%d %H:%M", time.gmtime(common[-1]))]}


def main():
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "A_broker_vs_yahoo": [], "B_broker_integrity": [], "C_histdata": [],
           "D_binance_m1": [], "skipped": []}
    # A + B
    bdir = ROOT / "data" / "forward" / "broker" / "bars"
    ydir = ROOT / "data" / "forward" / "bars"
    for sym in ("XAUUSD", "XAGUSD", "CHFJPY"):
        mb = bdir / ("M1_%s.csv" % sym)
        if mb.exists():
            a = read_csv(mb)
            out["B_broker_integrity"].append(integrity(a, "broker_M1_%s" % sym))
            for tf, sec in (("m15", 900), ("h1", 3600)):
                yf = sorted(ydir.glob("yah_%s_%s_*.csv.gz" % (sym, tf)))
                if not yf:
                    out["skipped"].append("yahoo %s %s missing" % (sym, tf))
                    continue
                ys = [read_csv(f) for f in yf]
                ys = [x for x in ys if len(x)]
                if not ys:
                    out["skipped"].append("yahoo %s %s all-empty" % (sym, tf))
                    continue
                yb = np.vstack(ys)
                out["A_broker_vs_yahoo"].append(compare(a, yb, sec, "%s broker-vs-yahoo %s" % (sym, tf)))
            lv = bdir / ("M1_%s_live.csv" % sym)
            if lv.exists():
                b = read_csv(lv)
                ov = int(np.intersect1d(a[:, 0], b[:, 0]).size)
                out["B_broker_integrity"].append({"source": "%s snapshot-vs-live" % sym,
                                                  "overlap_ts": ov,
                                                  "snap_n": len(a), "live_n": len(b)})
            log("%s done" % sym)
    # C: histdata integrity
    hist = ROOT / "data" / "universe" / "histdata"
    for f in sorted(hist.glob("*_m1_2025.csv.gz")):
        sym = f.name.split("_")[0]
        a = read_csv(f)
        out["C_histdata"].append(integrity(a, "histdata_m1_2025_%s" % sym))
    log("histdata integrity: %d syms" % len(out["C_histdata"]))
    # D: binance m1 forward
    for f in sorted(ydir.glob("bnc_BTCUSDT_m1_*.csv.gz")):
        a = read_csv(f)
        out["D_binance_m1"].append(integrity(a, f.name))
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("wrote %s" % OUT)


if __name__ == "__main__":
    main()
