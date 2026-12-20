# 3N REDELIVERY — LIVE MONITOR REFRESH (canonical tools, real re-runs)

- Refresh window: 2026-12-20T14:10Z (sandbox); all runs used canonical committed
  tools with `PY=/usr/bin/python3`; read-only monitors (reports refreshed only).

## IA0/IA1 — device probe (`scripts/v46_ia_probe.py`)

- `data/forward/reports/v46_ia_probe.json` @ 2026-12-20T14:10:18Z:
  - **device_silence_hours: 51.46** (last device data 2026-12-18T10:42:25Z,
    source git(cells_v14.jsonl); heartbeat age 64.23h)
  - IA0 rebuild status: **PENDING_OWNER** (origin==local HEAD `6a3e9c7`,
    ahead 0 / behind 0 — no device pusher commit since 2W-close snapshot;
    device pushes would surface as behind>0; none seen => device DARK)
  - IA1: UNVERIFIABLE_SANDBOX (device dark); 10-assertion recovery checklist
    carried verbatim in the probe + `01_IA0_IA5_device.md`
  - IA2-IA5: PENDING_DEVICE (R52 — REAL broker demo quotes required; sandbox
    does NOT substitute; no substitute counted)
- Known tooling note (disclosed, unchanged): probe header phase label stale
  ("PHASE 3L (v33) cycle-1 — IA0..IA5"); data fields current. History not
  rewritten (same disclosure as 3N cycle).

## IB1/IB4 — gate monitor (`scripts/v313l_gate_monitor.py`)

- `data/forward/reports/v313l_gate_distances.json` @ 2026-12-20T14:10:19Z:
  silence 51.47h; min_n gate 30; **NO FIRE (any_fire: False)**; R50 note verbatim
  (pre-staged gates fire ONLY on live cross; monitor never pre-applies verdicts).
- Active cells (n>0):

| Track | Scenario | n | dist_to_30 | eta (if resume today) |
|---|---|---|---|---|
| A | V10-017853 | 11 | 19 | 2026-12-29 |
| E | V10-024378 | 5 | 25 | 2027-01-17 |
| F | TRACKF-003-PEF-CHFJPY | 2 | 28 | 2027-01-03 |
| F | TRACKF-005-PEF-USDJPY | 2 | 28 | 2027-01-03 |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 2 | 28 | 2026-12-28 |
| K | TRACKK-001-ML-SHORT-XAUUSD | 1 | 29 | 2027-01-06 |

- ETAs are DEVICE-ACTIVE-day lower bounds; day-for-day slip while dark.

## IG1 — production checks (both canonical tools)

- `scripts/v313l_production_check.py` -> **21/21 sandbox PASS**; device-gated
  pending: ['shadow:rc7-locked'] (readiness statement verbatim: device-gated
  remainder pending owner ROTATE/redeploy, NOT counted toward readiness).
- `scripts/v33_production_check_ic2.py` (canonical 31-check) -> **31/31 PASS**
  (device-gated pending: 1).

## IA3-IA5 — shadow status snapshot (no engine run this cycle)

- Engine state carried from `data/forward/shadow/shadow_summary.json`
  @ 2026-12-20T12:05:21Z: journal 512 lines chain verified; positions_open 0;
  equity 2962.8811; max_dd 1.4447%; halted=False; n=32 fills.
- Cumulative sandbox soak: 240 SIGNAL_SEEN = 32 ENTRY + 208 SKIP
  (195 DAILY_CAP + 12 LOSS_PAUSE + 1 MAX_CONCURRENT). >=100-signal threshold
  crossed IN THE SANDBOX ARM ONLY (R52 device proof PENDING_DEVICE_RUN).
- No new soak extension this cycle: daily-cap persisted state would skip all
  entries again (3N result) — no information gain; honest no-op, disclosed.

## Hygiene

- `.env` perms tightened 755 -> **600** at both locations
  (`/home/z/my-project/.env`, repo `.env`) per CONFIG spec; contents untouched;
  secrets never printed.
- Secret scan + audit chain append executed this cycle (see
  `scripts/v50_v37_receipt_audit_tg.py` output in the commit message).
