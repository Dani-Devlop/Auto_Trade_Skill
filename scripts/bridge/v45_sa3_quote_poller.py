#!/usr/bin/env python3
"""PHASE 3S (v45) SA3 REAL-QUOTE POLLER (R102) — broker demo quotes via ATS_Bridge.

One poll cycle (--once):
  for each symbol in the resolved universe:
    - SYMBOLINFO -> append one engine-compatible snapshot row to
      data/forward/broker/broker_spread_snapshots.jsonl
      {utc, kind:"SYMBOLINFO", name, derived:{spread_price_units,...}, source, ...}
      (schema exactly what v45_shadow_engine.load_spreads() consumes)
    - M1         -> append wire rows to data/forward/broker/wire/M1_<SYM>.csv
      (ts = server epoch + server_gmt_offset_s => TRUE UTC epoch, matching the
       exchange-M1 epoch domain the engine and signals_inbox use)

REAL-QUOTE provenance (R102): the shadow engine labels fills priced from these
files BROKER_DEMO_SPREAD / BROKER_DEMO_M1. Rows written before SA3 (Y1 sweep era)
were also REAL broker SYMBOLINFO medians (endpoint 127.0.0.1:15557, on-device MT5).
MODEL_DEFAULT rows stay labeled by the engine and are never R96 sustain evidence.

First poll per symbol backfills the EA-capped 512 M1 bars (~8.5h, MaxM1Bars=512
in ATS_Bridge.mq5 — bounded, disclosed); later polls fetch 5 bars. Older inbox
signals outside the backfill window stay unfilled (NO_FILL_DATA) — honest.

NEVER sends order actions. Only PING (health) / SYMBOLINFO / M1 leave this file
(R1/R106). Forward counters namespace untouched (shadow is uncounted by design).

Exit codes: 0 at least one symbol ok; 3 every symbol failed (bridge down/error);
4 no symbols resolved. The pipeline shadow child runs this BEFORE each engine
run; the engine runs regardless of the poller exit code (R5 fail-open spirit).

Usage:
  v45_sa3_quote_poller.py --once [--symbols A,B] [--root /root/ats]
                          [--backfill N] [--uri 127.0.0.1:15557]
Universe resolution (first non-empty wins): --symbols > $ATS_QUOTE_UNIVERSE >
union(recent signals_inbox symbols, DEFAULT_UNIVERSE).

Framing functions are the committed, device-proven stdlib implementation of
scripts/bridge/zmtp_ro_client.py (phase 2m; same code ats_bridge_rt_test.py uses).
"""
import json
import os
import socket
import struct
import sys
import time

