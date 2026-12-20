# PHASE 4 (v40) REDELIVERY — LIVE MONITOR REFRESH (canonical tools, real re-runs)

- Refresh window: 2026-12-20T16:28-16:29Z (sandbox); canonical committed tools,
  `PY=/usr/bin/python3`; read-only monitors (reports refreshed only).

## IA0/IA1 — device probe (`scripts/v46_ia_probe.py`)

- `data/forward/reports/v46_ia_probe.json` @ 2026-12-20T16:28:57Z:
  - **device_silence_hours: 53.78** (last device data 2026-12-18T10:42:25Z)
  - IA0 rebuild status: **PENDING_OWNER** (origin==local HEAD; no device pusher
    commit since the 2W-close snapshot — device pushes would surface as
    behind>0; none seen => device DARK)
  - IA1: UNVERIFIABLE_SANDBOX; 10-assertion recovery checklist carried
  - IA2-IA5: PENDING_DEVICE (R72/R52 — REAL broker demo quotes required; sandbox
    does NOT substitute)
- Known tooling note (disclosed, unchanged): probe header phase label stale
  ("PHASE 3L (v33) cycle-1 — IA0..IA5"); data fields current; history not
  rewritten.

## IB1/IB4 — gate monitor (`scripts/v313l_gate_monitor.py`)

- `data/forward/reports/v313l_gate_distances.json` @ 2026-12-20T16:28:58Z:
  silence 53.78h; min_n 30; **NO FIRE**; R50 note verbatim.
- Active cells (n>0): A V10-017853 n=11 dist=19 eta 2026-12-29 | E V10-024378
  n=5 dist=25 eta 2027-01-17 | F-003-PEF-CHFJPY n=2 eta 2027-01-03 |
  F-005-PEF-USDJPY n=2 eta 2027-01-03 | H34-001-REGDIV-XAGUSD n=2 dist=28 eta
  2026-12-28 | K-001-ML-SHORT-XAUUSD n=1 dist=29 eta 2027-01-06.
- ETAs are DEVICE-ACTIVE-day lower bounds; day-for-day slip while dark.

## IG1 — production checks (both canonical tools)

- `scripts/v33_production_check_ic2.py` -> **31/31 PASS** (device-gated
  pending: 1).
- `scripts/v313l_production_check.py` -> **21/21 sandbox PASS**; device-gated
  pending: ['shadow:rc7-locked'].

## IA3-IA5 — shadow status snapshot (no engine run this cycle)

- Engine state carried from `data/forward/shadow/shadow_summary.json`
  @ 2026-12-20T12:05:21Z: journal 512 lines chain verified; positions_open 0;
  equity 2962.8811; max_dd 1.4447%; halted=False; n=32 fills.
- Cumulative sandbox soak: 240 SIGNAL_SEEN = 32 ENTRY + 208 SKIP
  (195 DAILY_CAP + 12 LOSS_PAUSE + 1 MAX_CONCURRENT). >=100-signal threshold
  crossed IN THE SANDBOX ARM ONLY; device proof PENDING_DEVICE_RUN.
- No new soak extension: daily-cap persisted state would skip all entries again
  (3N result) — honest no-op, disclosed.

## Hygiene

- `.env` perms 600 at both locations (already tightened last cycle; contents
  untouched; secrets never printed).
- Secret scan + audit chain append executed this cycle (see
  `scripts/v51_phase4_receipt_audit_tg.py` output in the commit message).
