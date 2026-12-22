# 03 — PA7 GATES RESUME (repo-side refresh; device-side resumes at PA6)

Tool: scripts/v313l_gate_monitor.py (canonical).
Evidence: data/forward/reports/v313l_gate_distances.json (regenerated
2026-12-22, monitor header "device dark 101.1h; last data 2026-12-18T10:42:25Z").

The reseeded-counter recompute (PA7 on-device) will be IDENTICAL until the
device re-accrues: repo counters are the authoritative mirror (device counters
frozen at 2026-12-18T10:42:25Z; fresh container has none). Distances:

| Cell | n | dist | ETA (device-active-day) |
| --- | --- | --- | --- |
| V10-017853 (A) | 11 | 19 | ≈2026-12-31 [PRESTAGED-REJECT armed] |
| V10-024378 (E) | 5 | 25 | ≈2027-01-19 |
| TRACKF-003-PEF-CHFJPY | 2 | 28 | ≈2027-01-05 |
| TRACKF-005-PEF-USDJPY | 2 | 28 | ≈2027-01-05 |
| TRACKH34-001-REGDIV-XAGUSD | 2 | 28 | ≈2026-12-30 |
| TRACKK-001-ML-SHORT-XAUUSD | 1 | 29 | ≈2027-01-08 |
| AC25/AD2/AA10/AB1/Y59/etc | 0 | 30 | UNBOUND n=0 (lesson-26; bind at first post-reseed live cycle per R88) |

- NO FIRE: 0 cells at live n>=30. R50 fire-on-live-cross only; no verdicts
  pre-applied; A auto-REJECT armed state-side, fires ONLY at the live n>=30
  checkpoint.
- No CONFIRM => no PROPOSE (R50/R25). On H34/A/F/K/AC CONFIRM post-PA6:
  dossier + PROPOSE, await CONNECT MT5 (owner-gated).
- ETAs slip day-for-day while the outage window remains open
  (2026-12-18T10:42:25Z -> reseed).
