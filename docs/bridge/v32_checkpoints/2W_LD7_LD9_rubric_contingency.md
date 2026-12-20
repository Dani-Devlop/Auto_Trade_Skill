# 2W LD7-LD9 — RUBRIC RECOMPUTE + DAY-30 CONTINGENCY + DECISION SUPPORT

Generated: 2026-12-20T08:55Z.

## LD7 RUBRIC RECOMPUTE (R54 no-inflation)

- Canonical base: v313k rubric (post 77.0, target band 80-85 per owner words
  TARGET 80-85%).
- 2W recompute artifact: data/forward/reports/v321_rubric.json — **post 77.0
  UNCHANGED**; weights 100 asserted; NO component unlock is sandbox-side.
- 2W evidence recorded as LINEAGE (does NOT move scores, honest):
  - candidate-surface (already 1.00): +3 Track AG cells (LB1, spec sha16
    9b38e6680cbc206b, UNBOUND).
  - data-integrity: 1.00 re-verified (pytest 463/0, secret scan CLEAN, audit chain
    verified seq 66-72).
  - promotion: refuse re-affirmed at 10k MC (LC6) — promotion pipeline unchanged.
  - demo-execution / live-readiness / owner-product: refreshed artifacts (MOCK 5/5,
    dashboard v3.3, playbook v11+2W, briefs) — component scores unchanged (the
    unlocks are the device-side items, disclosed).
- OWNER BAND NOT REACHED — missing+plan (verbatim, carried):
  1. SINGLE blocker: OWNER ROTATE/redeploy (Railway Redeploy OR source=deploy/Dockerfile
     KEEP /root) => infra 0.40->1.00 = **+6.0 => 83.0 IN BAND**.
  2. then soak+accrual+auto-fire (+3.0 forward-evidence) and REAL-DEMO shadow sustained
     (+4.95 demo-execution) => 91.0.
  3. then fire-drill (+3.0 readiness) + dashboard wiring (+1.0 owner-product) => 94.95
     ceiling (data-integrity COMPLETE at 1.00).
  All six open components are DEVICE-SIDE — no sandbox inflation possible.

## LD8 DAY-30 CONTINGENCY (2027-01-11)

- Honest-zero ladder carried VERBATIM (4 rungs, FA8/783d81d/v36k/v36m lineage; see
  docs/decision_briefs/when-to-accept-honest-zero.md):
  1. CONTINUE (default) — accrual continues while any gate event is pending.
  2. EXTEND — owner may extend the window (RAISE FORWARD N).
  3. ACCEPT_HONEST_ZERO — counters frozen as the honest record; research archive;
     no promotion; campaign closes honestly.
  4. PIVOT — owner may authorize new hypothesis classes (AUTHORIZE NEW HYPOTHESIS).
- Day-for-day slip disclosed: forward_start 2026-12-12T16:53:54Z; day-30 = 2027-01-11;
  device dark days (45.5h+ at 2W open) push every gate ETA day-for-day (gate monitor
  note verbatim). Mechanical day-30 scorecard template carried (v39.1 AE10).

## LD9 DECISION SUPPORT (forks; defaults in force)

| Fork | Default until owner word |
|---|---|
| ROTATE vs REBUILD | Either resolves the single infra blocker; owner dashboard action (R62) |
| ACCEPT_HONEST_ZERO at day-30 | Not fired (day 8 of 30 elapsed, device-dark days excluded from accrual) |
| RETIRE F | Not fired — F stays accruing, no DD breach, no n>=30 cross |
| PROMOTE any track | Blocked: pass-set=0 + no n>=30 live cross (R50) |
| Portfolio sizing | REFUSE stands (ruin gate, 10k MC) — R53 build-only |
| New hypothesis classes (LB2 regime variants) | Need AUTHORIZE NEW HYPOTHESIS — not self-granted |
| RAISE FORWARD N | Owner word only |
| STOP CAMPAIGN | Owner word only — campaign stops after 2W cycle-1 regardless |

No decision beyond the ruin default is taken autonomously (R25/R26/R50 carried).
