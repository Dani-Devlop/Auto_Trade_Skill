#!/usr/bin/env python3
"""v24 Y1 BROKER SPREAD SWEEP (read-only, on-device).

R1 HARD RULE: sends ONLY ACCOUNT + SYMBOLINFO (+ bounded alias probes when a
primary symbol is missing). NEVER TRADE / no order action strings exist here.

Appends one JSONL record per symbol per sweep to
/root/src/broker_spread_snapshots.jsonl (append-only across cycles/sessions).

No secrets: ACCOUNT reply is reduced to {server, currency} + demo assertion;
login/name/email/tokens are NEVER written or printed.
"""
import json
import socket
import struct
import sys
import time

URI = ("127.0.0.1", 15557)
OUT = "/root/src/broker_spread_snapshots.jsonl"
RCV_TIMEOUT = 20.0
PRIMARY = ["EURUSD", "XAUUSD", "XAGUSD", "CHFJPY"]
ALIASES = {  # bounded broker-equiv probes ONLY if primary SYMBOLINFO errors
    "XAUUSD": ["GOLD", "XAUUSD.a", "XAUUSD.m", "XAUUSD.r"],
    "XAGUSD": ["SILVER", "XAGUSD.a", "XAGUSD.m", "XAGUSD.r"],
    "CHFJPY": ["CHFJPY.a", "CHFJPY.m", "CHFJPY.r"],
    "EURUSD": ["EURUSD.a", "EURUSD.m", "EURUSD.r"],
}
SWEEP_ID = "v24-cycle1-" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())

MORE, LONG, COMMAND = 0x01, 0x02, 0x04


def recv_exact(s, n):
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise SystemExit("socket closed while reading (got %d/%d)" % (len(buf), n))
        buf += chunk
    return buf


def greeting_send(s):
    g = bytearray(64)
    g[0] = 0xFF
    g[9] = 0x7F
    g[10] = 3
    g[11] = 1
    g[12:12 + 4] = b"NULL"
    s.sendall(bytes(g))


def greeting_recv(s):
    g = recv_exact(s, 64)
    if g[0] != 0xFF or g[9] != 0x7F:
        raise SystemExit("bad greeting signature")
    major = g[10]
    mech = bytes(g[12:32]).rstrip(b"\x00")
    if major != 3 or mech != b"NULL":
        raise SystemExit("unsupported greeting major=%d mech=%r" % (major, mech))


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
    return name.decode(errors="replace"), props


def handshake(s):
    greeting_send(s)
    greeting_recv(s)
    # READY command with identity/socket-type properties
    # ZMTP property = [key_len(1)][key][value_len(4 BE)][value]  (proven format)
    props = b""
    st = b"Socket-Type"
    props += bytes([len(st)]) + st + struct.pack(">I", 3) + b"REQ"
    body = bytes([5]) + b"READY" + props
    s.sendall(bytes([COMMAND, len(body)]) + body)
    name, _ = read_command(s)
    if name != "READY":
        raise SystemExit("expected READY, got %r" % name)


def send_frame(s, data, more=False, command=False):
    flags = (MORE if more else 0) | (COMMAND if command else 0)
    if len(data) <= 255:
        s.sendall(bytes([flags, len(data)]) + data)
    else:
        s.sendall(bytes([flags | LONG]) + struct.pack(">Q", len(data)) + data)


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


def parse(raw):
    try:
        o = json.loads(raw.decode())
        return o.get("data", o) if isinstance(o, dict) and "data" in o else o
    except Exception as e:
        return {"parse_error": str(e), "raw_head": raw.decode(errors="replace")[:300]}


def session_tag(ts):
    h = time.gmtime(ts).tm_hour
    if 0 <= h < 8:
        return "asia"
    if 8 <= h < 13:
        return "london"
    if 13 <= h < 17:
        return "london_ny_overlap"
    if 17 <= h < 21:
        return "ny"
    return "late_ny"


def ask(s, msg):
    t0 = time.time()
    raw = request(s, json.dumps(msg))
    return parse(raw), round((time.time() - t0) * 1000.0, 1)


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


