# HB0 REBUILD DEPLOY (owner-authorized) — verification report

Phase 3K (v36) cycle-1 final pass · 2026-12-19 · actor: agent (sandbox) · R51 GitHub-as-transport

## Owner word

`DEPLOY REBUILD` (owner dashboard) is effective per the v36 message. The rebuild
execution itself happens ON THE OWNER'S DASHBOARD (Railway deploy of
`deploy/Dockerfile`) — the sandbox cannot deploy or fake device access (R51:
"GitHub-as-transport primary; never fake device access").

## Verdict: PENDING_OWNER (honest) — device not redeployed yet

- **Device last seen**: counters `generated_utc = 2026-12-18T10:29:30Z`
  (`data/forward/counters.json`, committed by device-fetch pull 36fc278
  2026-12-18 10:37:23Z). Collector heartbeat `2026-12-18T10:25:19Z`.
- **Staleness at check time**: 23h 01m (2026-12-19T09:31:18Z) and crossing 24h.
- **No pusher reports since**: zero pusher commits on `origin/main` after
  36fc278 → the device pipeline (collector/executor/pusher) is DOWN or the
  container was stopped pending rebuild. `SSH egress` remains blocked from the
  sandbox (R51), so no out-of-band check was possible; verification basis is
  the pusher report stream only — exactly what the mission prescribes.

## What IS verified from the repo (deploy package readiness)

| Item | Status | Evidence |
| --- | --- | --- |
| `deploy/Dockerfile` (source of rebuild) | PRESENT at HEAD | `deploy/Dockerfile` |
| Supervisord config (supervised sshd + pipeline + shadow child) | PRESENT | `deploy/supervisord.conf` |
| GitHub-at-boot firstboot (pull at container start) | PRESENT | `deploy/firstboot.sh` |
| Rebuild runbook (owner steps) | PRESENT | `deploy/REBUILD_RUNBOOK_v44.md` |
| Rollback (<10min) | PRESENT | `deploy/rollback.md` |
| GB8 10-assertion verify checklist (owner runs post-deploy) | COMMITTED | v45.1 GB8, commit f406fbf |
| MT5 login/demo creds | DEVICE-SIDE secret | never printed (R-secrets) |
| Soak evidence | **NONE — not runnable until deploy** | honest gap, listed |

## What the rebuild must show (GB8 assertions, carried verbatim)

Supervised `sshd` (MaxStartups 100:30:200) + noVNC :6080 ALL RUNNING;
GitHub-at-boot pull ≥ 0bca43d (now HEAD ≥ 783d81d after this cycle's pushes);
py3.8.15 + numpy1.19.5 selfcheck; 53 scenarios + T2 binds sha16; gate-actions
R50 no-op; shadow/kill_switch/reconcile children; bridge 15557 + broker M1
wires; pusher shadow artifacts; §T scrubbed; rollback <10min.

## Consequence for this cycle (honest carry into HB1-HB3)

- HB1 REAL-DEMO sustained shadow record → **PENDING_DEVICE_RUN** (sandbox can
  only extend the labeled MOCK_SANDBOX validation record; done in HB1).
- HB2 FULL per-trade ledgers from device → **PENDING_DEVICE** (latest committed
  ledgers are thin: 0-2 trades/cell — honest refuse stands; recomputed in HB2).
- HB3 mining on device full data → **PENDING_DEVICE** (batch-2 mining run on
  the committed histdata universe instead; disclosed in HB3).
- HB4 gates (n>=30) cannot accrue while the device is down → distances + ETA
  reported with downtime disclosed (HB4).

## Single pending owner action

Deploy `deploy/Dockerfile` via the Railway dashboard (owner word `DEPLOY REBUILD`
already given), then run the GB8 checklist; the pipeline resumes accruing and
the pusher report stream resumes (device heartbeat visible as new commits).
