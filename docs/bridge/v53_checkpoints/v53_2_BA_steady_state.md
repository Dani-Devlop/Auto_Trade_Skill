# v53.2 BA1-BA6 — STEADY-STATE ACCRUAL + GATE + FIRST-CONFIRM + A-REJECT + DOSSIER v5

Measured 2026-12-24T15:48-16:45Z on the LIVE device state (composition 338; executor healthy; counters
fwd=22 res=116 demo=0; historical 8,125,655 never summed; forward_start 2026-12-12T16:53:54Z).

## BA1 ACCRUAL (R114/R146/R147) — FORWARD signals/day measured (NOT shadow)

- Forward signals = COUNTED cell accrual events (cells_v14.jsonl live tail; NOT the shadow inbox, which is
  a separate namespace per R52).
- Campaign-average forward rates (n / 11.961 days, per-cell, honest single-estimator):
  A-017853 22 → **1.84/day**; K-002 16 → 2.36/day active-window (canonical monitor; 1.34/day campaign-window);
  H34-001 9 → 1.32/day (active-window); E-024378 9 → 0.75/day; F-001 7 → 0.96/day; F-003 4 → 0.55/day;
  F-002 3 → 0.41/day; F-005 2 → 0.28/day; E-023912 3 → 0.25/day; V10-017900 3 → 0.25/day; E-002209 1 → 0.08/day;
  AJ-001/003/004 + AO-007 + P-001: 1 each; CS 18 cells: n=0 (bound 14:01:14Z today; first CS signals awaited);
  AS/AT/AU: n=0.
- Window deltas 14:58Z→15:48Z (second measurement point): A +1, K +1, E-024378 +1, E-023912 +1 → live accrual
  active at ~1-2/cell/hour peaks; single-window rates NOT annualized (disclosed).
- Shadow (UNCOUNTED, R52) context from AA2: 266 (12-22) → 299 (12-23) → 7,774 by 14:56Z (12-24, bind-wave
  dominated) — NEVER compared with or added to forward counters (separate namespace; verbatim disclosure).
- Artifact: data/forward/reports/v53_2_gate_distances.json (rates + distances + ETAs; counters verbatim).

## BA2 GATE DISTANCES + ETA (R152) — per-ACTIVE-cell to n>=30, honest ETAs

- Canonical monitor re-run (v313l_gate_monitor.py --resume 2026-12-12): distances per 5-track window:
  A-017853 n=22 dist=8 rate=1.84/d; K-002 n=16 dist=14 rate=2.35/d; H34-001 n=9 dist=21 rate=1.32/d;
  E-024378 n=9 dist=21 rate=0.75/d; F-001 n=7 dist=23; F-002 n=3; F-003 n=4; F-005 n=2; E-023912 n=3;
  V10-017900 n=3; E-002209 n=1; A-017850/V10-005713/V10-016567/F-004 n=0. **0 active@30** (retired excluded:
  C V10-019296/V10-022762, K-001 — counters frozen, never rewritten; B pool RETIRED owner word v38,
  frozen at n=35, NOT in the counted verdict accounting).
- Honest ETAs (dist / active-window rate, from 2026-12-24T16:00Z): A-017853 ≈ **2026-12-29** (4.4d);
  K-002 ≈ **2026-12-30** (6.0d); H34-001 ≈ 2027-01-09 (15.9d); E-024378 ≈ 2027-01-21 (28d); others lower
  rates → longer/UNOBSERVABLE (rate < 0.02/day ⇒ eta n/a; disclosed).
- NOTE (honest): the canonical monitor's printed ETA dates use its own bound-date arithmetic (lower-bound
  quirk, e.g. prints 2026-12-16 for A); the ETAs above are recomputed from NOW with the same rates.
- Supplementary (full-composition scan, all 338 scenarios): W/V counted-family staging cells ALSO accrue —
  V10-022775 n=19 dist=11 (~1.59/day), V10-019311 n=14, V10-022785 n=14, V10-019282/83 n=11, V10-019305 n=10
  (campaign-average rates; these are outside the canonical 5-track monitor windows; their per-cell n>=30 +
  FULL B6 gates apply unchanged at live cross; included for honesty, no verdict pre-applied R50).

## BA3 PREBUILT DOSSIERS — carried, NO-PROMOTE

- All-track dossiers remain PREBUILT NO-promote (ZC2 v52.1 + v53 AB2; builder v45_dossier_build.py).
- AS/AT/AU/CS dossier content = staging spec + bind pin + zero counters (n=0; dossier unlocks at n>=30).

## BA4 FIRST-CONFIRM (R124/R142) — ABSENT (honest, time-bound)

- 0 active@30 on LIVE counters → NO cell qualifies → NO dossier+PROPOSE fired this cycle.
- Honest ETA to FIRST possible confirm: nearest candidate that is NOT pre-staged-rejected = **K-002
  (dist 14, ~6.0d → ≈2026-12-30)** IF all frozen gates + positive expectancy + DD<=cap hold at crossing;
  A-017853 (dist 8, ≈2026-12-29) will execute its PRESTAGED-REJECT at the n>=30 checkpoint instead (below).
- first-confirm remains ABSENT ⇒ AUTONOMOUS DEMO BLOCKED (BG0/BG13).

## BA5 A PRESTAGED-REJECT — ARMED, NOT CROSSED (R50)

- A-017853 (V10-017853): n=22 (was 21 at 14:58Z), dd 28.25% staged; n>=30 NOT crossed (dist 8).
  Pre-staged verdict NEVER pre-applies (R50); at the n>=30 live checkpoint it executes verbatim
  (retire+freeze) if the staged rejection still holds. Ledger V10-017853.npz intact.

## BA6 TRUST DOSSIER v5 refresh (R130/R153) — DELIVERED, verdict CHAIN UNMET

- AB5 dossier v5 carried + refreshed THIS cycle with: (1) AA1 backfill provenance (per-file sha256; fetch
  instant 14:18:02Z; provenance committed); (2) gap-guard honesty (R164: 5 principled hotfixes; this cycle's
  alignment re-probe: intraday 28/87,414 off-grid = PRE-EXISTING v51-upload rows, AA1-window rows 0 off-grid;
  d1 4,448 off-grid = disclosed Yahoo session-open semantics); (3) ACCEL measurements (AA2 verbatim);
  (4) BG0..BG12 PRE-DEMO gate results (see BG checkpoint).
- Verdict: **CHAIN UNMET** — required for demo only when BG0..BG12 all pass + owner word. owner-accept flag:
  NOT SET (owner word required).
