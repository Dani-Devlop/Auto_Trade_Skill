# v53 AB1-AB4 — GATE MONITOR + PREBUILT DOSSIERS + FIRST-CONFIRM + A REJECT

## AB1 gate distances + honest ETA (R152) — measured 2026-12-24T14:58Z, verbatim counters

| track | cell | n | dist→30 |
|---|---|---|---|
| A | V10-017853 | 21 | 9 |
| K | TRACKK-002-ML-XAUUSD | 15 | 15 |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 9 | 21 |
| G | TRACKG-001-ML-XAUUSD | 8 | 22 |
| E | V10-024378 | 8 | 22 |
| F | TRACKF-001-EWMAC-EURJPY | 7 | 23 |
| G | TRACKG-002-ML-XAGUSD | 5 | 25 |
| F | TRACKF-003-PEF-CHFJPY | 4 | 26 |
| A | V10-017900 | 3 | 27 |
| F | TRACKF-002-PEF-AUDJPY | 3 | 27 |
| E | V10-023912 | 2 | 28 |
| F | TRACKF-005-PEF-USDJPY | 2 | 28 |
| AJ | TRACKAJ-001/003/004 | 1 each | 29 |
| E | V10-002209 | 1 | 29 |

- **0 active@30** (retired excluded: C V10-019296/V10-022762, K-001 per R99/R107 owner-worded DD-breach
  rejections; counters frozen).
- Honest ETA: **A n=21→21 over 24h = 0/day → ETA UNOBSERVABLE**; **H34 n=8→9 = 1/day → ETA ≈ 21 days**;
  all other cells single-point → per-cell signals/day instrumented from the next cycle (ETA UNOBSERVABLE until
  2 points; disclosed). CS/AS FX cells: n=0 (bound today; signals await).
- Per-track totals: fwd=21 res=116; 8,125,655 never summed.

## AB2 prebuilt dossiers — NO-PROMOTE

- All-track dossiers remain prebuilt NO-promote (ZC2 v52.1 artifacts carried; builder v45_dossier_build.py).
- v53 additions: AS/AT/AU/CS get dossiers ONLY when their LIVE counters reach the gate window (n≥30) — currently
  n=0 → dossier content = staging spec + bind pin + zero counters (no promotion semantics).

## AB3 FIRST-CONFIRM (R124/R142) — ABSENT, honest

- 0 active@30 → NO cell qualifies for confirm → NO dossier+PROPOSE fired this cycle (machinery armed:
  gate chain requires n≥30 + all gates + expectancy + DD; any future crossing produces the TG+chat PROPOSE
  automatically per R124). No owner brief for demo (pass-set=0).

## AB4 A PRESTAGED-REJECT — ARMED, NOT CROSSED (R50)

- A-017853 (V10-017853): n=21, dd 28.25% PRESTAGED-REJECT staged; n≥30 NOT crossed (dist 9; rate 0/day).
  The pre-staged verdict NEVER pre-applies (R50); at n≥30 crossing it executes verbatim (retire+freeze) if the
  staged rejection still holds. Ledger exists (V10-017853.npz). Carried from v51.1 ZC4.
