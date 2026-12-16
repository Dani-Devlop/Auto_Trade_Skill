# v26.1 V0 — PERSISTENT ON-DEVICE RUNNER (Railway container)

## What was deployed (device UTC 2026-12-16 18:10-18:27)

- **Code**: codeload tarball of main @ b816354 -> /root/ats (21.4MB, fetched via python urllib — curl absent on device; GH API OK). Code sha256-12s logged in deploy transcript.
- **State volume**: /root/forward_state (persistent /root): data/forward tree (bars/context/cot/trades/counters/cells/manifest/checkpoints/backfill_log/heartbeats) + data/preregistration (prereg_v14.json, trackb_registry.json) + mission-named symlinks (bars, counters.json, backfill_log.jsonl, checkpoints, heartbeat) + logs/.
- **Prereg integrity**: uploaded copies sha256-verified against repo HEAD before any run:
  prereg_v14.json eb96976e09e5...; trackb_registry.json a333940c1321... (byte-identical; no edits, R10).
- **Supervisor**: /root/ats/scripts/pipeline_loop.sh (detached via setsid nohup </dev/null):
  - collector daemon: `v14_collector.py --resume --root /root/forward_state`
  - executor: `forward_execution.py --cycle-seconds 60 --no-collector --root /root/forward_state` (single-poller design; double-polling avoided — disclosed)
  - tg_daily: `v26_tg_daily.py --state-root /root/forward_state` (one scrubbed message/UTC day, requests, reads /root/.env; secrets never printed)
  - heartbeat file touched every 30s; children restart-on-crash with bounded backoff.
- **Verification**: 2+ consecutive executor cycles rc0 (cycles=3, consecutive_failures=0, degraded=false, mode "PAPER (research, V8) — no order code"); collector rc0 (15m stores started accruing immediately); V8 guard intact; RAM stable (~360MB available after).
- **boot_restore.sh** extended (idempotent self-test passed): sshd + instance-2 (launch_mt5.sh) + instance-3 (launch_mt5_inst3.sh) + resub loop (v25_resub_loop.sh, pgrep-guarded) + pipeline relaunch (tarball-missing -> instructs re-run V0 deploy; state survives on volume).

## Wheels deviation (verbatim, R4/R6)

Mission said numpy/pandas/requests via manylinux wheels (py3.8). Device is Alpine 3.13.4 (musl): pip 20.3.4 + py3.8 has NO musllinux numpy wheels (numpy musllinux starts 1.26 / py3.9) and manylinux wheels are glibc-linked -> import fails on musl. Deployed **apk musl-native binaries: py3-numpy 1.19.5-r0, py3-pandas 1.1.5-r0** (requests 2.25.1 already present) — zero compilation (R6 satisfied). Consequences handled: sliding_window_view shim in p2b_primitives.py (native when numpy>=1.20; as_strided fallback validated byte-identical incl. NaN and ValueError parity — A/B transcript in commit 90ff7e1). pandas installed but unused by the pipeline (executor needs numpy only) — honest note.

## Fallback not triggered

The "honest sandbox+backfill-on-resume" fallback was NOT needed: on-device wheels-equivalent path succeeded; accrual is continuous on the device volume. Sandbox pauses no longer stop the clock.
