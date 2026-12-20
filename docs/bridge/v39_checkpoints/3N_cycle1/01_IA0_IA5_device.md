# 3N_IA0-IA5 — DEVICE ACTIVATION + SUSTAINED SHADOW (cycle-1)

- Generated: 2026-12-20T12:10Z (sandbox)
- Probe artifact: `data/forward/reports/v46_ia_probe.json` (re-run; carried tool,
  header phase label stale "3L" — data current; disclosed, no rewrite of history)
- Owner words: DEPLOY REBUILD (owner dashboard) / DEVICE SHADOW SUSTAINED (>=24h OR >=100 signals)

## IA0 — REBUILD DEPLOY

- Status: **PENDING_OWNER** (owner word DEPLOY REBUILD effective; Railway dashboard
  deploy of `deploy/Dockerfile`, KEEP /root volume; runbook
  `deploy/REBUILD_RUNBOOK_v44.md` + `deploy/rollback.md` <10min armed).
- Origin check: HEAD == origin/main == `e2caa6b` (ahead 0 / behind 0).
- **No device pusher commit since the 2W-close snapshot (36fc278 era); last device
  data 2026-12-18T10:42:25Z => 49.37h silence at probe 2026-12-20T12:04:29Z.**
- Device DARK. Per R51 (GitHub-as-transport primary; never fake device access) the
  rebuild cannot be executed or verified from the sandbox — owner-side only.

## IA1 — DEVICE HEALTH POST-REBUILD

- **UNVERIFIABLE_SANDBOX (device dark)** — no fabricated health claims.
- Expected-on-recovery checklist carried verbatim (10 assertions): supervised
  sshd/noVNC/pipeline; GitHub-at-boot applies latest HEAD; composition (post-3N
  expectation: see IG1); Track V/W/X/Z/AG/Y/AA/AB(+AC/AD if staged) binds;
  gate-actions; shadow child rc=7; pusher; :15557; broker M1; MT5 login.
- Bounded-fix-on-mismatch procedure carried (IA1 runbook).

## IA2 — SHADOW CHILD START

- Config carried and verified in-repo (rc=7 gate, risk manager, kill-switch,
  tamper-evident sha256-chain journal). **Device launch PENDING_DEVICE_RUN.**

## IA3 — SUSTAINED SHADOW RECORD (R52)

- **DEVICE-SIDE: PENDING_DEVICE_RUN** (R52 verbatim: REAL broker demo quotes
  required; sandbox does NOT substitute; no substitute counted; nothing claimed).
- **3N SANDBOX SOAK EXTENSION (provenance-only, MOCK_SANDBOX labels, real exchange
  M1 BTCUSDT/ETHUSDT/XRPUSDT bars):**
  - Appended **120 signals, seed 20261221** (keys `MOCK|<sym>|20261221|<i>`).
  - Result: 120 SIGNAL_SEEN -> **0 ENTRY, 120 SKIP — ALL risk-manager-attributable
    (118 DAILY_CAP + 2 LOSS_PAUSE; daily-cap state persisted from the 3M soak
    earlier the same day)**. Zero silent drops (1:1 journal coverage verified).
  - Cumulative sandbox soak state: **240 SIGNAL_SEEN = 32 ENTRY + 208 SKIP**
    (195 DAILY_CAP + 12 LOSS_PAUSE + 1 MAX_CONCURRENT); equity 3000 -> **2962.8811**;
    max DD **1.4447%**; kill-switch armed, NOT triggered; halted=False.
  - Journal: **512 lines, sha256 chain verified**; append-only.
  - R52 >=100-signal threshold: **crossed IN THE SANDBOX ARM ONLY** (240 signals
    cumulative). The DAILY_CAP persistence across cycles is itself a production
    risk-manager behavior proof (cap re-engaged without reset on new session).
- rc=7 structural lock re-proven adversarially (3N): `ATS_ALLOW_REAL_ORDERS=1` +
  `owner_connect_mt5=True` + `demo_stage=1` + `pass_set=0` => OrderGate.evaluate()
  -> (False, 7, "pass-set=0 (R1): nothing executes"). Nothing reaches any bridge.

## IA4 — SHADOW P&L VERIFICATION

- Accounting audit PASS: 240 = 32 ENTRY + 208 SKIP, 1:1 with inbox keys, chain
  verified. No anomalies to disclose beyond the 3M soak economics (negative
  expectancy BY DESIGN for MOCK labels — validates the ENGINE, not an edge).

## IA5 — SHADOW FILL STATS

- 3N extension adds **0 new fills** (all 120 skipped by risk manager) — fill-rate /
  latency / slippage distributions carried verbatim from the committed 3M artifact
  (fill-rate 26.7% of 120-signal soak; hold mean 54.1 / max 208 bars).
- Device-side fill stats PENDING_DEVICE_RUN (R52).

## Honest gaps (verbatim)

1. Device-side sustained shadow (>=24h OR >=100 signals on REAL broker demo
   quotes): NOT YET — blocked on owner REBUILD deploy. ETAs day-for-day slip while
   dark (IH4 carries the arithmetic).
2. Sandbox soak is provenance-only; it is NEVER counted toward R52 device proof.

Counters EXACT 8,125,655 fwd_demo=0 never_summed; pass-set=0; no orders.
