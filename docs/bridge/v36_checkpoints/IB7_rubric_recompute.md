# PHASE 3K (v36) MASSIVE — IB7 RUBRIC RECOMPUTE (cycle-1)

generated_utc: 2026-12-19T12:08:00Z
Rubric: data/forward/reports/v36m_rubric.json; validator:
scripts/v36m_rubric_score.py --check. Supersedes v36k-HB8 rubric (72.0 -> 75.0).

## Result: pre 75.0 -> post 76.0 — BELOW owner TARGET band 80-85 (honest)

```
weights sum: 100 OK
pre 75.0% -> post 76.0% | owner TARGET band 80-85%
in band: False
```

## Evidence-backed change (the ONLY bump; R54)

- **promotion pipeline 0.80 -> 0.90 (+1.0 pt)**: dossier coverage COMPLETED 9/9
  (A/B/E/H34/K/T/T2/F/G) with NEW committed dossiers A/B/G + docs/dossiers/README.md
  index (statuses + R50 action table + activation chain) — IB6 b074bce.
- Components WITHOUT new evidence stayed at v36k values (explicitly no-bumped, evidence
  enriched only): infra 0.40 (OWNER DEPLOY pending), forward-evidence 0.80 (device
  soak pending), demo-execution 0.40 (REAL-DEMO pending; MOCK re-verified IB5),
  live-readiness 0.80 (fire-drill pending; methodology enriched by IB3 10k MC + IB4
  S5/S6), data-integrity 0.90 (no new pytest this cycle), owner product 0.90 (audit
  chain 20->27, dashboard regen lands in IB8).
- candidate-surface stays 1.0 with validation strength disclosed: 770 mined variants
  across 4 cycles, 3 consecutive honest zeros (N=150+120+500+444), all prereg-first
  BH-FDR family-wide.

## Missing list + plan (verbatim from validator)

- Single blocking dependency: **OWNER DEPLOY of the rebuild** (infra 0.40->1.00 =
  +6.0 pts -> **82.0% IN BAND 80-85**).
- Then device-side pendings (soak verify, fire-drill, selfcheck, dashboard wiring) =
  +8.0 pts -> 90.0%; REAL-DEMO sustained record -> up to +5.0 pts -> 95.0%.
- R54: no component bent upward to fake the band; the band is reachable ONLY through
  owner-executed device actions.

## Honesty block

- No orders; counters untouched (EXACT 8,125,655 / fwd_demo=0, never summed);
  audit chain 27 entries verified; no promotion (R25); no bar movement (R10).
