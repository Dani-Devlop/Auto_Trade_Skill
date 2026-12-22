# 3P cycle-2 checkpoint 12 — PA2 CODE DEPLOYED_VERIFIED (2026-12-22T19:1xZ)

Owner word in force: **CODE DEPLOY**. Evidence: `data/forward/reports/v52_pa2_deploy.json`.
Tool: `scripts/v52_pa2c_chunked_deploy.py` (+ `v52_pa2b_deploy_gz.py` superseded).

## Transport incident chain (disclosed, all three attempts logged)

| Attempt | Method | Result |
| --- | --- | --- |
| cycle-1 prepared tool (raw tar 164.7MB over exec-stdin) | stream | TIMEOUT 600s; device partial /root/ats 110.5MB/1043 files (client kill left remote tar running) |
| pa2b: git archive tar.gz (46.9MB) SFTP + extract | SFTP | SFTP ok, device-side extract too slow for channel + my pkill mis-cleanup disclosed; aborted cleanly |
| pa2c: **8MB chunks ×20, per-chunk sha256, resumable across runs** | SFTP chunks | **ALL 20 chunks verified** (9 pre-verified on resume pass), assembled tar sha256 FULL match `55c90861…`, extract DONE |

Root cause of transport pain: Railway proxy-plane SSH throughput collapsed to
~130KB/s mid-session (first SFTP burst hit 4.5MB/s — luck). Chunk+verify+resume
defeats both mid-transfer stall and channel timeouts. Device-side `cat` assembly
is pure I/O; no gunzip CPU cost.

## Verification (byte-proof HEAD==origin at HEAD 712e611+3P commits → deploy sha)

- local HEAD == origin/main; archive sha256 device == local `55c90861…`
- filecount **2102 = 2100 tracked + .git-auth + .git-auth-token** (600, untracked by design)
- key manifest sha16 device == local: pipeline_loop c8fcc9ed…, v14_collector a0ca3825…,
  v14_pusher 98242728…, v45_shadow 621a9795…, AgentBridge.mq5 ec37473a…, prereg_v14 eb96976e…
- `scripts/launch_mt5.sh` listed by tool manifest = **absent in repo HEAD too** (expectation bug, not a deploy gap — disclosed)

## Deps (Alpine 3.13, python 3.8.15)

- `py3-zmq` **does not exist** on Alpine 3.13 (apk miss, disclosed) → installed via
  `py3-pip` + source build → **pyzmq 24.0.1 ZMQ_OK**; numpy ok; requests ok.
- first attempt aborted by `set -e` on zmq import (transactional apk abort via wrong
  package name libzmq-dev also disclosed) — corrected, both lessons in tool comments.

## Pusher auth (R90 / R94)

`/root/ats/.git-auth` (700, askpass) + `/root/ats/.git-auth-token` (600) deployed for
the device-side pusher ONLY; never printed, never committed. MT5 login keys remain
owner-only (R87) — untouched by this deploy.
