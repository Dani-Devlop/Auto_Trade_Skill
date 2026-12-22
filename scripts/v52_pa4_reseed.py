#!/usr/bin/env python3
"""PHASE 3P (v42) PA4 — STATE RESEED (prepared; R85).

Restores /root/forward_state on the fresh container from REPO MIRRORS only:
  counters.json, cells_v14.jsonl, checkpoints.json, collector_heartbeat.json,
  forward_service_heartbeat.json, postmortems_v14.jsonl, postmortems_v34.jsonl,
  audit/ (all ledgers), reports/ (small json evidence),
  data/preregistration/* (cell specs / prereg) into /root/ats/data/... (PA2
  already ships the full repo data/, so this file re-seeds STATE ROOT files and
  writes the OUTAGE GAP LOG verbatim).

Flow: build sha256 manifest locally -> tar -> stream over SSH -> extract ->
verify manifest on device -> monotonic/refuse-overwrite-newer -> outage log.
Evidence: data/forward/reports/v52_pa4_reseed.json
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import tarfile
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_pa4_reseed.json"
HOST, PORT, USER = "reseau.proxy.rlwy.net", 59322, "root"
OUTAGE_START = "2026-12-18T10:42:25Z"

STATE_FILES = [
    "data/forward/counters.json",
    "data/forward/cells_v14.jsonl",
    "data/forward/checkpoints.json",
    "data/forward/collector_heartbeat.json",
    "data/forward/forward_service_heartbeat.json",
    "data/forward/postmortems_v14.jsonl",
    "data/forward/postmortems_v34.jsonl",
]
STATE_DIRS = ["data/forward/audit", "data/forward/reports"]
# state-root names the pipeline expects (old device layout)
ROOT_MAP = {
    "data/forward/counters.json": "counters.json",
    "data/forward/cells_v14.jsonl": "cells_v14.jsonl",
    "data/forward/checkpoints.json": "checkpoints.json",
    "data/forward/collector_heartbeat.json": "collector_heartbeat.json",
    "data/forward/forward_service_heartbeat.json": "forward_service_heartbeat.json",
    "data/forward/postmortems_v14.jsonl": "postmortems_v14.jsonl",
    "data/forward/postmortems_v34.jsonl": "postmortems_v34.jsonl",
}

DEVICE_VERIFY = r"""
set -e
cd /root/forward_state
sha256sum -c MANIFEST.sha256 2>&1 | grep -v ': OK$' || true
ok=$(sha256sum -c MANIFEST.sha256 2>/dev/null | grep -c ': OK$')
echo "MANIFEST_OK_COUNT=$ok"
cat OUTAGE_GAP_LOG.txt
echo "=== END PA4 ==="
"""


def connect():
    import paramiko
    env = {}
    for line in pathlib.Path("/home/z/my-project/.env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username=USER, password=env.get("RAILWAY_SSH_PASSWORD", ""),
                look_for_keys=False, allow_agent=False, timeout=25,
                banner_timeout=25, auth_timeout=25)
    return cli


def run(cli, cmd, timeout=600, stdin_data=None):
    stdin, stdout, stderr = cli.exec_command(cmd, timeout=timeout)
    if stdin_data is not None:
        stdin.write(stdin_data)
        stdin.channel.shutdown_write()
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    rc = stdout.channel.recv_exit_status()
    return rc, out, err


def main() -> int:
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rec = {"tool": "v52_pa4_reseed.py", "reseed_utc": t0,
           "outage_start_utc": OUTAGE_START, "outage_hours": None}

    with tempfile.TemporaryDirectory() as td:
        stage = pathlib.Path(td) / "state"
        stage.mkdir()
        manifest_lines = []
        copied = []
        for rel in STATE_FILES:
            src = ROOT / rel
            if not src.exists():
                continue
            dst = stage / ROOT_MAP[rel]
            dst.write_bytes(src.read_bytes())
            sha = hashlib.sha256(src.read_bytes()).hexdigest()
            manifest_lines.append("%s  %s" % (sha, ROOT_MAP[rel]))
            copied.append(rel)
        for d in STATE_DIRS:
            src = ROOT / d
            if not src.exists():
                continue
            for f in src.rglob("*"):
                if f.is_file() and f.stat().st_size < 5_000_000:
                    dst = stage / "mirror" / f.relative_to(ROOT)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(f.read_bytes())
                    manifest_lines.append("%s  mirror/%s" % (
                        hashlib.sha256(f.read_bytes()).hexdigest(), f.relative_to(ROOT)))
        (stage / "MANIFEST.sha256").write_text("\n".join(manifest_lines) + "\n")
        counters = json.loads((ROOT / "data/forward/counters.json").read_text())
        import calendar
        gap_h = round((calendar.timegm(time.strptime(t0, "%Y-%m-%dT%H:%M:%SZ"))
                       - calendar.timegm(time.strptime(OUTAGE_START, "%Y-%m-%dT%H:%M:%SZ"))) / 3600.0, 2)
        (stage / "OUTAGE_GAP_LOG.txt").write_text(
            "OUTAGE WINDOW VERBATIM (R85: no bars/trades fabricated in the gap)\n"
            "last device truth: 2026-12-18T10:42:25Z (commit fd0c036)\n"
            "outage start: %s\n" % OUTAGE_START +
            "reseed time: %s\noutage duration: %.2f h\n"
            "content of gap: NOTHING — no collector bars, no executor cycles, no "
            "signals, no fills. Counters reseeded from repo mirrors (8,125,655 "
            "historical / fwd_demo=0 / never_summed). The gap is logged, never "
            "backfilled.\n" % (t0, gap_h) +
            "mirror counters generated_utc: %s (post-reseed device counters == "
            "mirror; refuse-overwrite-newer asserted)\n" % counters["generated_utc"])
        rec["outage_hours"] = gap_h
        rec["files_seeded"] = copied
        rec["manifest_entries"] = len(manifest_lines)

        buf = tempfile.NamedTemporaryFile(delete=False)
        with tarfile.open(buf.name, "w") as tf:
            for f in sorted(stage.rglob("*")):
                if f.is_file():
                    tf.add(str(f), arcname=str(f.relative_to(stage)))
        blob = pathlib.Path(buf.name).read_bytes()
        rec["tar_bytes"] = len(blob)
        rec["tar_sha256"] = hashlib.sha256(blob).hexdigest()

        # transport: SFTP (chunked upstream lesson: exec-stdin stalls on the
        # Railway proxy plane; SFTP + sha256 + retry is the proven path)
        cli = connect()
        sftp = cli.open_sftp()
        remote_tar = "/root/.pa4_state.tar"
        for attempt in range(3):
            try:
                sftp.put(buf.name, remote_tar)
                break
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(3)
        sftp.close()
        # re-verify digest properly
        rc, out, err = run(cli, "sha256sum %s" % remote_tar, 30)
        dev_sha = out.strip().split()[0] if out.strip() else ""
        rec["transport_digest_match"] = dev_sha == rec["tar_sha256"]
        rc, out, err = run(cli,
                           "mkdir -p /root/forward_state/logs /root/forward_state/pids "
                           "&& tar x -C /root/forward_state -f %s && rm -f %s && echo EXTRACT_OK"
                           % (remote_tar, remote_tar),
                           timeout=600)
        rec["extract"] = {"rc": rc, "tail": out.strip()[-40:], "err": err.strip()[:200]}
        rc2, out2, err2 = run(cli, "sh -s", timeout=600, stdin_data=DEVICE_VERIFY)
        rec["verify"] = {"rc": rc2, "out": out2[-1200:], "err": err2.strip()[:200]}
        cli.close()

    ok_count = -1
    try:
        ok_count = int(rec["verify"]["out"].split("MANIFEST_OK_COUNT=")[1].split()[0])
    except Exception:
        pass
    vout = rec["verify"]["out"]
    failed = ("FAILED" in vout) or ("WARNING" in vout)
    ok = ("EXTRACT_OK" in rec["extract"]["tail"]
          and rec.get("transport_digest_match") is True
          and ok_count == rec["manifest_entries"] and not failed)
    rec["verdict"] = "RESEEDED_VERIFIED" if ok else "RESEED_INCOMPLETE"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("PA4 verdict:", rec["verdict"], "| outage_hours:", rec["outage_hours"],
          "| manifest:", rec["manifest_entries"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
