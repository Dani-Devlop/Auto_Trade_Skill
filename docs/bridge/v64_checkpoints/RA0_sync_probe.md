# v64 RA0 — SYNC + PROBE (cycle-1, 2026-12-29T16:31..16:42Z)

Supersedes v63 (never started: sandbox failed; nothing lost, origin authoritative).
Re-adjudicated from origin + device. All times UTC. Scrubbed; no secrets.

## RA0.1 origin sync (sandbox mirror)

- Local mirror was stale: `712e611` (v42 era) → fast-forwarded to `origin/main` = `845b969`.
- `git rev-list --left-right --count main...origin/main` after ff: `0 0` (mirror == origin).
- Origin latest commits: `2I-v14 forward checkpoint: 6 artifact file(s) updated …`
  (pusher cadence commits; bars/trades stay VPS-local per V1).

## RA0.2 endpoint probe (TCP banner + auth), 16:31..16:33Z

| endpoint | result |
|---|---|
| SSH-NEW reseau.proxy.rlwy.net:36034 | OPEN, banner `SSH-2.0-OpenSSH_8.4`, **AUTH OK** (root, .sshpw 600, never printed) |
| VNC-NEW acela.proxy.rlwy.net:50117 | OPEN, **no RFB banner within 12s** (proxy accepts TCP, backend VNC not attached to this mapping) |
| SSH-OLD yamabiko.proxy.rlwy.net:57900 | OPEN, no banner within 12s (stale proxy mapping) |
| VNC-OLD turntable.proxy.rlwy.net:28066 | OPEN, banner `RFB 003.008` — **live VNC endpoint** |

- Endpoint drift disclosed: v64 CONFIG names acela:50117 as owner VNC; the serving
  RFB endpoint at probe time is the legacy mapping turntable:28066. NO endpoint
  change performed by the session (owner-side Railway proxy state governs).
- Device identity via SSH: hostname `rep-86276940-2dc557295479-0-0`; device clock
  `2026-12-29T16:33:35Z` (matches sandbox 16:31:24Z within transport skew).

## RA0.3 device state (SSH-NEW, verbatim evidence)

- `supervisorctl status` — **12/12 RUNNING, no FATAL**:
  confluence_loop (5:11:44), dbus (5:10:03), envstart (5:11:44), gate_loop (5:11:44),
  metatrader (3:17:12), news_veto_loop (5:11:44), onchain_loop (5:11:44),
  pipeline (5:11:44), pusher (5:05:40), slim (5:11:44), sshd (5:11:44),
  x11vnc (2:09:37).
  Honest note: container boot ≈ 11:22Z; metatrader + x11vnc uptimes SHORTER than the
  rest ⇒ crash-restarts occurred inside the window (matches carried dark window
  12:47..14:27Z). R231 durable fix = RA1 (this cycle).
- Listening ports: `15557`, `22`, `5900` LISTEN. **15558 absent** — ATS_BridgeV9Order
  compiled but NOT attached (honest; unlock path = RC1).
- MT5 Experts log (`/root/Metatrader/MQL5/Logs/20261229.log`, portable layout; UTF-16LE):
  - `10:04:08 Terminal shutdown with 0` (after `LiveUpdate … updated successfully`
    — terminal self-updated then shut down).
  - `14:18:36 ATS_Bridge (EURUSD,M1) binding sockets (attempt 1/2)...`
    `bound 'System' socket on port 15557 (tcp://*:15557)`
  - `14:18:36 ATS_Bridge: INIT OK — DATA-ONLY ZMQ bridge v1.00; actions
    PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1; NO order code (V8)`
  - `14:18:56 … unbound … deinit reason=1` → `14:19:03 … bound 15557 … INIT OK` (re-attach clean).
  EA = `ATS_Bridge` only (V9Order absent from chart01.chr expert block — verified).
