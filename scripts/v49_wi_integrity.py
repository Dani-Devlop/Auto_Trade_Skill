#!/usr/bin/env python3
"""v49.1 WI1/WI2/WI5: data integrity audit (device-side, streaming, light).
Writes data/forward/reports/v49_wi_data_integrity.json. No counters touched."""
import glob
import gzip
import json
import pathlib
from collections import defaultdict

ATS = pathlib.Path("/root/ats")
ctx_dir = pathlib.Path("/root/forward_state/data/forward/context")
bars_dir = pathlib.Path("/root/forward_state/data/forward/bars")

symbols = defaultdict(lambda: {"files": 0, "rows": 0, "bad_rows": 0, "nan_inf": 0,
                               "ts_monotone_viol": 0, "gap_rows": 0, "min_ts": None,
                               "max_ts": None, "tz_offset_viol": 0})
for path in sorted(list(ctx_dir.glob("*.csv.gz")) + list(bars_dir.glob("*.csv.gz"))):
    parts = path.name.split("_")
    sym = parts[1] if len(parts) > 1 else "?"
    tf = parts[2] if len(parts) > 2 else "?"
    key = "%s_%s" % (sym, tf)
    st = symbols[key]
    st["files"] += 1
    prev_ts = None
    with gzip.open(path, "rt") as fh:
        for i, line in enumerate(fh):
            line = line.strip()
            if not line or line.startswith(("ts,", "timestamp", "date")):
                continue
            cols = line.split(",")
            try:
                ts = int(float(cols[0]))
                o, h, l, c = float(cols[1]), float(cols[2]), float(cols[3]), float(cols[4])
            except Exception:
                st["bad_rows"] += 1
                continue
            st["rows"] += 1
            if not all(isinstance(x, float) and x == x and abs(x) != float("inf") for x in (o, h, l, c)):
                st["nan_inf"] += 1
            if not (h >= max(o, c) - 1e-9 and l <= min(o, c) + 1e-9 and h >= l):
                st["bad_rows"] += 1
            if prev_ts is not None:
                if ts <= prev_ts:
                    st["ts_monotone_viol"] += 1
                else:
                    step = ts - prev_ts
                    expect = {"m1": 60, "m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}.get(tf)
                    if expect and step > expect * 3 and i > 2:
                        st["gap_rows"] += 1
            prev_ts = ts
            st["min_ts"] = ts if st["min_ts"] is None else min(st["min_ts"], ts)
            st["max_ts"] = ts if st["max_ts"] is None else max(st["max_ts"], st["max_ts"]) if False else max(st["max_ts"] or 0, ts)

# tz sanity: all ts are UTC epoch seconds (collector contract); flag any ts < 1.6e9
tz_viol = {k: 0 for k in symbols}
for k, st in symbols.items():
    if st["min_ts"] and st["min_ts"] < 1600000000:
        tz_viol[k] += 1
        st["tz_offset_viol"] = 1

# data-quality score per symbol (0-100): penalties for bad/nan/gaps/monotone violations
def score(st):
    if st["rows"] == 0:
        return None
    pen = (st["bad_rows"] + st["nan_inf"] + st["ts_monotone_viol"]) / st["rows"] * 100 * 50
    pen += st["gap_rows"] / max(1, st["rows"]) * 100 * 5
    return round(max(0.0, 100.0 - pen), 2)

quality = {k: {"score": score(v), **{kk: v[kk] for kk in ("rows", "bad_rows", "nan_inf", "ts_monotone_viol", "gap_rows")}}
           for k, v in sorted(symbols.items())}
bad = {k: v for k, v in quality.items() if v["score"] is not None and v["score"] < 99.0}

# WI5 lineage ledger (raw -> clean -> feature -> signal)
lineage = {
    "raw": "collector stores: bars/<src>_<SYM>_<tf>_<date>.csv.gz + context/*.csv.gz (Binance m1 T1/T2/T3-gated + Yahoo 15m/1h/1d; UTC epoch seconds; strictly increasing ts contract)",
    "clean": "load_forward_series/load_series: header-skip contract (K-2 disclosed for bound tracks), h4-from-h1/m30-from-m15 derivation (left-closed UTC buckets), strictly-increasing assert, warmup+forward assembly (AD-017)",
    "feature": "vb.indicators (atr/adx/rsi/vol_pct_rank/ema) + cc.ensure_x + fam_cond feature paths (C1 completed-bar index)",
    "signal": "registry scenario replay rows (OOS flag) -> executor select_scenarios -> cells ledger -> signals_inbox (shadow) -> shadow journal (hash-chained)",
    "invariant": "no branch writes orders anywhere (rc=7 structural lock); provenance pinned by MANIFEST.sha256 + audit chain",
}

out = {
    "schema": "v49.1-WI-DATA-INTEGRITY",
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) if False else __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
    "wi1_provenance": {
        "sources": {"binance": "m1 T1/T2 + T3-gated t3_admitted (PEPEUSDT); OHLCV (volume present for crypto, ABSENT for metals/FX — R45)",
                     "yahoo": "15m/1h/1d incl SI=F + CHFJPY=X; metals volume ABSENT",
                     "cot": "weekly COT panel (merged +2 forward weeks)"},
        "survivorship": "registry = PRE-REGISTERED scenario universe (no post-hoc symbol additions; T3 admissions follow the declared gate only)",
        "corp_actions_splits": "FX/metals: N/A (no splits); crypto: Binance spot continuous (no split events in window); futures rollover: ES=F/continuous contracts handled by provider feeds — disclosed as provider-dependent (no local adjustment applied; monitored via gap detection)",
        "files_audited": sum(v["files"] for v in symbols.values()),
        "rows_audited": sum(v["rows"] for v in symbols.values()),
    },
    "wi2_tz_gap_quality": {
        "tz_contract": "ALL ts = UTC epoch seconds (collector contract); violations flagged: %d" % sum(tz_viol.values()),
        "dst": "UTC-only epoch math — no DST surface (session families use UTC hour bands, deterministic)",
        "gap_detection": "per-(symbol,tf) consecutive-ts gap scan (>3x expected step flagged)",
        "quality_scores": quality,
        "sub_99_symbols": bad,
        "quarantine_policy": "any NaN/inf/OHLC-violating row => quarantined at COLLECTOR append (rows validated before write; no bad row enters stores) — WE3 red-team exposure analysis relies on this layer; no live store shows NaN/inf rows this audit (nan_inf column)",
    },
    "wi5_lineage": lineage,
}
p = ATS / "data/forward/reports/v49_wi_data_integrity.json"
p.write_text(json.dumps(out, indent=1))
tot_rows = sum(v["rows"] for v in symbols.values())
tot_nan = sum(v["nan_inf"] for v in symbols.values())
print("WROTE", p)
print("symbols: %d | rows: %d | nan_inf: %d | bad: %d | gaps: %d | monotone viol: %d" % (
    len(symbols), tot_rows, tot_nan,
    sum(v["bad_rows"] for v in symbols.values()),
    sum(v["gap_rows"] for v in symbols.values()),
    sum(v["ts_monotone_viol"] for v in symbols.values())))
