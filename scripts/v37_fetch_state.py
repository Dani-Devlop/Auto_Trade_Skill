#!/usr/bin/env python3
"""v37 AC6 bounded device-state fetch: whitelisted forward artifacts -> tar.gz
with sha256 -> local /tmp/v37fetch + repo data/forward refresh (v36 pattern).
Raw bars/trades npz stay device-local per V1 (gitignored)."""
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
import v32_ssh_mux as mux   # noqa: E402

WHITELIST = [
    "data/forward/manifest.json", "data/forward/checkpoints.json",
    "data/forward/backfill_log.jsonl", "data/forward/counters.json",
    "data/forward/cells_v14.jsonl", "data/forward/portfolio_v14.json",
    "data/forward/postmortems_v14.jsonl", "data/forward/postmortems_v34.jsonl",
    "data/forward/collector_heartbeat.json", "data/forward/cot/cot_forward.json",
    "data/forward/cot/cot_merged_v10.json", "data/forward/reports/",
    "data/forward/forward_service_heartbeat.json", "data/forward/mt5_bridge_status.json",
    "data/forward/mt5_ingest_log.jsonl", "data/forward/v14_universe.json",
    "data/forward/context/", "heartbeat/", "alerts/", "selfcheck_latest.json",
    "selfcheck_prev_counters.json", "tg_daily_last_date", "closed_loop_ledger.jsonl",
]

cmd = "cd /root/forward_state && tar czf /tmp/v37fetch.tgz " + \
      " ".join("'%s'" % w for w in WHITELIST) + \
      " 2>/dev/null; sha256sum /tmp/v37fetch.tgz; ls -la /tmp/v37fetch.tgz"
r = mux._req({"kind": "run", "cmd": cmd, "timeout": 120}, 180)
print(r["out"], r["err"][:300])
sha = r["out"].split()[0]
mux._req({"kind": "sftp", "op": "get", "remote": "/tmp/v37fetch.tgz",
          "local": "/tmp/v37fetch.tgz"}, 300)
import hashlib  # noqa: E402
h = hashlib.sha256(open("/tmp/v37fetch.tgz", "rb").read()).hexdigest()
print("local sha256:", h, "match:", h == sha)
subprocess.run(["rm", "-rf", "/tmp/v37fetch"])
subprocess.run(["mkdir", "-p", "/tmp/v37fetch"])
subprocess.run(["tar", "xzf", "/tmp/v37fetch.tgz", "-C", "/tmp/v37fetch"])
n_files = sum(1 for _ in pathlib.Path("/tmp/v37fetch").rglob("*") if _.is_file())
print("extracted files:", n_files)
# refresh repo data/forward copies (the pusher whitelist surface)
repo = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
copied = 0
for p in pathlib.Path("/tmp/v37fetch").rglob("*"):
    if not p.is_file():
        continue
    rel = p.relative_to("/tmp/v37fetch")
    dst = repo / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(p.read_bytes())
    copied += 1
print("repo data/forward refreshed:", copied, "files")
json.dump({"sha256": h, "files": n_files, "utc": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime())},
          open("/tmp/v37fetch/fetch_meta.json", "w"), indent=1)
