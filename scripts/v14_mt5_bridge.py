#!/usr/bin/env python3
"""2I-PERSIST MT5 BRIDGE — persistent broker-M1 ingest, DATA-ONLY (V3/V4/V8).

Companion to scripts/v14_mt5_attempt.py (V4): once the AgentBridge EA runs
inside MT5-under-wine on the VPS, THIS service persists broker M1 bars for
cost calibration / broker-data evidence. It ingests NOTHING else and
contains NO order code — real-demo orders stay forbidden until pass-set>0
AND owner words CONNECT MT5; live orders require CONNECT LIVE (V8).

FILE-IPC CONTRACT (documented here because NO committed EA protocol exists:
the sandbox attempt never reached bridge attach — docs/reports/
phase2h_mt5_install.md section 2: "NO bridge EA (nothing to attach)"):
  data/forward/mt5/bridge/M1_<BROKERSYM>.csv
      header: ts,o,h,l,c,v
      ts = epoch seconds UTC of bar OPEN, one line per CLOSED M1 bar,
      append-only (the EA appends; the bridge never rewrites EA files)
  data/forward/mt5/bridge/bridge_alive.json   (optional EA heartbeat)
      {"utc": "...", "server": "MetaQuotes-Demo", "demo": true,
       "account_info": { ...echoed VERBATIM into the status file... }}

INGEST RULES (honesty):
  * byte-offset resume (data/forward/mt5/bridge_offsets.json) — a partial
    trailing line is never consumed; crash-safe re-runs are idempotent;
  * per-file monotonic ts guard (rows with ts <= last ingested ts skipped,
    counted verbatim);
  * broker symbol -> engine symbol ONLY via explicit --map BROKER=ENGINE
    or identity for XAUUSD/XAGUSD/CHFJPY; unmapped symbols are logged
    verbatim and skipped (never guessed);
  * stores live under data/forward/broker/ (NEVER data/forward/bars/ —
    the executor's series loader globs bars/+context/ only, so broker bars
    can NEVER silently mix into candidate series). Broker M1 is
    COST-CALIBRATION/EVIDENCE data until any series-source change is
    PRE-REGISTERED (AD-017: no silent semantics change);
  * same store format as the collector (ts,o,h,l,c,v; sha256-12 manifest,
    kind "broker_m1");
  * with no EA output the status is WAITING_FOR_EA — nothing fabricated.

Usage:
  python3 scripts/v14_mt5_bridge.py --every 10
  python3 scripts/v14_mt5_bridge.py --once            (tests)
  python3 scripts/v14_mt5_bridge.py --map EURUSD=XAUUSD
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import signal
import sys
import time

import v14_collector as col  # reuse append_rows/sha12/manifest format

ROOT = pathlib.Path(__file__).resolve().parents[1]
FWD = ROOT / "data" / "forward"
BRIDGE_DIR = FWD / "mt5" / "bridge"
BROKER = FWD / "broker"
OFFSETS = FWD / "mt5" / "bridge_offsets.json"
STATUS = FWD / "mt5_bridge_status.json"
INGEST_LOG = FWD / "mt5_ingest_log.jsonl"
IDENTITY_SYMS = ("XAUUSD", "XAGUSD", "CHFJPY")
BANNED_ENV = ("ATS_ALLOW_ORDERS", "ATS_FORCE_ORDERS", "ATS_REAL_DEMO",
              "ATS_CONNECT_LIVE", "ATS_CONNECT_MT5")
IPC_CONTRACT = ("M1_<BROKERSYM>.csv header ts,o,h,l,c,v (ts=epoch-UTC bar "
                "open, closed M1 bars, append-only) + optional "
                "bridge_alive.json; documented because no committed EA "
                "protocol exists (phase2h: NO bridge EA)")


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def guard_no_orders() -> bool:
    found = [k for k in os.environ if k.upper() in BANNED_ENV]
    if found:
        log("V8 REFUSAL: order-enabling env present (%s) — bridge is "
            "DATA-ONLY; rc=7. Nothing was faked." % ",".join(found))
    return bool(found)


def load_json(p: pathlib.Path, default):
    return json.loads(p.read_text()) if p.exists() else default


def parse_map(pairs: list[str] | None) -> dict:
    m = {s: s for s in IDENTITY_SYMS}
    for p in pairs or []:
        if "=" not in p:
            raise SystemExit("--map expects BROKER=ENGINE, got %r" % p)
        b, e = p.split("=", 1)
        m[b.strip()] = e.strip()
    return m


def ingest_file(path: pathlib.Path, offsets: dict, sym_map: dict,
                fwd_start: int, now_utc: str) -> dict:
    """Consume new bytes of one EA file. Returns per-file ingest record."""
    name = path.name
    off = int(offsets.get(name, {}).get("byte", 0))
    last_ts = int(offsets.get(name, {}).get("last_ts", -1))
    prev_total = int(offsets.get(name, {}).get("rows_total", 0))
    size = path.stat().st_size
    rec = {"file": name, "new_bytes": max(0, size - off), "rows_ok": 0,
           "rows_skipped_stale": 0, "rows_malformed": 0, "symbol_skipped": None,
           "ts_min": None, "ts_max": None}
    if size <= off:
        return rec
    with open(path, "rb") as fh:
        fh.seek(off)
        chunk = fh.read()
    lines = chunk.split(b"\n")
    tail_complete = chunk.endswith(b"\n")
    complete, partial = (lines[:-1], lines[-1]) if not tail_complete \
        else (lines, b"")
    new_off = off + sum(len(l) + 1 for l in complete)
    by_engine: dict[str, list[tuple]] = {}
    broker_sym = name[3:-4] if name.startswith("M1_") and name.endswith(".csv") else None
    engine = sym_map.get(broker_sym) if broker_sym else None
    if engine is None:
        rec["symbol_skipped"] = broker_sym
        log("bridge: unmapped broker symbol %r (file %s) — logged verbatim, "
            "skipped (no guessing); pass --map %s=ENGINE to admit it" %
            (broker_sym, name, broker_sym))
        return rec
    for raw in complete:
        s = raw.decode("utf-8", "replace").strip()
        if not s or s.lower().startswith("ts,"):
            continue
        a = s.split(",")
        if len(a) != 6:
            rec["rows_malformed"] += 1
            continue
        try:
            r = (float(a[0]), float(a[1]), float(a[2]), float(a[3]),
                 float(a[4]), float(a[5]))
        except ValueError:
            rec["rows_malformed"] += 1
            continue
        ts = int(r[0])
        if ts <= last_ts:
            rec["rows_skipped_stale"] += 1
            continue
        last_ts = ts
        by_engine.setdefault(engine, []).append(r)
        rec["rows_ok"] += 1
        rec["ts_min"] = ts if rec["ts_min"] is None else min(rec["ts_min"], ts)
        rec["ts_max"] = ts if rec["ts_max"] is None else max(rec["ts_max"], ts)
    meta = {}
    for eng, rows in by_engine.items():
        for r in rows:
            p = BROKER / col.store_path("mt5b", eng, "m1", int(r[0])).name
            if col.append_rows(p, [r]):
                meta[str(p.relative_to(FWD))] = {
                    "sha256_12": col.sha12(p), "kind": "broker_m1",
                    "source": "mt5_broker_file_ipc",
                    "updated_utc": now_utc}
    if meta:
        col.manifest_update(meta)
    offsets[name] = {"byte": new_off, "last_ts": last_ts,
                     "engine": engine, "rows_total": prev_total + rec["rows_ok"],
                     "updated_utc": now_utc}
    return rec


def write_status(verdict: str, fields: dict) -> None:
    data = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "verdict": verdict,
            "mode": "DATA-ONLY (V3/V8): broker M1 for cost calibration; "
                    "NO order code; demo orders locked until pass-set>0 "
                    "AND owner words CONNECT MT5",
            "ipc_contract": IPC_CONTRACT,
            "stores": "data/forward/broker/ (isolated from executor series)",
            **fields}
    STATUS.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATUS.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
    tmp.replace(STATUS)


def _stop(signum, _frm):
    global RUN
    RUN = False
    log("signal %d -> graceful stop (offsets persist)" % signum)


def main() -> int:
    global RUN
    if guard_no_orders():
        return 7
    ap = argparse.ArgumentParser()
    ap.add_argument("--every", type=int, default=10)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--map", action="append", metavar="BROKER=ENGINE")
    ap.add_argument("--root", default=None, help="override repo root (tests)")
    a = ap.parse_args()
    if a.root:
        global ROOT, FWD, BRIDGE_DIR, BROKER, OFFSETS, STATUS, INGEST_LOG
        ROOT = pathlib.Path(a.root)
        FWD = ROOT / "data" / "forward"
        BRIDGE_DIR = FWD / "mt5" / "bridge"
        BROKER = FWD / "broker"
        OFFSETS = FWD / "mt5" / "bridge_offsets.json"
        STATUS = FWD / "mt5_bridge_status.json"
        INGEST_LOG = FWD / "mt5_ingest_log.jsonl"
        # collector helpers that touch shared paths must follow --root too
        col.FWD = FWD
        col.MANIFEST = FWD / "manifest.json"
        col.CHECKPOINTS = FWD / "checkpoints.json"
    prereg = col.load_prereg(ROOT)
    fwd_start = int(prereg["forward_start_epoch_s"])
    sym_map = parse_map(a.map)
    log("2I-PERSIST MT5 bridge: DATA-ONLY, ipc=%s, symbols=%s, every=%ds"
        % (IPC_CONTRACT.split(" header")[0], ",".join(sorted(sym_map)), a.every))
    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)

    RUN = True
    while RUN:
        now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        offsets = load_json(OFFSETS, {})
        alive = load_json(BRIDGE_DIR / "bridge_alive.json", None)
        files = sorted(BRIDGE_DIR.glob("M1_*.csv")) if BRIDGE_DIR.exists() else []
        recs = []
        for p in files:
            recs.append(ingest_file(p, offsets, sym_map, fwd_start, now_utc))
        if recs:
            OFFSETS.parent.mkdir(parents=True, exist_ok=True)
            tmp = OFFSETS.with_suffix(".tmp")
            tmp.write_text(json.dumps(offsets, indent=1, sort_keys=True) + "\n")
            tmp.replace(OFFSETS)
            with open(INGEST_LOG, "a") as fh:
                fh.write(json.dumps({"utc": now_utc, "records": recs,
                                     "forward_start_utc": prereg["forward_start_utc"],
                                     "note": "broker M1 ingest; rows with "
                                             "ts>=forward_start are forward "
                                             "classified at eval time"},
                                    sort_keys=True) + "\n")
        rows_now = sum(r["rows_ok"] for r in recs)
        total_rows = sum(int(o.get("rows_total", 0)) for o in offsets.values())  # persistent across restarts
        verdict = ("WAITING_FOR_EA" if not files else
                   "INGESTING" if rows_now else "IDLE")
        write_status(verdict, {
            "files_seen": [p.name for p in files],
            "rows_ingested_total": total_rows,
            "rows_this_cycle": rows_now,
            "bridge_alive": alive,
            "symbol_map": sym_map,
            "last_records": recs[-4:],
            "m7_note": "if the EA never attaches (protector abort), this "
                       "status stays WAITING_FOR_EA and the campaign "
                       "continues via the V3 collector with v10 costs + "
                       "2x sensitivity — M7 fallback, nothing faked"})
        log("bridge cycle: verdict=%s rows=%d (total %d)" %
            (verdict, rows_now, total_rows))
        if a.once:
            return 0
        time.sleep(max(1, a.every))
    log("bridge stopped gracefully")
    return 0


if __name__ == "__main__":
    sys.exit(main())