- Pipeline freshness (CARRY CORRECTION, verbatim):
  - `collector.log` tail: `2026-12-29T16:33:41Z BACKFILL APTUSDT m1 … rows=5` …
    `16:35:08Z COT CHFJPY: unsupported (0 records)` — collector ALIVE.
  - `executor.log` tail: `2026-12-29T16:35:05Z store yah_XAUUSD_h1_context.csv.gz:
    header/malformed line skipped (verbatim)` — executor ALIVE.
  - `/root/ats/data/forward/collector_heartbeat.json`:
    `{"utc": "2026-12-29T16:30:05Z", "cycle_s": 93.3, …}` — fresh.
  - CARRIED "executor stale since 11:22:27Z" adjudicated: it referred to the LEGACY
    heartbeat locus `/root/forward_state/forward_service_heartbeat.json`
    (`utc: 2026-12-24T19:28:24Z`) + `/root/forward_state/collector_heartbeat.json`
    (`2026-12-24T19:29:08Z`) — stale legacy files (disclosed, not governing).
    Current heartbeat locus is `/root/ats/data/forward/` (fresh). No accrual claim
    is made either way in RA0 (R228 discipline maintained until RB4).

## RA0.4 RC-relevant device state (verbatim, no secrets)

- `/root/forward_state/pass_set.json`: `pass_set = 4`; basis `data/battery/v573_wa_run.json
  bh_survivors (R224 gates VERBATIM + BH-FDR alpha0.05 full grid)`; run_sha256
  `ede5732cadd0b9f7d8ed769897d1689cb3adac46ae5a8eeb7b8368aaf9590fa3`; cells:
  TRACKAS-013 (USDJPY, n58, wr .7241, pf 7.5405, exp_R 1.8622, dd 0.62%),
  TRACKAK-015 (XAUUSD, n56, wr .8393, pf 15.4025, exp_R 1.487, dd 0.27%),
  TRACKAS-007 (XAGUSD, n59, wr .8814, pf 16.3515, exp_R 2.2841, dd 0.5%),
  TRACKAK-005 (XAUUSD, n15, wr .9333, pf 367.5751, exp_R 3.8443, dd 0.02%, **thin_n=true**).
- `/root/forward_state/phase7_owner_words.json`:
  `{"ACCEPT_WALK_FORWARD": true, "TINY_SIZE_ACK": true, "source": "PHASE_7_FINAL
  owner message verbatim", "utc": "2026-12-29T07:50:00Z"}`.
- v64 message owner words (EXACT): `AUTONOMOUS_DEMO ; TINY-SIZE-ACK ; KEEP BAR ;
  RUBRIC HONEST` ⇒ R232 unlock preconditions (exact words) present pending RB4.
- `forward_demo_trades = 0`; `historical_replays_total_all_phases = 8,125,655`;
  `forward_and_historical_never_summed = true` (device legacy counters.json v2I-v14;
  repo pusher counters govern; stale-legacy disclosure carried).
- Supplied tooling already on origin & device: `scripts/device_boot/{apply_boot_bundle.sh,
  supervisord_boot_patch.py, v62_watchdog.py, restart_drill.sh, slim-safe.sh,
  x11vnc-session.sh, start_envstart.sh}`, `scripts/phase7_tiny_order.py`
  (guards A1-A6), `mt5/ATS_BridgeV9Order.mq5` (+ compiled `.ex5` on device).
  `v14_retarget` signal ENGINE not yet implemented anywhere (TD5 was build-only
  EA+client) — RC honest-signal path = build/emit from committed cell params only,
  never invent (A6 + no-fabrication rule).

## RA0 verdict

SYNC_OK (origin authoritative, mirror ff to 845b969); DEVICE REACHABLE (SSH-NEW auth OK);
VNC live on legacy endpoint turntable:28066 (drift disclosed); bridge DATA-ONLY bound 15557
(EA INIT OK 14:19:03Z); order bridge 15558 DARK (V9Order unattached — unlock pending RB4+RC).
No trades, no orders, counters untouched. STOP conditions unchanged.
