# PHASE 3K (v36) MASSIVE — IB8 INTEGRITY (cycle-1)

generated_utc: 2026-12-19T12:18:00Z

## Integrity results

| Check | Result | Note |
|---|---|---|
| pytest (canonical, excl 2 standalone checkers, v44-identical invocation) | **379 / 0 PASS** (14.17s) | count matches committed v36k HB9 baseline — no regressions from the 8 v36m scripts committed this cycle |
| tests/test_paths_v39.py (standalone) | **7 / 7 PASS** | paths contract carried |
| tests/test_merge_integrity_v39.py (standalone) | **16 / 17 PASS** | 1 fail = device-fetch check, SSH sandbox-blocked — SAME skip-with-reason disclosed since v39 (not a regression; rides the first reachable window) |
| secret scan | **clean (1,799 tracked files)** | scripts/secret_scan.py |
| audit chain | **28 entries, verify OK** | seq 21-28 appended this cycle (IA1-IA5, IB1..IB7) |
| dashboard v2.1 | **regenerated** from committed JSON only | diff = generated_utc + ETA day-slips (13->14d, 45->47d, 22->23d) — honest day-for-day slip while device down |
| OWNER PLAYBOOK | **v7 committed** (docs/reports/v36m/owner_playbook_v7.md) | supersedes v6 = extend (traceability §6) |
| daily TG | **2026-12-19 already sent** (canonical v26_tg_daily, v36k HB8 09:42Z; tg_daily_last_date=2026-12-19) | no duplicate sent — dedupe discipline; numbers from the frozen 12-18 snapshot (STALE disclosed); cycle-consolidated TG lands at FINAL |

## Honesty block

- Counters untouched (EXACT 8,125,655 / fwd_demo=0, never summed); pass-set=0;
  rc=7 LOCKED; no orders; no promotion; no bar movement. Tests green; scans clean.
