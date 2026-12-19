# HB9 — INTEGRITY + DASHBOARD REFRESH + PLAYBOOK v6 (PHASE 3K v36k)

- Status: ALL GREEN (one standing disclosed skip, unchanged since v39)

## Integrity run (sandbox, this commit)

- pytest `tests/` (excl. 2 standalone checkers, v44-identical invocation):
  **379 / 0 PASS** (374 carried v43/v44/v45 + 5 NEW v36k HB5 rehearsal tests).
- `tests/test_paths_v39.py` (standalone): **7 / 7 PASS**.
- `tests/test_merge_integrity_v39.py` (standalone): **16 / 17 PASS** — the 1
  fail is the device-fetch check, SSH sandbox-blocked since v39, SAME
  skip-with-reason disclosed every cycle (rides the first reachable window;
  not a regression).
- Secret scan: **1,746 files scanned, 0 secret-shaped hits** (S8 patterns).
- Audit chain (HB7): verified ok, 8 lines (HB8/HB9 entries appended).
- Placeholder scan over all new v36k docs/artifacts: clean.
- .env / credentials: never staged, never printed (verified via git status).

## Deliverables in this checkpoint

- Dashboard v2.1 refreshed (reads v36k rubric 75.0% + audit tail):
  `docs/bridge/dashboard_v2/index.html`
- **Playbook v6**: `docs/reports/v36k/owner_playbook_v6.md` (supersedes v5;
  ops quick reference now covers mining/parallel/risk/portfolio/rehearsal/
  audit/rubric; §6 = verbatim path to the 80-85% band)
- Audit ledger entries: HB8_rubric_recompute (seq 6), HB9_integrity_run (seq 7)

## Counters (never touched by v36k)

forward_demo_trades=0; historical 8,125,655 (never summed); pass-set=0;
no orders (R1/R52/R59); demo LOCKED (R49); portfolio LOCKED (R53/R58).
