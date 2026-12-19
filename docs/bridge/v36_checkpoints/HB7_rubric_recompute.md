# HB7 RUBRIC RECOMPUTE — cycle-1 final pass verification

Phase 3K (v36) · 2026-12-19 · R54 (evidence-backed, no inflation) · R59-owner
target 80-85%

## Result: 75.0% — BELOW the 80-85 band by 5.0 points (honest, unchanged)

`/usr/bin/python3 scripts/v36k_rubric_score.py --check` re-run at HEAD
(commit 80ea199 basis): weights sum 100 OK; pre 72.0 → post **75.0**; in-band
False. Identical to the rubric committed in the same cycle's recompute
(`HB8_rubric_score.md` — NOTE: that file carries the DRAFT mission numbering
used by the earlier same-day pass; this message's numbering places rubric at
HB7. Same evidence, same verdict, no double counting).

## Evidence-tied bumps already credited this cycle (unchanged)

- data-integrity 0.80 → 0.90 (tests 374→379, HB2 parity harness,
  HB1/HB4 deterministic assertions)
- demo-execution 0.33 → 0.40 (HB5 END-TO-END MOCK rehearsal + live rc=7
  refusal; REAL-DEMO record NOT claimed — today's HB5 re-run + tamper
  negative control strengthen the proof but do NOT create the REAL-DEMO
  evidence class, so no further bump: R54)
- owner product 0.80 → 0.90 (dashboard v2.1 + 5 briefs + audit trail R61)
- infra / forward / promotion / live-readiness / surface: UNCHANGED without
  new device evidence (today's deltas are all sandbox-side or disclosures).

## Missing list + plan (validator verbatim)

| Component | w | now → full | pts | unlock |
| --- | --- | --- | --- | --- |
| infra durable+supervised (rebuild deployed+verified) | 10 | 0.40→1.00 | +6.0 | OWNER deploy per GB8 runbook → GA0 10-assertion verify |
| forward-evidence pipeline | 15 | 0.80→1.00 | +3.0 | post-rebuild device soak verify |
| promotion pipeline (auto-dossier+proposal) | 10 | 0.80→1.00 | +2.0 | first live confirm event (R50/R25) |
| demo-execution proven (shadow track record) | 15 | 0.40→0.73 | +4.9 | REAL-DEMO sustained record ≥24h / ≥50 signals |
| live-readiness package | 15 | 0.80→1.00 | +3.0 | device fire-drill (KILL → alert → halt → clear) |
| data-integrity+regression | 10 | 0.90→1.00 | +1.0 | device-side selfcheck on rebuilt container |
| owner product | 10 | 0.90→1.00 | +1.0 | device dashboard regeneration wiring |

**Single blocking dependency: OWNER DEPLOY of the rebuild** — infra +6.0 →
81.0% (IN band); then device pendings +8.0 → 89.0%; REAL-DEMO run → up to
94.0%. The band is reachable ONLY through owner-executed device actions; no
component was bent upward to fake the band (R54).
