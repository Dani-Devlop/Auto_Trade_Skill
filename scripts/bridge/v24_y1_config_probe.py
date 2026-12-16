#!/usr/bin/env python3
"""v24 Y1 CONFIG PROBE (bounded single attempt, read-only, no orders).

Purpose: SYMBOLINFO returned bid=0/ask=0/spread=0 for XAUUSD/XAGUSD/CHFJPY
(quotes only flow for Market-Watch-subscribed symbols; EURUSD was live).
BRIDGE_NOTES documents `CONFIG` — registers {symbol, chartTF} subscription.
This probe sends CONFIG for the 3 zero-quote symbols, drains the documented
streaming frames ({"status":"CONNECTED",...}) that interleave on the REP
socket, then re-reads SYMBOLINFO. Result appended to the same snapshots
JSONL. R1: CONFIG is a subscription registration, NOT an order action.
"""
import json
import socket
import struct
import time

URI = ("127.0.0.1", 15557)
OUT = "/root/src/broker_spread_snapshots.jsonl"
RCV_TIMEOUT = 20.0
SYMS = ["XAUUSD", "XAGUSD", "CHFJPY"]
SWEEP_ID = "v24-cycle1-config-" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())

MORE, LONG, COMMAND = 0x01, 0x02, 0x04


def recv_exact(s, n):
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise SystemExit("socket closed while reading (got %d/%d)" % (len(buf), n))
        buf += chunk
    return buf


def read_frame(s):
    first = recv_exact(s, 1)[0]
    more = bool(first & MORE)
    if first & LONG:
        n = struct.unpack(">Q", recv_exact(s, 8))[0]
    else:
        n = recv_exact(s, 1)[0]
    return more, bool(first & COMMAND), (recv_exact(s, n) if n else b"")


def greeting_send(s):
    g = bytearray(64)
    g[0] = 0xFF
    g[9] = 0x7F
    g[10] = 3
    g[11] = 1
    g[12:12 + 4] = b"NULL"
    s.sendall(bytes(g))


def handshake(s):
    greeting_send(s)
    g = recv_exact(s, 64)
    if g[0] != 0xFF or g[9] != 0x7F:
        raise SystemExit("bad greeting signature")
    props = b""
    st = b"Socket-Type"
    props += bytes([len(st)]) + st + struct.pack(">I", 3) + b"REQ"
    body = bytes([5]) + b"READY" + props
    s.sendall(bytes([COMMAND, len(body)]) + body)
    # READY ack: read one command frame
    while True:
        more, is_cmd, d = read_frame(s)
        if is_cmd:
            break


def send_frame(s, data, more=False, command=False):
    flags = (MORE if more else 0) | (COMMAND if command else 0)
    if len(data) <= 255:
        s.sendall(bytes([flags, len(data)]) + data)
    else:
        s.sendall(bytes([flags | LONG]) + struct.pack(">Q", len(data)) + data)


def parse(d):
    try:
        o = json.loads(d.decode())
        return o.get("data", o) if isinstance(o, dict) and "data" in o else o
    except Exception as e:
        return {"parse_error": str(e), "raw_head": d.decode(errors="replace")[:200]}


def read_data_frames(s, max_frames=12, drain_wait=0.4):
    """Read data (non-command) frame-groups until a REP-looking JSON arrives.
    Stream frames ({"status":...}) are drained, counted and returned separately."""
    streams, reply = [], None
    for _ in range(max_frames):
        more, is_cmd, d = read_frame(s)
        if is_cmd:
            continue
        frames = [d]
        while more:
            more, is_cmd2, d2 = read_frame(s)
            if not is_cmd2:
                frames.append(d2)
        blob = b"".join(f for f in frames if f)
        if not blob:
            continue
        o = parse(blob)
        if isinstance(o, dict) and "status" in o and "error" not in o:
            streams.append(o)
            time.sleep(drain_wait)
            continue
        reply = o
        break
    return reply, streams


def request(s, payload):
    send_frame(s, b"", more=True)
    send_frame(s, payload.encode(), more=False)
    reply, streams = read_data_frames(s)
    return reply, streams


def main():
    now = time.time()
    utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))
    recs = []
    s = socket.create_connection(URI, timeout=RCV_TIMEOUT)
    s.settimeout(RCV_TIMEOUT)
    handshake(s)
    print("handshake OK")
    for sym in SYMS:
        reply, streams = request(s, json.dumps({"action": "CONFIG", "symbol": sym, "chartTF": "M1"}))
        print("CONFIG %-8s reply=%s streams_drained=%d" % (sym, json.dumps(reply)[:220], len(streams)))
        recs.append({"sweep_id": SWEEP_ID, "utc": utc, "kind": "CONFIG_PROBE",
                     "endpoint": "%s:%d" % URI, "requested": sym,
                     "reply_head": json.dumps(reply)[:500] if reply else None,
                     "streams_drained": len(streams)})
        time.sleep(1.0)
    time.sleep(2.0)
    for sym in SYMS:
        reply, streams = request(s, json.dumps({"action": "SYMBOLINFO", "symbol": sym}))
        rec = {"sweep_id": SWEEP_ID, "utc": utc, "kind": "SYMBOLINFO_AFTER_CONFIG",
               "endpoint": "%s:%d" % URI, "requested": sym,
               "streams_drained": len(streams)}
        if isinstance(reply, dict) and reply.get("error") is False:
            for k in ("bid", "ask", "spread", "point", "digits", "swap_long", "swap_short"):
                if k in reply:
                    rec[k] = reply[k]
            print("AFTER-CONFIG %-8s bid=%s ask=%s spread=%s streams=%d"
                  % (sym, reply.get("bid"), reply.get("ask"), reply.get("spread"), len(streams)))
        else:
            rec["error"] = json.dumps(reply)[:400] if reply else "no-reply"
            print("AFTER-CONFIG %-8s ERROR: %s" % (sym, rec["error"]))
        recs.append(rec)
    s.close()
    with open(OUT, "a") as f:
        for r in recs:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    print("APPENDED %d records -> %s" % (len(recs), OUT))


if __name__ == "__main__":
    main()
