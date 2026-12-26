#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) TA0 — NEW-DEVICE TAKEOVER PROBE.

Owner word: NEW-DEVICE TAKEOVER (old Railway credit exhausted => dark;
owner NEW Railway ~2026-12-28, FX reopen 2026-12-27T22:00Z).

Probe tool is ENDPOINT-PARAMETERIZED:
  * If the owner has delivered a NEW endpoint, it lives in
    /home/z/my-project/.newendpoint (chmod 600, NEVER committed, NEVER printed)
    with lines:  NEW_SSH_HOST=...  NEW_SSH_PORT=...  NEW_SSH_USER=...
                NEW_SSH_PASSWORD=...  (or NEW_SSH_KEY_PATH=...)
  * If absent => verdict PENDING_OWNER_ENDPOINT (R87/R94: no guessing,
    no scanning; credentials only via owner delivery).

OLD endpoint (v52) is probed for DARK evidence only when NEW is absent.

Distinguishes: dns_fail / tcp_fail / banner_fail / auth_fail / auth_ok(+health).
Secrets never printed; output scrubbed of secret-shaped strings.
Evidence: data/forward/reports/v541_ta0_probe.json
"""
from __future__ import annotations

import json
import pathlib
import re
import socket
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPORTS = ROOT / "data" / "forward" / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)
OUT = REPORTS / "v541_ta0_probe.json"

NEW_EP_FILE = pathlib.Path("/home/z/my-project/.newendpoint")
OLD_HOST, OLD_PORT, OLD_USER = "reseau.proxy.rlwy.net", 59322, "root"

HEALTH_BATCH = r"""
echo "=== MARKER v541_ta0_health v1 ==="
date -u '+DEVICE_UTC %Y-%m-%dT%H:%M:%SZ'
uname -a
cat /etc/os-release 2>/dev/null | head -3
echo "--- /root/ats? ---"
ls /root/ats 2>/dev/null | head -8 || echo "/root/ats MISSING (fresh container)"
echo "--- /root/forward_state? ---"
ls /root/forward_state 2>/dev/null | head -8 || echo "/root/forward_state MISSING"
echo "--- python/zmq ---"
/usr/bin/python3 -V 2>&1
/usr/bin/python3 -c "import zmq,requests,numpy;print('zmq',zmq.__version__)" 2>&1 | head -2
echo "--- mt5 ---"
ls /root/Metatrader/terminal64.exe 2>/dev/null || echo "terminal64.exe MISSING"
echo "--- listeners 15557 ---"
(ss -tln 2>/dev/null || netstat -tln) | grep -E '15557|5900|6080|22 ' || echo "no expected listeners"
echo "=== END ==="
"""

SECRET_PATTERNS = [
    re.compile(r"(ghp|github_pat)_[A-Za-z0-9_]{8,}"),
    re.compile(r"\d{8,10}:AA[A-Za-z0-9_-]{20,}"),
    re.compile(r"(?i)(password|passwd|pass|token|secret)\s*[:=]\s*\S+"),
    re.compile(r"(?i)MT5_PASSWORD.*"),
    re.compile(r"(?i)RAILWAY_SSH_PASSWORD.*"),
    re.compile(r"(?i)DATABASE_URL.*"),
]


def scrub(text: str) -> str:
    out = text
    for pat in SECRET_PATTERNS:
        out = pat.sub("<REDACTED>", out)
    return out


def read_new_endpoint():
    """Read owner-delivered NEW endpoint file if present. Values never returned
    to stdout; only host/port/user are echoed (endpoint metadata, not secrets)."""
    if not NEW_EP_FILE.exists():
        return None
    kv = {}
    for line in NEW_EP_FILE.read_text().splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, _, v = line.partition("=")
            kv[k.strip()] = v.strip()
    if not kv.get("NEW_SSH_HOST"):
        return None
    return {
        "host": kv["NEW_SSH_HOST"],
        "port": int(kv.get("NEW_SSH_PORT", "22")),
        "user": kv.get("NEW_SSH_USER", "root"),
        "password": kv.get("NEW_SSH_PASSWORD", ""),
        "key_path": kv.get("NEW_SSH_KEY_PATH", ""),
    }


def tcp_probe(host: str, port: int, timeout: float = 20.0):
    res = {"host": host, "port": port, "dns": None, "ip": None,
           "tcp_open": False, "banner": None, "err": None}
    try:
        res["ip"] = socket.gethostbyname(host)
        res["dns"] = "ok"
    except Exception as e:
        res["dns"] = f"dns_fail: {type(e).__name__}"
        return res
    try:
        t0 = time.time()
        s = socket.create_connection((host, port), timeout=timeout)
        res["tcp_open"] = True
        res["connect_ms"] = int((time.time() - t0) * 1000)
        s.settimeout(12)
        try:
            banner = s.recv(128)
            res["banner"] = banner[:64].decode("utf-8", "replace").strip()
        except Exception as e:
            res["banner"] = None
            res["banner_err"] = f"{type(e).__name__}"
        s.close()
    except Exception as e:
        res["err"] = f"tcp_fail: {type(e).__name__}: {e}"
    return res


def ssh_auth_probe(host: str, port: int, user: str, password: str, key_path: str):
    import paramiko
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    kwargs = dict(port=port, username=user, timeout=25, banner_timeout=25,
                  auth_timeout=25, allow_agent=False, look_for_keys=False)
    if key_path:
        kwargs["key_filename"] = key_path
    elif password:
        kwargs["password"] = password
    try:
        cli.connect(host, **kwargs)
    except paramiko.AuthenticationException:
        return {"auth": "auth_fail (password rejected)", "health": None}
    except Exception as e:
        return {"auth": f"transport_fail: {type(e).__name__}", "health": None}
    try:
        stdin, stdout, stderr = cli.exec_command("sh -s", timeout=120)
        stdin.write(HEALTH_BATCH)
        stdin.channel.shutdown_write()
        out = stdout.read().decode("utf-8", "replace")
        err = stderr.read().decode("utf-8", "replace")
        rc = stdout.channel.recv_exit_status()
        cli.close()
        return {"auth": "auth_ok", "health_rc": rc,
                "health_out": scrub(out), "health_err": scrub(err)[:500]}
    except Exception as e:
        cli.close()
        return {"auth": "session_fail: " + type(e).__name__, "health": None}


def main():
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    ep = read_new_endpoint()
    report = {
        "tool": "v541_ta0_probe.py",
        "phase": "6A-FULL (v54.1)",
        "mission_item": "TA0",
        "utc": now,
        "new_endpoint_delivered": bool(ep),
        "old_endpoint": None,
        "new_endpoint": None,
        "verdict": None,
        "notes": [],
    }
    if ep:
        report["new_endpoint_meta"] = {"host": ep["host"], "port": ep["port"],
                                       "user": ep["user"]}
        t = tcp_probe(ep["host"], ep["port"])
        report["new_endpoint_tcp"] = {k: v for k, v in t.items()}
        if t["tcp_open"] and t.get("banner"):
            creds = ssh_auth_probe(ep["host"], ep["port"], ep["user"],
                                   ep["password"], ep["key_path"])
            report["new_endpoint_auth"] = {k: v for k, v in creds.items()
                                           if k != "health_out"}
            report["health_out"] = scrub(creds.get("health_out") or "")
            report["verdict"] = ("AUTH_OK_HEALTH" if creds["auth"] == "auth_ok"
                                 else creds["auth"])
        elif t["tcp_open"]:
            report["verdict"] = "TCP_OPEN_NO_SSH_BANNER"
        else:
            report["verdict"] = t["err"] or t["dns"]
        report["notes"].append(
            "TA0 runs AFTER owner endpoint delivery per mission; "
            "TA1-TA4 device-side items gated on this verdict.")
    else:
        t = tcp_probe(OLD_HOST, OLD_PORT)
        report["old_endpoint"] = {k: v for k, v in t.items()
                                  if k not in ("banner",)}
        if t.get("banner_err"):
            report["old_endpoint"]["banner"] = f"NO_BANNER ({t['banner_err']})"
        else:
            report["old_endpoint"]["banner"] = t.get("banner")
        if t["tcp_open"] and t.get("banner"):
            report["verdict"] = "OLD_ENDPOINT_SSH_BANNER_PRESENT (unexpected; credit exhausted per owner)"
        elif t["tcp_open"]:
            report["verdict"] = "OLD_DARK: TCP edge open, NO SSH banner (container not serving sshd)"
        else:
            report["verdict"] = f"OLD_DARK: {t['err'] or t['dns']}"
        report["notes"].append(
            "PENDING_OWNER_ENDPOINT: v54.1 config carries placeholders "
            "<NEW_HOST>/<NEW_PORT>/<NEW_VNC_HOST>; per R87/R94 no credential "
            "guessing; takeover tooling staged and parameterized; deliver "
            ".newendpoint (600) or paste host/port+password to activate TA1-TB4.")
    OUT.write_text(json.dumps(report, indent=2))
    print(json.dumps({k: v for k, v in report.items()
                      if k not in ("health_out",)}, indent=2)[:2400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
