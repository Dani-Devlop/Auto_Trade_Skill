#!/usr/bin/env python3
"""PHASE 2M: ZMTP greeting probe. Send client ZMTP 3.1 greeting, see if a ZMTP peer answers on the public port.
This is the handshake-half of B4 (no messages sent, no actions requested). Read-only. Verbatim output."""
import socket
import sys
import time

HOST = "tramway.proxy.rlwy.net"


def greeting():
    g = bytearray(64)
    g[0] = 0xFF
    g[9] = 0x7F
    g[10] = 3
    g[11] = 1
    g[12:16] = b"NULL"
    return bytes(g)


def recv_exact(s, n, timeout=8.0):
    s.settimeout(timeout)
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            return buf, "CLOSED_AFTER_%d" % len(buf)
        buf += chunk
    return buf, "OK"


def probe(port):
    t0 = time.time()
    try:
        s = socket.create_connection((HOST, port), timeout=8.0)
    except Exception as e:
        print("port %d: CONNECT_FAIL %s: %s" % (port, type(e).__name__, e))
        return
    try:
        s.sendall(greeting())
        data, state = recv_exact(s, 64)
        ms = int((time.time() - t0) * 1000)
        if state == "OK":
            sig_ok = data[0] == 0xFF and data[9] == 0x7F
            print("port %d: ZMTP_GREETING_RECEIVED ms=%d sig_ok=%s ver=%d.%d mech=%r"
                  % (port, ms, sig_ok, data[10], data[11], bytes(data[12:32]).rstrip(b"\x00")))
        else:
            print("port %d: NO_ZMTP_PEER (%s, %d bytes, ms=%d)" % (port, state, len(data), ms))
    except Exception as e:
        print("port %d: PROBE_ERROR %s: %s" % (port, type(e).__name__, e))
    finally:
        s.close()


if __name__ == "__main__":
    for p in [int(x) for x in (sys.argv[1:] or ["15557"])]:
        probe(p)
    print("PROBE_TS_UTC:", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
