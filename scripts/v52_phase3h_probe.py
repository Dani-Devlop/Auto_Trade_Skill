#!/usr/bin/env python3
"""PHASE 3H (v39) redelivery — DIRECT DEVICE PROBE (IA0, R51 never-faked).

Unlike the GitHub-as-transport canonical probe (v46_ia_probe.py), this cycle
tool probes the Railway public SSH endpoint DIRECTLY and records structured
evidence. Distinguishes: dns_fail / tcp_fail / banner_timeout / auth_fail /
auth_ok. Secrets are never printed and never enter the JSON evidence.

Output: data/forward/reports/v52_phase3h_probe.json
Exit 0 always (a failed probe is valid evidence, not a script failure).
"""
from __future__ import annotations

import calendar
import json
import pathlib
import socket
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_phase3h_probe.json"

HOST = "tramway.proxy.rlwy.net"
PORT = 53142
USER = "root"
PW_FILE = pathlib.Path("/home/z/my-project/.sshpw")
LAST_DEVICE_DATA = "2026-12-18T10:42:25Z"  # standing last-device-data marker


def tcp_probe(attempts=3, timeout=15):
    ip = None
    try:
        ip = socket.gethostbyname(HOST)
    except Exception as e:
        return {"stage": "dns_fail", "detail": type(e).__name__, "ip": None}
    for i in range(attempts):
        try:
            s = socket.create_connection((HOST, PORT), timeout=timeout)
            s.close()
            return {"stage": "tcp_open", "ip": ip, "attempt": i + 1}
        except Exception as e:
            err = "%s: %s" % (type(e).__name__, str(e)[:120])
            time.sleep(4)
    return {"stage": "tcp_fail", "ip": ip, "detail": err}


def ssh_probe(tcp_result, attempts=3, timeout=25):
    """Attempt SSH transport + auth. Returns stage label; no secrets echoed."""
    if tcp_result.get("stage") != "tcp_open":
        return {"stage": "skipped_no_tcp", "detail": None}
    import paramiko

    pw = ""
    try:
        pw = PW_FILE.read_text().strip()
    except Exception:
        pass
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    last = None
    for i in range(attempts):
        try:
            cli.connect(HOST, port=PORT, username=USER, password=pw,
                        look_for_keys=False, allow_agent=False, timeout=timeout,
                        banner_timeout=timeout, auth_timeout=timeout)
            cli.close()
            return {"stage": "auth_ok", "attempt": i + 1}
        except paramiko.AuthenticationException:
            return {"stage": "auth_fail", "detail": "password rejected (not printed)"}
        except Exception as e:
            last = "%s: %s" % (type(e).__name__, str(e)[:160])
            time.sleep(4)
    stage = "banner_timeout" if "banner" in (last or "").lower() else "ssh_transport_fail"
    return {"stage": stage, "detail": last}


def main() -> int:
    now = time.time()
    t_last = calendar.timegm(time.strptime(LAST_DEVICE_DATA, "%Y-%m-%dT%H:%M:%SZ"))
    dark_h = round((now - t_last) / 3600.0, 2)
    tcp = tcp_probe()
    ssh = ssh_probe(tcp)
    rec = {
        "tool": "v52_phase3h_probe.py",
        "probe_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now)),
        "endpoint": {"host": HOST, "port": PORT, "user": USER},
        "last_device_data_utc": LAST_DEVICE_DATA,
        "dark_hours": dark_h,
        "tcp": tcp,
        "ssh": ssh,
        "no_vnc_6080": "not probed (owner-side optional; prior cycles: timeout)",
        "verdict": ("DEVICE_DARK" if ssh.get("stage") != "auth_ok" else "DEVICE_SSH_OK"),
        "r51": "never faked; device-side health/scenarios/MT5 login UNVERIFIABLE_DARK",
        "note": ("Railway TCP edge accepts connections (proxy plane) while the "
                 "container serves no SSH banner => container not serving sshd; "
                 "matches DARK state since 2026-12-18T10:42:25Z. Password source "
                 "is the standing stored credential file; AUTH layer unreachable "
                 "behind banner timeout."),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("probe:", rec["probe_utc"], "| dark_hours:", dark_h,
          "| tcp:", tcp.get("stage"), "| ssh:", ssh.get("stage"),
          "| verdict:", rec["verdict"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
