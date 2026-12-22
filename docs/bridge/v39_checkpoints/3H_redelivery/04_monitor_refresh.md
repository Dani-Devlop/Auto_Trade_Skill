# 04 — MONITOR REFRESH + INTEGRITY (mission items 5/6)

## Gate-fire monitor (item 5) — refreshed, NO FIRE

Tool: scripts/v313l_gate_monitor.py (canonical).
Evidence: data/forward/reports/v313l_gate_distances.json (regenerated).

Monitor header: "device dark 99.3h; last data 2026-12-18T10:42:25Z".

| Cell | n | dist to live n>=30 | ETA (device-active-day rate) |
| --- | --- | --- | --- |
| V10-017853 (Track A) | 11 | 19 | ≈2026-12-31 [PRESTAGED-REJECT armed] |
| V10-024378 (Track E) | 5 | 25 | ≈2027-01-19 |
| TRACKF-003-PEF-CHFJPY | 2 | 28 | ≈2027-01-05 |
| TRACKF-005-PEF-USDJPY | 2 | 28 | ≈2027-01-05 |
| TRACKH34-001-REGDIV-XAGUSD | 2 | 28 | ≈2026-12-30 |
| TRACKK-001-ML-SHORT-XAUUSD | 1 | 29 | ≈2027-01-08 |
| all others | 0 | 30 | rate 0 -> n/a |

- NO FIRE: 0 cells at live n>=30; day-for-day ETA slip while dark continues.
- R50: fire-on-live-cross only; no verdicts pre-applied; A pre-staged
  auto-REJECT fires ONLY at the live n>=30 checkpoint.
- No CONFIRM => no PROPOSE (R50/R25 dossier machinery armed, unused).

## Integrity (item 6)

- Canonical pytest: **488 passed / 0 failed** (242s). Invocation note: suite
  scoped to tests/ with the TWO STANDALONE v39.1 scripts excluded
  (--ignore=tests/test_merge_integrity_v39.py --ignore=tests/test_paths_v39.py):
  both carry module-level sys.exit() and are designed to run standalone
  (collecting them under pytest aborts the run — they are not pytest modules).
- Standalone paths check: **7/7 PASS** (python3 tests/test_paths_v39.py).
- Merge integrity (python3 tests/test_merge_integrity_v39.py):
  **UNRUNNABLE_DEVICE_DARK** — it runs over the sha-verified /tmp/v37fetch,
  which is pulled from device /root/forward_state (v37_fetch_state.py). Device
  dark => fetch cannot be refreshed; substituting the stale v32 fetch was
  REFUSED (R51 honesty over green checkboxes). Honest pending, disclosed.
- Production check v2: **31/31 PASS** (device-gated pending: 1).
- Production check v313l: **21/21 PASS** (device-gated pending:
  shadow:rc7-locked — honest).
- Rubric canonical v321_rubric_2w: **77.0 UNCHANGED** — R54 recompute-as-no-op
  (zero new counted evidence: device dark; sandbox arm earns no rubric credit).
  Band reconciliation carried (KEEP BAR): message floor 80-85 is a subset of
  the effective 85-90; 77.0 is below both floors; honest ladder unchanged:
  OWNER ROTATE +6.0 => 83.0 (crosses the 80-85 floor); + device soak/accrual
  => 86.0 IN BAND (85-90); + REAL-DEMO shadow sustained => 90.95; ceiling
  94.95. The message target "77 -> 80 after shadow" is NOT claimed as met —
  no evidence path exists while the device is dark.
- Dashboard: rebuilt via canonical v45_dashboard_build ->
  docs/bridge/dashboard_v2/index.html (consumes fresh shadow summary n=47;
  mission label "v2.2" reconciled: canonical build is the v2 family file).
- Playbook: v14 -> v15 (section 10 addendum, this cycle).
- Secret scan: re-run at audit time (see 99 + v52 audit tool output).