DEFAULT_URI = os.environ.get("ATS_BRIDGE_URI", "127.0.0.1:15557")
DEFAULT_ROOT = "/root/ats"
DEFAULT_UNIVERSE = ["EURUSD", "XAUUSD", "XAGUSD", "GBPUSD", "USDJPY",
                    "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "EURJPY"]
ALLOWED_ACTIONS = ["PING", "SYMBOLINFO", "M1"]
BACKFILL_BARS = 512      # == EA input MaxM1Bars (hard server-side clamp anyway)
STEADY_BARS = 5
RCV_TIMEOUT = 25.0

MORE = 0x01
LONG = 0x02
COMMAND = 0x04


# ---- stdlib ZMTP 3.1 NULL REQ client (device-proven, phase 2m) ---------------
def recv_exact(s, n):
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise OSError("socket closed while reading (got %d/%d)" % (len(buf), n))
        buf += chunk
    return buf


def greeting_send(s):
    g = bytearray(64)
    g[0] = 0xFF
    g[9] = 0x7F
    g[10] = 3
    g[11] = 1
    mech = b"NULL"
    g[12:12 + len(mech)] = mech
    s.sendall(bytes(g))


def greeting_recv(s):
    g = recv_exact(s, 64)
    if g[0] != 0xFF or g[9] != 0x7F:
        raise OSError("bad greeting signature")
    if g[10] != 3:
        raise OSError("unsupported ZMTP major %d" % g[10])
    mech = bytes(g[12:32]).rstrip(b"\x00")
    if mech != b"NULL":
        raise OSError("mechanism %r, expected NULL" % mech)


def send_frame(s, data, more=False, command=False):
    flags = (MORE if more else 0) | (COMMAND if command else 0)
    if len(data) <= 255:
        s.sendall(bytes([flags, len(data)]) + data)
    else:
        s.sendall(bytes([flags | LONG]) + struct.pack(">Q", len(data)) + data)


def read_frame(s):
    first = recv_exact(s, 1)[0]
    more = bool(first & MORE)
    if first & LONG:
        n = struct.unpack(">Q", recv_exact(s, 8))[0]
    else:
        n = recv_exact(s, 1)[0]
    data = recv_exact(s, n) if n else b""
    return more, bool(first & COMMAND), data


def read_command(s):
    first = recv_exact(s, 1)[0]
    if first & LONG:
        n = struct.unpack(">Q", recv_exact(s, 8))[0]
    else:
        n = recv_exact(s, 1)[0]
    body = recv_exact(s, n) if n else b""
    name_len = body[0]
    name = body[1:1 + name_len]
    rest = body[1 + name_len:]
    props = {}
    i = 0
    while i < len(rest):
        pn = rest[i]
        i += 1
        pname = rest[i:i + pn]
        i += pn
        vlen = struct.unpack(">I", rest[i:i + 4])[0]
        i += 4
        props[pname.decode()] = rest[i:i + vlen]
        i += vlen
    return name.decode(), props


def handshake(s):
    greeting_send(s)
    greeting_recv(s)
    st = b"Socket-Type"
    props = bytes([len(st)]) + st + struct.pack(">I", 3) + b"REQ"
    body = bytes([5]) + b"READY" + props
    s.sendall(bytes([COMMAND, len(body)]) + body)
    name, _props = read_command(s)
    if name != "READY":
        raise OSError("expected READY, got %r" % name)


def request(s, payload):
    data = payload.encode() if isinstance(payload, str) else payload
    send_frame(s, b"", more=True)
    send_frame(s, data, more=False)
    frames = []
    while True:
        more, is_cmd, d = read_frame(s)
        if is_cmd:
            continue
        frames.append(d)
        if not more:
            break
    nonempty = [f for f in frames if f]
    return nonempty[-1] if nonempty else b""


# ---- poll core (injectable req_fn for tests) ---------------------------------
def resolve_universe(root, cli_symbols=None):
    if cli_symbols:
        return [s.strip().upper() for s in cli_symbols.split(",") if s.strip()]
    env = os.environ.get("ATS_QUOTE_UNIVERSE", "").strip()
    if env:
        return [s.strip().upper() for s in env.split(",") if s.strip()]
    inbox_syms = []
    inbox = root / "data" / "forward" / "shadow" / "signals_inbox.jsonl"
    if inbox.exists():
        try:
            with open(inbox, errors="replace") as fh:
                lines = fh.readlines()[-2000:]
            for raw in lines:
                try:
                    sym = (json.loads(raw) or {}).get("symbol")
                    if sym:
                        inbox_syms.append(str(sym).upper())
                except ValueError:
                    continue
        except OSError:
            pass
    return sorted(set(inbox_syms) | set(DEFAULT_UNIVERSE))


def _existing_wire_ts(path):
    ts = set()
    if not path.exists():
        return ts
    with open(path) as fh:
        for raw in fh:
            parts = raw.strip().split(",")
            if parts and parts[0]:
                try:
                    ts.add(int(float(parts[0])))
                except ValueError:
                    continue
    return ts


def poll_once(root, symbols, req_fn, backfill=None):
    """One poll cycle over `symbols`. Returns a summary dict. Never raises for
    per-symbol broker errors (tolerated, counted); transport errors count as
    symbol failures too."""
    broker = root / "data" / "forward" / "broker"
    wire_dir = broker / "wire"
    wire_dir.mkdir(parents=True, exist_ok=True)
    snap_path = broker / "broker_spread_snapshots.jsonl"
    summary = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "ok": [], "failed": {}, "snap_rows": 0, "wire_rows": 0,
               "actions": ALLOWED_ACTIONS}
    for sym in symbols:
        try:
            # health gate (cheap): PING once per symbol-cycle is redundant, so we
            # PING only on the first symbol; SYMBOLINFO errors surface transport
            # issues either way.
            if not summary["ok"] and not summary["failed"]:
                pong = json.loads(req_fn({"action": "PING"}).decode())
                if pong.get("status") != "PONG":
                    raise OSError("bridge PING not PONG: %r" % pong.get("status"))
            t0 = time.time()
            si = json.loads(req_fn({"action": "SYMBOLINFO", "symbol": sym}).decode())
            latency_ms = round((time.time() - t0) * 1000.0, 1)
            if si.get("error"):
                summary["failed"][sym] = "SYMBOLINFO error: %s" % str(si.get("message"))[:120]
                continue
            d = si.get("data") or {}
            sp = d.get("spread_median_price")
            if not isinstance(sp, (int, float)) or sp <= 0:
                summary["failed"][sym] = "no positive median spread in reply"
                continue
            row = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "kind": "SYMBOLINFO",
                   "name": sym,
                   "requested": sym,
                   "resolved": d.get("broker_symbol") or sym,
                   "endpoint": DEFAULT_URI,
                   "source": "ATS_Bridge_v45_sa3_R102",
                   "derived": {"mid": d.get("bid", 0.0),
                               "spread_price_units": float(sp),
                               "spread_median_points": d.get("spread_median_points"),
                               "spread_samples_used": d.get("spread_samples_used"),
                               "median_fallback": d.get("median_fallback")},
                   "bid": d.get("bid"), "ask": d.get("ask"),
                   "digits": d.get("digits"), "point": d.get("point"),
                   "spread_current_points": d.get("spread_current_points"),
                   "latency_ms": latency_ms}
            with open(snap_path, "a") as fh:
                fh.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
            summary["snap_rows"] += 1

            want = backfill if backfill is not None else STEADY_BARS
            wire_path = wire_dir / ("M1_%s.csv" % sym)
            if backfill is None and not (wire_path.exists() and wire_path.stat().st_size > 0):
                want = BACKFILL_BARS  # first poll for this symbol: backfill
            m1 = json.loads(req_fn({"action": "M1", "symbol": sym, "count": want}).decode())
            if m1.get("error"):
                summary["failed"][sym] = "M1 error after spread row appended"
                continue
            off = int(m1.get("server_gmt_offset_s") or 0)
            known = _existing_wire_ts(wire_path)
            added = 0
            with open(wire_path, "a") as fh:
                for bar in (m1.get("bars") or []):
                    if not isinstance(bar, (list, tuple)) or len(bar) < 5:
                        continue
                    ts_true = int(bar[0]) + off  # server epoch -> TRUE UTC epoch
                    if ts_true in known:
                        continue
                    known.add(ts_true)
                    fh.write("%d,%.8f,%.8f,%.8f,%.8f,%d\n" % (
                        ts_true, float(bar[1]), float(bar[2]), float(bar[3]),
                        float(bar[4]), int(bar[5]) if len(bar) > 5 else 0))
                    added += 1
            summary["wire_rows"] += added
            summary["ok"].append(sym)
        except (OSError, ValueError, KeyError) as ex:
            summary["failed"][sym] = "%s: %s" % (type(ex).__name__, str(ex)[:140])
    return summary


