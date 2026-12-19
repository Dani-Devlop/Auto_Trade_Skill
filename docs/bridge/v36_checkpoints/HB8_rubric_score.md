# HB8 — RUBRIC RECOMPUTE (PHASE 3K v36k) — HONEST RESULT: POST 75.0%, BELOW TARGET BAND 80-85% (MISSING LIST + PLAN ATTACHED)

- Status: COMPUTED + VALIDATED (`scripts/v36k_rubric_score.py --check` exit 0; weights sum 100 OK)
- Rubric: `data/forward/reports/v36k_rubric.json` (supersedes v45.1-GB7 rubric 53.0 -> 72.0)
- Dashboard regenerated to read the v36k rubric (docs/bridge/dashboard_v2/index.html)
- R54: no inflation — every bump is enumerated with committed evidence; components WITHOUT new evidence stay at v45 values.

## Score (verbatim)

**pre 72.0% -> post 75.0%** | owner TARGET band 80-85% | **in band: FALSE**

## Deltas vs v45 (evidence-tied)

| component | w | v45 | v36k | delta evidence |
|---|---|---|---|---|
| infra durable+supervised | 10 | 0.40 | 0.40 | UNCHANGED — OWNER DEPLOY pending (GB8 runbook committed; SSH egress-blocked R51) |
| data-integrity+regression | 10 | 0.80 | **0.90** | tests 374→379 (HB5 suite 5/5); HB2 parity harness (150-variant, exit-1 on drift); HB1 grid assertion; HB4 deterministic recompute; HB7 chain verifier |
| candidate-surface | 15 | 1.00 | 1.00 | UNCHANGED — 41 enqueued cells ≥ 8 target; HB1 added 150 validated variants with disclosed ZERO (R45) |
| forward-evidence pipeline | 15 | 0.80 | 0.80 | UNCHANGED — device soak; audit child committed but not yet in device pipeline |
| promotion pipeline | 10 | 0.80 | 0.80 | UNCHANGED — no live confirm event yet |
| demo-execution proven | 15 | 0.33 | **0.40** | HB5 END-TO-END MOCK rehearsal PASSED (chain + kill-switch flatten + rc=7 refusal, tests 5/5); REAL-DEMO sustained record STILL PENDING_DEVICE_RUN and NOT claimed |
| live-readiness package | 15 | 0.80 | 0.80 | UNCHANGED — HB5 rehearsal is MOCK; device fire-drill NOT substituted (no inflation) |
| owner product | 10 | 0.80 | **0.90** | dashboard v2.1 (risk gauges/audit tail/LOCKED panel) + 5 formal briefs + HB7 audit trail (R61) delivered |

## HB8 fallback: missing components + plan (verbatim from validator)

| component | unlock | pts |
|---|---|---|
| infra 0.40→1.00 | OWNER word REBUILD NOW → device deploy per GB8 runbook → GA0 10-assertion verify | +6.0 |
| forward-evidence 0.80→1.00 | post-rebuild device soak verify (shadow/kill_switch/reconcile/audit children supervised) | +3.0 |
| promotion 0.80→1.00 | first live confirm event → auto-dossier + PROPOSE on device (R50/R25) | +2.0 |
| demo-execution 0.40→0.73 | REAL-DEMO sustained record ≥24h or ≥50 signals on REAL broker demo quotes | +4.9 |
| live-readiness 0.80→1.00 | device fire-drill: KILL file → alert → executor halt → clear (GB8) | +3.0 |
| data-integrity 0.90→1.00 | device-side selfcheck on rebuilt container | +1.0 |
| owner product 0.90→1.00 | device dashboard regeneration wiring post-deploy | +1.0 |

Single blocking dependency: **OWNER DEPLOY of the rebuild** (+6.0 → 81.0% = in band) unlocks device pendings (+8.0 → 89.0%) and the REAL-DEMO run (up to +5.0 → 94.0%). The band is reachable ONLY through owner-executed device actions; the rubric was not bent upward to fake it (R54).

## Honesty

No fabrication; every fraction tied to committed artifacts; forward counters untouched; pass-set=0; no orders (R1).
