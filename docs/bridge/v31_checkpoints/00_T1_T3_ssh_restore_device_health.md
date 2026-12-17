# v31 T1-T3 — SSH RESTORE VERIFY + DEVICE STATE + PIPELINE HEALTH (2026-12-17)

Connection discipline (R19, owner word): ONE persistent/multiplexed SSH channel.
Implemented as `scripts/v31_channel.py` (sandbox): ONE paramiko connection to
tramway.proxy.rlwy.net:53142, all exec/SFTP ops multiplexed as channels over that
single transport. Reconnects (if any) logged verbatim in v31_channel.log. No
per-command TCP connections (v28.1 MaxStartups-churn suspect eliminated).

## T1 — SSH banner + exec verification (PASSED)

- Channel connect at 2026-12-17T09:16Z (first op): banner `SSH-2.0-OpenSSH_8.4`,
  remote version `SSH-2.0-OpenSSH_8.4`. Exec over the same channel: `EXEC_OK`,
  `Linux 6.18.60-railway x86_64`, uptime 18 min at 09:21:28Z (container itself
  restarted ~09:03Z — before the owner's 09:10:40Z restore, disclosed for the
  timeline), device clock 2026-12-17T09:21:28Z.

## T2 — 15557 LISTEN + 3 MT5 terminals + executor scenario counts (verbatim)

- `tcp 0 0 0.0.0.0:15557 0.0.0.0:* LISTEN 16/wineserver` — PORT 15557 LISTEN ✓
- `tcp 0 0 0.0.0.0:22 0.0.0.0:* LISTEN 2338/sshd` — matches owner's verbatim ✓
- MT5 terminals: `ps aux | grep -c terminal64.exe` = **3** ✓ (3/3 instances up)
- Executor scenario counts: last successful executor cycle BEFORE the outage
  (2026-12-16T21:35:33Z, verbatim): `40 scenarios (A 3 / B 14 / E 5 / C 18),
  forward_start=2026-12-12T16:53:54Z, warmup=600` — pre-F counts CONFIRMED.
  Post-restore: see T3 — executor was DOWN until the v31 fix (first post-fix
  scenario line recorded in checkpoint 01).

## T3 — Pipeline health at restore (findings verbatim; one anomaly FIXED this cycle)

- Supervisor pid 2409 started 2026-12-17T09:10:40Z (owner's boot_restore via VNC).
- heartbeat fresh: 09:21:40Z (30s cadence) ✓; collector child ALIVE and healthy:
  heartbeat 09:20:54Z cycle_s 10.8, m1 gap backfills after the outage window all
  logged verbatim (17/cycle, still_forward=true) ✓.
- **ANOMALY (fixed)**: executor child crash-looping — `ModuleNotFoundError: No
  module named 'numpy'` (verbatim traceback, 12+ consecutive failures,
  forward_service_heartbeat degraded=true). tg_daily failing rc=1 the same way.
  ROOT CAUSE: the VNC console shell's PATH resolves `python3` ->
  `/usr/local/bin/python3` (3.7.10, NO numpy/requests) while the canonical
  interpreter is `/usr/bin/python3` (3.8.15, numpy 1.19.5) — the interpreter every
  historical forward run used. The supervisor inherited the wrong PATH at the
  09:10:40Z relaunch; collector (stdlib-only) kept working, executor/tg_daily broke.
- FIX (part of the v31 bounded refresh, disclosed): `pipeline_loop.sh` now HARD-CODES
  `PY=/usr/bin/python3` (canonical; immune to caller-PATH divergence) + writes child
  PID files (`/root/forward_state/pids/<name>.pid`) per R19. Interpreter/versions
  UNCHANGED from all historical runs (3.8.15 + numpy 1.19.5) — no determinism drift.
- Counters monotonic (device last-success 2026-12-16T21:35:36Z vs repo baseline
  2026-12-16T20:24:17Z): forward_paper_trades 0 = 0 ✓, research_trades 51 = 51 ✓,
  track_e_trades_forward 0 (post-fix namespace) ✓, forward_demo_trades 0 = 0 ✓
  (V8 lock), historical_replays_total_all_phases 8,125,655 CONSTANT ✓ never summed.

Status: T1/T2/T3 COMPLETE (with the disclosed interpreter fix). PASS SET=0. No orders.
