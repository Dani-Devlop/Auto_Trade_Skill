#!/usr/bin/env python3
"""Pure-stdlib ZMTP 3.1 (NULL security) REQ client for ejtraderMT EA read-only test.
R1 HARD RULE: sends ONLY ACCOUNT, BALANCE, LISTSYMBOLS, SYMBOLINFO. NEVER TRADE/orders.
Usage: zmtp_ro_client.py [host:port] [out_path]
Defaults: 127.0.0.1:15557 /root/src/zmq_test_result.json"""
import json
import socket
import struct
import sys

_arg1 = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1:15557"
_h, _, _p = _arg1.partition(":")
URI = (_h or "127.0.0.1", int(_p or 15557))
RCV_TIMEOUT = 20.0
OUT_PATH = sys.argv[2] if len(sys.argv) > 2 else "/root/src/zmq_test_result.json"

# ZMTP constants
MORE = 0x01
LONG = 0x02
COMMAND = 0x04


def greeting_send(s):
    g = bytearray(64)
    g[0] = 0xFF
    # bytes 1..8 = 0x00
    g[9] = 0x7F
    g[10] = 3  # major
    g[11] = 1  # minor
    mech = b"NULL"
    g[12:12 + len(mech)] = mech  # 20 bytes mechanism, rest zero
    g[32] = 0  # as-server = 0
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


def recv_exact(s, n):
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise SystemExit("socket closed while reading (got %d/%d)" % (len(buf), n))
        buf += chunk
    return buf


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
    # first frame flags byte says COMMAND; read size then body
    more, is_cmd, size_len = None, None, None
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
    # send READY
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
    """REQ lockstep: send [delimiter, data], receive [delimiter, data]."""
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
    # REP: first frame is empty delimiter, last is data
    nonempty = [f for f in frames if f]
    return nonempty[-1] if nonempty else b""


def main():
    s = socket.create_connection(URI, timeout=RCV_TIMEOUT)
    s.settimeout(RCV_TIMEOUT)
    props = handshake(s)
    print("handshake OK; peer props:", {k: v.decode(errors="replace") for k, v in props.items()})
    out = {}

    def ask(name, msg):
        try:
            raw = request(s, json.dumps(msg))
            entry = {"raw_head": raw.decode(errors="replace")[:4000], "raw_len": len(raw)}
            try:
                entry["parsed"] = json.loads(raw.decode())
            except Exception as pe:
                entry["parse_error"] = str(pe)
            print("== %s == ok raw_len=%d" % (name, entry["raw_len"]))
        except Exception as ex:
            entry = {"error": "%s: %s" % (type(ex).__name__, ex)}
            print("== %s == ERROR %s" % (name, entry["error"]))
        out[name] = entry

    ask("ACCOUNT", {"action": "ACCOUNT"})
    ask("BALANCE", {"action": "BALANCE"})
    ask("LISTSYMBOLS", {"action": "LISTSYMBOLS"})
    ask("SYMBOLINFO", {"action": "SYMBOLINFO", "symbol": "EURUSD"})
    s.close()
    print("TARGET: %s:%d" % URI)

    json.dump(out, open(OUT_PATH, "w"), indent=2)
    print("saved", OUT_PATH)

    acc = out.get("ACCOUNT", {}).get("parsed")
    if isinstance(acc, dict) and "data" in acc:
        acc = acc["data"]
    print("--- ACCOUNT:", json.dumps(acc, indent=1)[:1200])
    bal = out.get("BALANCE", {}).get("parsed")
    if isinstance(bal, dict) and "data" in bal:
        bal = bal["data"]
    print("--- BALANCE:", json.dumps(bal)[:300])
    si = out.get("SYMBOLINFO", {}).get("parsed")
    if isinstance(si, dict) and "data" in si:
        si = si["data"]
    print("--- SYMBOLINFO:", json.dumps(si)[:600])
    ls = out.get("LISTSYMBOLS", {}).get("parsed")
    if isinstance(ls, dict):
        ls = ls.get("data", ls)
    print("--- LISTSYMBOLS count:", len(ls) if isinstance(ls, list) else "?")

    print("ASSERTIONS:")
    server = (acc or {}).get("server", "")
    balance = (acc or {}).get("balance")
    print("  server == MetaQuotes-Demo:", "PASS" if server == "MetaQuotes-Demo" else "FAIL (%s)" % server)
    print("  balance == 3000          :", "PASS" if balance == 3000 else "DIFFERENT (%s)" % balance)
    print("  demo account             :", "PASS" if "demo" in server.lower() else "CHECK")
    print("  trading_allowed:", (acc or {}).get("trading_allowed"), "| bot_trading:", (acc or {}).get("bot_trading"))
    print("  NOTE: leverage/hedging NOT exposed by ejtraderMT v3.04 ACCOUNT reply (BRIDGE_NOTES s3);")
    print("        hedging was server-confirmed from v20 login journal (hedging mode); leverage GUI-only.")


if __name__ == "__main__":
    main()
