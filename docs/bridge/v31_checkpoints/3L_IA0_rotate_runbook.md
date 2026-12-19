# PHASE 3L (v31) — 3L_IA0/IA1/IA2 ROTATE NOW + DEVICE RECOVERY RUNBOOK + SHADOW CHILD SPEC

Generated: 2026-12-19 (UTC). Owner word ROTATE NOW (owner-authorized, device unreachable 24h+).
Transport: GitHub-as-transport primary (R51) — the sandbox NEVER touches the device; device
recovery is verified from device-pushed artifacts only.

## IA0 — ROTATE NOW RUNBOOK (owner actions on Railway dashboard)
1. Railway dashboard -> your service -> Deployments -> **Redeploy** latest deployment.
   - If the redeploy reuses the broken image: switch **Source to repo deploy/Dockerfile**
     (REBUILD path) and redeploy — **KEEP the /root volume** (state /root/forward_state must
     survive; KEEP-volume is pre-declared in the owner message).
2. boot_restore: the container entrypoint runs `sh /root/boot_restore.sh` (supervised sshd +
   noVNC :6080 + pipeline; GitHub-at-boot applies latest).
3. The device pipeline then auto-resumes: collector -> executor -> pusher (300s cadence) ->
   gate-actions hourly -> shadow child (rc=7) -> selfcheck.

### Verification (sandbox-side harness, ALREADY DEPLOYED)
scripts/v313l_rotate_verify.py — run by the sandbox each cycle; emits
data/forward/reports/v313l_rotate_verify.json with verdict:
- DEVICE_STILL_DARK (current; rotate pending owner)
- DEVICE_RECOVERED_PENDING_VERIFY (first fresh device-cadence commit seen)
- DEVICE_HEALTHY (heartbeats fresh <1800s AND selfcheck gates OK)
Checks: (1) new device-cadence commits since fd0c036; (2) collector/service heartbeat freshness;
(3) selfcheck gates — cells_seen_in_tail==53, collector_rc=0, executor_rc=0, fs_degraded=false,
broker M1 age<3600s, anomalies list; (4) shadow journal presence under data/forward/shadow/;
(5) counters invariants (historical EXACT 8,125,655, fwd_demo=0, never_summed=true).

## IA1 — DEVICE HEALTH POST-ROTATE CHECKLIST (all gates must pass; soak committed)
| # | Gate | Source artifact |
|---|---|---|
| 1 | supervised sshd/noVNC/pipeline (boot_restore) | device boot log via pusher report / selfcheck |
| 2 | GitHub-at-boot applied latest (HEAD >= 880b59e) | device selfcheck / pusher commit content |
| 3 | 53 scenarios composition (cells_seen_in_tail == 53) | selfcheck_latest.json |
| 4 | Track E/F binds intact (bound_utc unchanged) | counters.json track_e/track_f bound fields |
| 5 | gate-actions armed (R50 live-cross only) | executor gate-actions log via counters/postmortems |
| 6 | shadow child running rc=7 (risk manager + kill-switch + journal) | data/forward/shadow/* growth |
| 7 | pusher 300s cadence | collector/service heartbeats fresh |
| 8 | port 15557 bridge up | device report / selfcheck extension |
| 9 | broker M1 fresh (age < 3600s) | selfcheck broker_m1_max_age_s |
| 10 | MT5 login OK (demo) | device selfcheck / broker artifacts |
Any mismatch => bounded fix + verbatim report (no fabrication; soak = consecutive healthy checks
committed as JSON).

## IA2 — SHADOW CHILD START (device-side launch spec; config committed, launch UNTESTED-on-device)
- Mode: rc=7 LOCKED — paper/demo fill model only; ATS_ALLOW_REAL_ORDERS refusal path intact (R1).
- Feed: REAL broker demo quotes (bridge wire M1 + SYMBOLINFO median spreads).
- Fill model: conservative (spread-median + slippage buffer; rejects outside session).
- Risk manager: max_concurrent_symbols=3, max_entries/UTC-day=7, pause after 3 consecutive
  losses, kill-switch at DD 15% of rung (limits verbatim from counters.json forward_execution).
- Journal: tamper-evident sha256-chain (append-only; prev-hash chained; verify command in
  v36k_audit lineage). Hourly: shadow P&L + journal chain + fill stats committed by pusher.
- Sustain gate (R52): >=24h wall OR >=100 signals, whichever first, on REAL broker demo quotes —
  production proof; sandbox shadow (72 sig / 31 fill) does NOT substitute.
- Sandbox status: config ready; device launch PENDING_ROTATE (nothing fabricated; rc=7).

## CURRENT STATE (at 3L open, harness output verbatim)
VERDICT: DEVICE_STILL_DARK — 0 device-cadence commits since fd0c036; heartbeats stale;
selfcheck 53-cells ok (stale artifact 2026-12-17); rotate pending OWNER dashboard action.
Counters invariants EXACT (8,125,655 / fwd_demo=0 / never_summed). No orders (R1).
