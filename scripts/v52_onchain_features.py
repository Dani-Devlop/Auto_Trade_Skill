#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PHASE 5A (v52) OA3 — ON-CHAIN FEATURE JOIN LIBRARY (no-lookahead, stdlib-only).

The ONLY sanctioned way any consumer (OB0 family miner, OB1 confluence gate,
OB2 walk-forward, executor confluence check) may read data/onchain features:

    last_feature_before(feature, symbol, signal_ts_epoch, max_age_s=None)

NO-LOOKAHEAD CONTRACT (R202, enforced by tests/test_v52_oa3_no_lookahead.py):
  1. A feature row with ts_utc == signal ts is NEVER returned (strict `<`).
     Rationale: a feature fetched AT the signal instant is not knowable at
     signal-decision time (fetch wall-clock >= decision); strict-before is the
     conservative, fail-closed semantics.
  2. Rows are sorted by ts; ties impossible (one fetch per hour, single writer).
  3. max_age_s staleness quarantine: if the newest usable row is older than
     signal_ts - max_age_s, return None (consumer must treat as MISSING, never
     carry-forward the stale value silently).
  4. Missing feature/symbol -> None (never zero-fill: zeros are signals here —
     e.g. net-flow 0; a MISSING source must not masquerade as a zero flow).
  5. All ts are UTC ISO-8601 with Z suffix; parse fails closed on anything else.
"""
import bisect
import calendar
import csv
import os
import time

DEFAULT_MAX_AGE_S = 5400          # 1.5h: hourly collector + 30min grace


def parse_ts_utc(s):
    """ISO-8601 Z-suffix UTC -> epoch seconds. Fails closed (ValueError) otherwise."""
    s = s.strip() if isinstance(s, str) else s
    if not (isinstance(s, str) and s.endswith("Z")):
        raise ValueError("ts not UTC-Z: %r" % (s,))
    fmts = ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S.%fZ")
    for f in fmts:
        try:
            return calendar.timegm(time.strptime(s, f))
        except (ValueError, TypeError):
            continue
    raise ValueError("ts not UTC-Z parseable: %r" % (s,))


def load_features(path):
    """features_hourly.csv -> {(feature, symbol): [(ts_epoch, value_str, source)]} sorted.

    Malformed rows are SKIPPED and counted (returned in meta) — never repaired,
    never fabricated (R202)."""
    out = {}
    meta = {"rows": 0, "skipped": 0}
    if not os.path.exists(path):
        return out, meta
    with open(path) as f:
        for row in csv.DictReader(f):
            meta["rows"] += 1
            try:
                ts = parse_ts_utc(row["ts_utc"])
                key = (row["feature"], row["symbol"])
                val = row["value"]
                src = row.get("source", "")
            except Exception:
                meta["skipped"] += 1
                continue
            out.setdefault(key, []).append((ts, val, src))
    for k in out:
        out[k].sort(key=lambda r: r[0])
    return out, meta


def last_feature_before(feats, feature, symbol, signal_ts_epoch, max_age_s=None):
    """Strict no-lookahead join. Returns (ts_epoch, value_str, source) or None."""
    series = feats.get((feature, symbol))
    if not series:
        return None
    ts_list = [r[0] for r in series]
    idx = bisect.bisect_left(ts_list, signal_ts_epoch) - 1   # strictly <
    if idx < 0:
        return None
    ts, val, src = series[idx]
    if max_age_s is not None and (signal_ts_epoch - ts) > max_age_s:
        return None                    # stale quarantine (contract 3)
    return (ts, val, src)


def staleness_report(feats, now_epoch, max_age_s=DEFAULT_MAX_AGE_S):
    """[(feature, symbol, last_ts_epoch, age_s)] for rows older than max_age."""
    rep = []
    for (feature, symbol), series in sorted(feats.items()):
        if not series:
            continue
        last = series[-1]
        age = now_epoch - last[0]
        if age > max_age_s:
            rep.append((feature, symbol, last[0], int(age)))
    return rep


def provenance_summary(path):
    """provenance_log.jsonl -> {source: {calls, ok, bytes, max_latency_ms}} (audit)."""
    out = {}
    if not os.path.exists(path):
        return out
    import json
    with open(path) as f:
        for line in f:
            try:
                row = json.loads(line)
            except Exception:
                continue
            src = row.get("source", "?")
            e = out.setdefault(src, {"calls": 0, "ok": 0, "bytes": 0, "max_latency_ms": 0.0})
            e["calls"] += 1
            e["bytes"] += int(row.get("bytes") or 0)
            if int(row.get("status") or 0) == 200:
                e["ok"] += 1
            e["max_latency_ms"] = max(e["max_latency_ms"], float(row.get("latency_ms") or 0))
    return out


def walk_forward_split(ts_list, split_epoch, embargo_s=0, purge_s=0):
    """R199 held-out split: train = ts < split-purge; eval = ts >= split+embargo.

    Returns (train_ts, eval_ts) sorted. Pins: NOTHING in train touches eval
    (purge removes pre-split leakage window; embargo removes post-split
    contamination window); equal-to-split rows belong to EVAL (never train)."""
    train = sorted(t for t in ts_list if t < split_epoch - purge_s)
    ev = sorted(t for t in ts_list if t >= split_epoch + embargo_s)
    return train, ev
