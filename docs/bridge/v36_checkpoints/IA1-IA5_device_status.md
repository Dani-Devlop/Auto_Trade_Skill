# PHASE 3K (v36) MASSIVE — IA1/IA2/IA3/IA4/IA5 DEVICE STATUS (cycle-1, sandbox-side)

generated_utc: 2026-12-19T11:06:00Z (sandbox clock, UTC)
supersedes: none — extends the v36k HB cycle-1 closure (11d3da9, remote HEAD f8f28a4).
owner words effective: AUTHORIZE DEVICE AUTONOMOUS SHADOW (24h+); REBUILD NOW (recommended);
TARGET 80-85%; MASSIVE MINING; DEEP REGIME/PORTFOLIO ANALYSIS; PRODUCTION PACKAGE COMPLETION.

## IA1 DEVICE BOOT + VERIFY — PENDING_OWNER (honest, R51)

- Owner word REBUILD NOW is EFFECTIVE, but the deploy action itself happens in the owner's
  Railway dashboard (source = GitHub `deploy/Dockerfile`). Sandbox cannot deploy (R51 — no fake
  device access, SSH egress-blocked since v39 device SSH loss 2026-12-18 ~10:30Z).
- Device last seen: counters `generated_utc = 2026-12-18T10:29:30Z` (frozen), last pusher commit
  `36fc278` at 2026-12-18T10:37:23Z.
- Staleness at check time: **24h29m** — crosses the 24h line. ZERO pusher commits since `36fc278`
  (every commit after it in history is sandbox-side v36k/v36m work — verified by author/path triage).
- Verdict: **pipeline DOWN pending owner deploy**. Boot report (supervised sshd/noVNC/pipeline,
  GitHub-at-boot applies latest, 53 scenarios + T2 binds, gate-actions, shadow child, pusher, 15557,
  broker M1, MT5 login) CANNOT be produced until the device boots — the 10-assertion checklist
  GB8 (committed f406fbf) remains the deploy acceptance test.
- Deploy package verified PRESENT at HEAD: `deploy/Dockerfile`, supervisord config, firstboot
  GitHub-pull, rebuild runbook + rollback (<10min) — all committed.

## IA2 SHADOW RECORD SUSTAINED — PENDING_DEVICE_RUN (honest)

- REAL broker-demo shadow record (>=24h sustained OR >=100 signals, R52 DEVICE AUTONOMOUS) is
  NOT claimable: the device that produces it has been down 24h29m and the rebuild is not deployed.
- Carry (labeled, never merged into REAL records): sandbox-proven engine validation only —
  v45 GB1 (72 signals / 31 fills, MOCK_SANDBOX_VALIDATION), v36k HB1 extension (40 signals / 27
  fills over REAL committed exchange M1, equity 3000 -> 3019.5356, DD 0.254%, WR 44.44%, PF 1.176,
  sha256 journal chain verified 107 lines, kill-switch armed not fired).
- rc=7 LOCKED (ATS_ALLOW_REAL_ORDERS -> FATAL exit 7) — re-proven at HEAD in v36k HB5 re-run
  (80ea199). No new shadow P&L is claimed in this cycle. Counters untouched (fwd_demo=0).

## IA3 ACCRUAL — FROZEN (disclosed)

- All 53 scenarios frozen at the 2026-12-18T10:29:30Z device snapshot. While the device is down
  no accrual, no backfill, no gap-fill is possible — day-for-day ETA slip continues (see IA4).
- Integrity of the committed snapshot re-verified from git: `data/forward/counters.json` last
  touched by device commit 36fc278 (12-18 10:37Z); EXACT counters 8,125,655 historical replays,
  forward_demo_trades=0, `forward_and_historical_never_summed` flag present — monotonic, no
  double-count, STARVED 0/27 carried. Dashboard regen + daily TG land in IB8 (canonical builders).

## IA4 GATE EVENTS — R50 VERBATIM (no live data while device down)

Pre-staged gates fire ONLY on live cross (R50 — never pre-applied). Device down => zero live
crosses this cycle. Distances from the last committed device snapshot (frozen 12-18T10:29:30Z),
carried verbatim from v36k HB4; every ETA slips day-for-day while the device stays down:

| Track | n/30 | Pre-declared action | ETA (slips daily) |
|---|---|---|---|
| A-017853 | 11/30 | auto-REJECT (pre-declared v39.1) | ~2026-12-28/29 |
| H34-001 | 2/30 | CONFIRM -> dossier + PROPOSE (await CONNECT MT5) | honest band 12-26..12-30 |
| F-003/F-005 | 2/30 | per prereg | ~2027-01-01/02 |
| K-001 | 1/30 | per prereg | ~2027-01-04/05 |
| E-024378 | 5/30 | per prereg | ~2027-01-16/17 |

No dossier delivery is due (no gate fired). DO NOT promote (R25). 6 prebuilt dossiers (GB5) + the
CONNECT MT5 owner brief (GB6/playbook v6) remain ready.

## IA5 PUSH REPORTS — DOWN (verified via GitHub, R51)

- Pusher device reports: ZERO commits since 36fc278. Auditor fetch path (GitHub-only, never SSH)
  is healthy from the sandbox side. Device-side hourly reporting cannot resume until deploy.
- All sandbox-side reports for this cycle are committed+pushed per item (IA/IB checkpoints in
  `docs/bridge/v36_checkpoints/`).

## Honesty block

- No fabricated device numbers; no fake boot/soak report; no REAL orders (R1); counters untouched,
  never summed; pass-set=0; no promotion (R25); no bar movement (R10).
- The single blocking dependency for IA1/IA2/IA3/IA4 remains **OWNER DEPLOY** (REBUILD NOW),
  exactly as disclosed in v36k HB0/GB8 and the rubric missing-list (+6.0 -> 81.0, in band).