def main():
    import argparse
    import pathlib
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true", default=True)
    ap.add_argument("--symbols", default=None)
    ap.add_argument("--root", default=DEFAULT_ROOT)
    ap.add_argument("--backfill", type=int, default=None)
    ap.add_argument("--uri", default=DEFAULT_URI)
    args = ap.parse_args(sys.argv[1:])

    root = pathlib.Path(args.root)
    symbols = resolve_universe(root, args.symbols)
    if not symbols:
        print("poll_once: no symbols resolved; exit 4")
        return 4

    host, _, port_s = args.uri.partition(":")
    port = int(port_s or 15557)

    def req_fn(payload):
        s = socket.create_connection((host, port), timeout=RCV_TIMEOUT)
        s.settimeout(RCV_TIMEOUT)
        try:
            handshake(s)
            return request(s, json.dumps(payload))
        finally:
            s.close()

    t0 = time.time()
    summary = poll_once(root, symbols, req_fn, backfill=args.backfill)
    summary["elapsed_s"] = round(time.time() - t0, 2)
    print("poll_once: ok=%d failed=%d snap_rows=%d wire_rows=%d elapsed=%ss"
          % (len(summary["ok"]), len(summary["failed"]), summary["snap_rows"],
             summary["wire_rows"], summary["elapsed_s"]))
    print("universe:", ",".join(symbols))
    if summary["ok"]:
        print("ok_symbols:", ",".join(summary["ok"]))
    for sym, why in sorted(summary["failed"].items()):
        print("FAILED %s: %s" % (sym, why))
    if summary["ok"]:
        return 0
    return 3


if __name__ == "__main__":
    sys.exit(main())
