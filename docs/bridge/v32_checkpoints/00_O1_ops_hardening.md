# v32.1 — MISSION O / O1: OPS HARDENING — VERIFY+FIX (cycle-1)

Owner words: OPS HARDENING. Date: 2026-12-17. Channel: ONE persistent multiplexed
paramiko transport (R19) — daemon PID /tmp/v32_mux.pid, all execs are channels on
that single transport. Kills by exact verified PID only (no pkill -f). R21 honored
(no T1-T5 re-run).

## Verified BEFORE patches (verbatim evidence)

- SSH banner+exec: `EXEC_OK; Linux rep-a7119862-23dea795ce37-0-0 ... 2026-12-17T12:49:56Z` rc=0.
- Device uptime 3h46m (consistent with Owner 09:10:40Z VNC boot_restore).
- Pipeline children alive (ps): supervisor `sh /root/ats/scripts/pipeline_loop.sh` (2723),
  executor `/usr/bin/python3 /root/ats/scripts/forward_execution.py --cycle-seconds 60
  --no-collector --root /root/forward_state` (2738), collector `v14_collector.py --resume
  --root /root/forward_state` (2907), selfcheck `v27_selfcheck.py --interval 900` (2725),
  resub loop `/root/src/v25_resub_loop.sh` (2373), tg_daily child shell (2732).
- Heartbeat fresh: `2026-12-17T12:50:09Z` (age 29s < 2 cycles).
- Selfcheck (pre-patch): `executor_rc=0 collector_rc=0 fs_degraded=false anomalies=0`,
  counters `fwd=0 res=51 hist=8125655`, cells_seen_in_tail=45, brokerAge=37s, disk 20.61GB.
- Executor verbatim every cycle:
  `45 scenarios (A 3 / B 14 / E 5 / F 5 / C 18), forward_start=2026-12-12T16:53:54Z, warmup=600, f_bound=2026-12-17T09:32:37Z`
  counters: `forward_paper_trades=0 research_trades=51 (demo 0; historical 8,125,655 never summed)`.
- Port `15557 LISTEN 0.0.0.0` (netstat). 3 MT5 terminals: /root/Metatrader{,2,3}/terminal64.exe.
- Interpreters: `/usr/bin/python3` = 3.8.15 with numpy 1.19.5 (canonical);
  `/usr/local/bin/python3` = 3.7.10 (the v31 offender, still present but now unused by pipeline).
- pipeline_loop.sh already hard-codes `PY=/usr/bin/python3` (line 27, v31 T3 fix) and writes
  child PID files per R19 — VERIFIED, no change needed.
- State-tree universe incl F m5: executor reads `ROOT/data/forward/v14_universe.json` with
  `ROOT=/root/forward_state` (state tree, not code tree) — VERIFIED; all 5 Track F m5 symbols
  present (EURJPY=X, AUDJPY=X, CHFJPY=X, GBPCHF=X, USDJPY=X at 5m; 13 m5/5m refs).
- Child PID files: collector.pid=2907, executor.pid=2738, supervisor.pid=2723, tg_daily.pid=3939
  — all match ps PIDs. GAP: selfcheck had NO pid file.
- Device code drift vs repo HEAD 03a948b: sha256 identical for pipeline_loop.sh,
  v27_selfcheck.py, v14_executor.py, v14_collector.py (no drift).

## Fixes applied (O1)

1. **boot_restore.sh interpreter pin** (device /root/boot_restore.sh, archive copy
   scripts/device_boot_restore.sh): `PY=/usr/bin/python3; export PY;` +
   `export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"` so every child it launches inherits an
   environment where python3 resolves to the canonical interpreter even from the VNC console
   shell (root cause of the 2026-12-17 09:10Z executor crash-loop). Additive only.
2. **v27_selfcheck.py interpreter+numpy asserts** (check 0, non-fatal anomalies):
   records `interpreter` (sys.executable), `python_version`, `numpy_version` (import test),
   `canonical_python` (probe `/usr/bin/python3 -c "import sys,numpy;..."`); anomaly if
   selfcheck itself is not on the canonical interpreter or numpy is not importable.
3. **selfcheck PID file** (`/root/forward_state/pids/selfcheck.pid`) — R19 completeness.

## Restart record (R19 compliant)

- selfcheck restarted: old PID 2725 cmdline VERIFIED at /proc/2725/cmdline
  (`/usr/bin/python3 /root/ats/scripts/v27_selfcheck.py --interval 900`) before `kill 2725`;
  new PID from pid file = 4434, cmdline re-verified. No other process touched.

## Post-patch verification (verbatim)

- Device compile: `DEVICE_COMPILE_OK`, `DEVICE_SH_OK`.
- `--once` run: `SELFCHECK 2026-12-17T12:53:29Z | hb=20 m1=17 gaps=771 cells_tail=45
  brokerAge=29 disk=20.61GB | anomalies=0`; selfcheck_latest.json now leads with
  `interpreter=/usr/bin/python3, python_version=3.8.15, numpy_version=1.19.5,
  canonical_python=3.8.15 1.19.5`.
- Post-restart: `SELFCHECK 2026-12-17T12:53:40Z | hb=1 ... anomalies=0`; executor cycle
  12:53:46Z rc0, `45 scenarios (A 3 / B 14 / E 5 / F 5 / C 18)` unchanged; counters
  monotonic (fwd 0, res 51, hist 8,125,655 CONSTANT never-summed).

PASS SET=0. No orders (rc=7). Historical 8,125,655 never summed. No bar lowering.
