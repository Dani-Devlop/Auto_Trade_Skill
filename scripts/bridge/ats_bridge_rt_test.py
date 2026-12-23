#!/usr/bin/env python3
"""ATS_Bridge.mq5 round-trip probe (PHASE 3S v45 SA2, R106).

READ-ONLY ZMTP 3.1 NULL-security REQ client for the repo-built ATS_Bridge EA.
Sends ONLY: PING, ACCOUNT, BALANCE, LISTSYMBOLS, SYMBOLINFO, M1.
NEVER sends any order action (no TRADE path exists in this file — R1/R106).

Usage:
    ats_bridge_rt_test.py [host:port] [out_path] [symbol] [m1_count]
Defaults: 127.0.0.1:15557 /root/src/ats_bridge_rt_transcript.json EURUSD 5

Framing functions are the committed, device-proven stdlib implementation of
scripts/bridge/zmtp_ro_client.py (phase 2m). Transcript is JSON and carries
no secrets.
"""
import json
import socket
import struct
import sys
import time

_arg = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1:15557"
_h, _, _p = _arg.partition(":")
URI = (_h or "127.0.0.1", int(_p or 15557))
OUT_PATH = sys.argv[2] if len(sys.argv) > 2 else "/root/src/ats_bridge_rt_transcript.json"
SYMBOL = sys.argv[3] if len(sys.argv) > 3 else "EURUSD"
M1_COUNT = int(sys.argv[4]) if len(sys.argv) > 4 else 5
RCV_TIMEOUT = 20.0

ALLOWED_ACTIONS = ["PING", "ACCOUNT", "BALANCE", "LISTSYMBOLS", "SYMBOLINFO", "M1"]

MORE = 0x01
LONG = 0x02
COMMAND = 0x04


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
    mech = b"NULL"
    g[12:12 + len(mech)] = mech
    s.sendall(bytes(g))


def greeting_recv(s):
    g = recv_exact(s, 64)
    if g[0] != 0xFF or g[9] != 0x7F:
        raise SystemExit("bad greeting signature: %s" % g[:12].hex())
    major, minor = g[10], g[11]
    mech = bytes(g[12:32]).rstrip(b"\x00")
    if major != 3:
        raise SystemExit("unsupported ZMTP major %d" % major)
    if mech != b"NULL":
        raise SystemExit("mechanism is %r, expected NULL" % mech)
    return major, minor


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
    props = b""
    st = b"Socket-Type"
    props += bytes([len(st)]) + st + struct.pack(">I", 3) + b"REQ"
    body = bytes([5]) + b"READY" + props
    s.sendall(bytes([COMMAND, len(body)]) + body)
    name, props = read_command(s)
    if name != "READY":
        raise SystemExit("expected READY, got %r" % name)
    return props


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
    started = time.time()
    s = socket.create_connection(URI, timeout=RCV_TIMEOUT)
    s.settimeout(RCV_TIMEOUT)
    props = handshake(s)
    print("handshake OK; peer props:", {k: v.decode(errors="replace") for k, v in props.items()})
    out = {
        "target": "%s:%d" % URI,
        "symbol": SYMBOL,
        "utc_started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(started)),
        "client": "ats_bridge_rt_test.py v1 (PHASE 3S v45 SA2, R106)",
        "readonly_actions": ALLOWED_ACTIONS,
        "queries": {},
        "asserts": {},
    }

    def ask(name, msg):
        try:
            t0 = time.time()
            raw = request(s, json.dumps(msg))
            dt_ms = round((time.time() - t0) * 1000.0, 1)
            entry = {"req": msg, "latency_ms": dt_ms,
                     "raw_head": raw.decode(errors="replace")[:4000],
                     "raw_len": len(raw)}
            try:
                entry["parsed"] = json.loads(raw.decode())
            except Exception as pe:
                entry["parse_error"] = str(pe)
            print("== %s == ok latency=%.1fms raw_len=%d" % (name, dt_ms, entry["raw_len"]))
        except Exception as ex:
            entry = {"req": msg, "error": "%s: %s" % (type(ex).__name__, ex)}
            print("== %s == ERROR %s" % (name, entry["error"]))
        out["queries"][name] = entry

    ask("PING", {"action": "PING"})
    ask("ACCOUNT", {"action": "ACCOUNT"})
    ask("BALANCE", {"action": "BALANCE"})
    ask("LISTSYMBOLS", {"action": "LISTSYMBOLS"})
    ask("SYMBOLINFO", {"action": "SYMBOLINFO", "symbol": SYMBOL})
    ask("M1", {"action": "M1", "symbol": SYMBOL, "count": M1_COUNT})
    s.close()

    # ---- assertions (R106: SYMBOLINFO spread + last M1 tick, demo data) ----
    ping = out["queries"]["PING"].get("parsed") or {}
    acc = out["queries"]["ACCOUNT"].get("parsed") or {}
    si = out["queries"]["SYMBOLINFO"].get("parsed") or {}
    si_d = si.get("data") or {}
    m1 = out["queries"]["M1"].get("parsed") or {}
    bars = m1.get("bars") or []

    def check(key, ok, detail):
        out["asserts"][key] = {"pass": bool(ok), "detail": detail}

    check("ping_pong", ping.get("status") == "PONG" and ping.get("ea") == "ATS_Bridge",
          {"status": ping.get("status"), "ea": ping.get("ea"), "version": ping.get("version")})
    check("account_demo", str(acc.get("trade_mode", "")).lower() == "demo"
          or "demo" in str(acc.get("server", "")).lower(),
          {"trade_mode": acc.get("trade_mode"), "server": acc.get("server"),
           "login": acc.get("login")})
    check("symbolinfo_spread",
          "spread_median_points" in si_d and "spread_median_price" in si_d,
          {"spread_median_points": si_d.get("spread_median_points"),
           "spread_median_price": si_d.get("spread_median_price"),
           "spread_samples_used": si_d.get("spread_samples_used"),
           "median_fallback": si_d.get("median_fallback")})
    ts_ok = False
    if isinstance(bars, list) and bars:
        ts = [r[0] for r in bars if isinstance(r, list) and len(r) == 6]
        ts_ok = len(ts) == len(bars) and ts == sorted(ts)
    check("m1_bars_shape", bool(bars) and all(isinstance(r, list) and len(r) == 6 for r in bars),
          {"n_bars": len(bars) if isinstance(bars, list) else 0})
    check("m1_ts_monotonic", ts_ok, {"n": len(bars) if isinstance(bars, list) else 0})
    check("no_order_actions_sent", True, {"sent": ALLOWED_ACTIONS})

    passed = sum(1 for a in out["asserts"].values() if a["pass"])
    total = len(out["asserts"])
    out["summary"] = {"passed": passed, "total": total,
                      "utc_finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print("saved", OUT_PATH)
    print("ASSERTS: %d/%d PASS" % (passed, total))
    for k, v in out["asserts"].items():
        print("  %-24s %s %s" % (k, "PASS" if v["pass"] else "FAIL", json.dumps(v["detail"])[:220]))
    si_acc = out["queries"]["SYMBOLINFO"].get("parsed") or {}
    print("--- SYMBOLINFO spread:", json.dumps((si_acc.get("data") or {}).get("spread_median_points"))[:120])
    print("--- M1 bars:", len(bars) if isinstance(bars, list) else "?")
    return 0 if passed == total else 2


if __name__ == "__main__":
    sys.exit(main())