def main():
    now = time.time()
    utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))
    recs = []
    s = socket.create_connection(URI, timeout=RCV_TIMEOUT)
    s.settimeout(RCV_TIMEOUT)
    handshake(s)
    print("handshake OK -> %s:%d" % URI)

    # ACCOUNT (context only; PII-safe projection)
    acc, acc_ms = ask(s, {"action": "ACCOUNT"})
    # EA v3.04 replies are FLAT dicts: success => error:false (never error key absent)
    if isinstance(acc, dict) and acc.get("error") is False:
        server = acc.get("server", "")
        recs.append({
            "sweep_id": SWEEP_ID, "utc": utc, "kind": "ACCOUNT_CONTEXT",
            "endpoint": "%s:%d" % URI, "session": session_tag(now),
            "server": server, "currency": acc.get("currency", ""),
            "demo_assert": "demo" in server.lower(), "latency_ms": acc_ms,
        })
        print("ACCOUNT server=%s currency=%s demo_assert=%s balance=%s latency=%sms"
              % (server, acc.get("currency", ""), "demo" in server.lower(),
                 acc.get("balance"), acc_ms))
    else:
        print("ACCOUNT ERROR (verbatim):", json.dumps(acc)[:400])
        recs.append({"sweep_id": SWEEP_ID, "utc": utc, "kind": "ACCOUNT_ERROR",
                     "endpoint": "%s:%d" % URI, "session": session_tag(now),
                     "error": json.dumps(acc)[:500]})

    resolved = {}
    for sym in PRIMARY:
        info, ms = ask(s, {"action": "SYMBOLINFO", "symbol": sym})
        used = sym
        if isinstance(info, dict) and info.get("error"):
            aliased = None
            for alias in ALIASES.get(sym, []):
                ai, ams = ask(s, {"action": "SYMBOLINFO", "symbol": alias})
                if isinstance(ai, dict) and not ai.get("error"):
                    aliased = (alias, ai, ams)
                    break
            if aliased is None:
                print("SYMBOLINFO %s MISSING (no alias in bounded set)" % sym)
                recs.append({"sweep_id": SWEEP_ID, "utc": utc, "kind": "SYMBOLINFO_MISSING",
                             "endpoint": "%s:%d" % URI, "session": session_tag(now),
                             "requested": sym, "aliases_tried": ALIASES.get(sym, [])})
                continue
            used, info, ms = aliased
        resolved[sym] = used
        if isinstance(info, dict) and not info.get("error"):
            rec = {"sweep_id": SWEEP_ID, "utc": utc, "kind": "SYMBOLINFO",
                   "endpoint": "%s:%d" % URI, "session": session_tag(now),
                   "requested": sym, "resolved": used, "latency_ms": ms}
            for k in ("name", "bid", "ask", "last", "spread", "point", "digits",
                      "spread_float", "swap_mode", "swap_long", "swap_short",
                      "trade_tick_value", "trade_contract_size", "volume_min",
                      "trade_mode", "trade_calc_mode", "trade_stops_level"):
                if k in info:
                    rec[k] = info[k]
            rec["derived"] = {
                "spread_price_units": (info.get("spread") * info.get("point")) if isinstance(info.get("spread"), (int, float)) and isinstance(info.get("point"), (int, float)) else None,
                "mid": ((info.get("bid") + info.get("ask")) / 2.0) if isinstance(info.get("bid"), (int, float)) and isinstance(info.get("ask"), (int, float)) else None,
            }
            recs.append(rec)
            print("%-10s -> %-10s spread=%-5s pts  bid=%s ask=%s  swap L/S=%s/%s  tickv=%s  lat=%sms"
                  % (sym, used, info.get("spread"), info.get("bid"), info.get("ask"),
                     info.get("swap_long"), info.get("swap_short"),
                     info.get("trade_tick_value"), ms))
        else:
            print("SYMBOLINFO %s ERROR (verbatim): %s" % (sym, json.dumps(info)[:400]))
            recs.append({"sweep_id": SWEEP_ID, "utc": utc, "kind": "SYMBOLINFO_ERROR",
                         "endpoint": "%s:%d" % URI, "session": session_tag(now),
                         "requested": sym, "error": json.dumps(info)[:500]})
    s.close()

    with open(OUT, "a") as f:
        for r in recs:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    print("APPENDED %d record(s) -> %s" % (len(recs), OUT))
    n_sym = sum(1 for r in recs if r.get("kind") == "SYMBOLINFO")
    print("SWEEP SUMMARY: symbols_ok=%d/%d session=%s sweep_id=%s"
          % (n_sym, len(PRIMARY), session_tag(now), SWEEP_ID))


if __name__ == "__main__":
    main()
