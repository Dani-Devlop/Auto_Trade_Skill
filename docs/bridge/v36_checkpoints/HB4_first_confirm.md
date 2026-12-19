# HB4 FIRST-CONFIRM DELIVERY — gate status: NOT FIRED (distances + honest ETA)

Phase 3K (v36) · 2026-12-19 · R50 (gates fire ONLY on live cross; never
pre-applied) · R25 (no auto-promotion)

## Verdict: NO gate fired — no dossier delivery due; distances + ETA below

Basis: last committed device snapshot `counters.json` (generated_utc
**2026-12-18T10:29:30Z** — device down 23h+ per HB0, so these counts are
frozen; accrual resumes after owner deploy).

## Distances to the n>=30 checkpoint (per cell)

| Cell | Gate class | n | remaining | observed cadence | ETA @ cadence | ETA + downtime slip |
| --- | --- | --- | --- | --- | --- | --- |
| A-017853 | auto-REJECT (pre-declared v39.1, DD-breach) | 11 | 19 | 1.92/d | 2026-12-28 | 2026-12-29 |
| H34-001-REGDIV-XAGUSD | CONFIRM (FULL B6 bundle) | 2 | 28 | 3.37/d (tiny-n, noisy) | 2026-12-26 | 2026-12-27 |
| F-003-PEF-CHFJPY | CONFIRM (FULL B6 + C3 PBO) | 2 | 28 | 1.92/d | 2027-01-01 | 2027-01-02 |
| F-005-PEF-USDJPY | CONFIRM (FULL B6 + C3 PBO) | 2 | 28 | 1.92/d | 2027-01-01 | 2027-01-02 |
| K-001-ML-SHORT-XAUUSD | CONFIRM (FULL B6 + C3 + R14) | 1 | 29 | 1.69/d | 2027-01-04 | 2027-01-05 |
| E V10-024378 | CONFIRM (FULL B6, N_confirm PSR) | 5 | 25 | 0.87/d | 2027-01-16 | 2027-01-17 |

Notes (honest):
- H34 cadence is computed over 0.59 elapsed bound-days on n=2 — statistically
  meaningless; the FA5 committed estimate (~12-30) and the observed-cadence
  figure (12-26) form the honest band 12-26..12-30, regime-dependent.
- Every ETA slips **day-for-day** while the device stays down; accrual is
  frozen at the 2026-12-18T10:29:30Z snapshot until the rebuild lands.
- A-017853's n>=30 event is the **pre-declared auto-REJECT** (v39.1: DD-breach
  evidence → retire cell mechanically), NOT a promotion gate — when it fires
  the cell retires; no dossier delivery results from it.
- H34-001 is the closest TRUE confirm candidate. If its n>=30 checkpoint is
  reached AND the full gate bundle passes (P1 SPRT bounds, DD15, PF>1.2,
  ruin<1% real tail, v37 AC4 stress, FULL B6, n>=30), the first-confirm
  delivery executes automatically per the pre-staged H34 confirm package
  (FA4/R50: auto-dossier + PROPOSE to owner; never auto-promote; awaits owner
  word CONNECT MT5).

## Delivered now (no gate fire)

- This distances/ETA report (TG + checkpoint).
- The 6 prebuild dossiers (v45.1 GB5, commit 9671a9b) remain ready for
  instant data-substitution delivery on confirm — nothing invented.
- Owner brief for the eventual CONNECT MT5 decision already committed
  (v45.1 GB6 briefs + playbook v6): what CONNECT MT5 does (demo order
  enablement after pass-set>0), risks (honest-zero probability, demo-sizing
  rungs), runbook (T1-T7 chain).
