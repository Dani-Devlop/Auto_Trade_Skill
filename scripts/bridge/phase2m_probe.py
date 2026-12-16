#!/usr/bin/env python3
"""PHASE 2M recon: probe SSH + public ZMQ ports on Railway container. Read-only, prints verbatim results."""
import socket
import time
import json

HOST = "tramway.proxy.rlwy.net"
PORTS = [53142, 15555, 15556, 15557, 15558]


def probe_tcp(host, port, timeout=6.0, read_banner=False):
    t0 = time.time()
    try:
        s = socket.create_connection((host, port), timeout=timeout)
    except Exception as e:
        return {"port": port, "state": "CLOSED", "error": "%s: %s" % (type(e).__name__, e),
                "elapsed_ms": int((time.time() - t0) * 1000)}
    out = {"port": port, "state": "OPEN", "elapsed_ms": int((time.time() - t0) * 1000)}
    if read_banner:
        s.settimeout(5.0)
        try:
            banner = s.recv(64)
            out["banner"] = banner.decode(errors="replace").strip()
        except Exception as e:
            out["banner_error"] = "%s: %s" % (type(e).__name__, e)
    s.close()
    return out


def main():
    results = [probe_tcp(HOST, p, read_banner=(p == 53142)) for p in PORTS]
    for r in results:
        print(json.dumps(r))
    print("PROBE_TS_UTC:", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))


if __name__ == "__main__":
    main()
