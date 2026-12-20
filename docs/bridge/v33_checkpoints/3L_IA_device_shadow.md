# PHASE 3L (v33) — 3L_IA0..IA5 — DEVICE ACTIVATION + SUSTAINED SHADOW

Generated: 2026-12-20T09:17:35Z. Artifact: `data/forward/reports/v46_ia_probe.json`
(script `scripts/v46_ia_probe.py`). Sandbox-first (R71); GitHub-as-transport (R51).

## IA0 — REBUILD DEPLOY (owner word: `DEPLOY REBUILD (owner dashboard)`)

- STATUS: **PENDING_OWNER** — the rebuild is a Railway-dashboard action on the OWNER
  side (deploy `deploy/Dockerfile`, source = GitHub repo, KEEP /root volume). The
  sandbox is SSH egress-blocked (R51): no device access can be faked, none was.
- Runbook armed and committed: `deploy/REBUILD_RUNBOOK_v44.md` + `deploy/rollback.md`
  (<10min documented rollback).
- Origin verification: local HEAD == origin/main == 30b409a (ahead 0 / behind 0);
  **no device-pushed report since 2W close** => device remains DARK (would surface as
  behind>0 the moment the device pushes).

## IA1 — DEVICE HEALTH POST-REBUILD

- STATUS: **UNVERIFIABLE_SANDBOX** (device dark).
- Last device data: 2026-12-18T10:42:25Z => **46.59h silent** at probe time; pipeline
  heartbeat age 59.35h (collector last ran 2026-12-18T10:25:19Z, cycle 55.7s,
  18 backfills that cycle — healthy at its last observed instant).
- Post-recovery verification checklist committed in the probe artifact (supervised
  units, GitHub-at-boot to latest HEAD, composition 147, Track V/W/X/Z/AG binds,
  gate-actions, shadow child rc=7, pusher, :15557, broker M1, MT5 login).

## IA2 — SHADOW CHILD START — IA5 — FILL STATS

- STATUS: **PENDING_DEVICE** (R52 verbatim: device shadow child on REAL broker demo
  quotes — bridge-wire M1 + SYMBOLINFO median spreads, conservative fills, risk
  manager + kill-switch, tamper-evident sha256-chain journal; >=24h OR >=100 signals;
  hourly P&L/journal/fill commits). **Sandbox does NOT substitute; no substitute is
  counted** (3M/2W precedent carried; R54 no inflation).
- Sandbox provenance ONLY (never counted as the sustained record):
  `shadow/validation_1219` — sandbox engine run 2026-12-19T09:32:50Z, 27 closed legs,
  equity 3019.5356, max_dd 0.254%, halted=false, positions_open=0, rc=7 LOCKED.
  `shadow/validation` — earlier sandbox proof run. These prove the ENGINE mechanics
  (order gate, risk manager, journal chain) — not device execution.

## OWNER LEVER (restated verbatim from runbook)

Deploy `deploy/Dockerfile` via Railway dashboard (KEEP /root) => device reappears =>
IA0-IA5 verify + sustained shadow accrual starts automatically (supervisor), day-for-day
ETA slip stops, rubric infra unlock +6.0 => 83.0 (in 80-85 band).

No orders; counters EXACT 8,125,655 / fwd_demo=0 untouched; pass-set=0.
