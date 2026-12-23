# VF DEMO/LIVE READINESS + TRUST LADDER — v48 cycle-1 (MAINTAIN)

## VF1 ACTIVATION PACKAGE — LOCKED (carried, manifest refresh)
- Order/risk/sizing/journal/reconcile modules LOCKED (v47.1 UC1 hardening:
  idempotency/retry/partial-fills/rejects + sizing/heat-cap/vol-target);
  scripts present: v43_demo_activation.py + v47.1 hardening tests
  (test_v471_order_hardening.py 12, test_v471_sizing.py 11 — GREEN in the
  617/0 canonical run). MANIFEST: unchanged this cycle (no code changes to
  order paths; pass-set=0 rc=7 LOCKED unchanged).

## VF2 MOCK REHEARSAL — evidence refreshed
- v36k rehearsal tooling re-invoked; committed evidence
  data/forward/demo_rehearsal_v36k/rehearsal_summary.json (halt-fire dd 18.96%
  -> halt -> entries blocked after halt 1 -> flatten ORDER_CLOSE in journal;
  invariants: journal chain verified, no-order-after-halt TRUE, every-order-has-
  risk-approval TRUE, mode_all_mock TRUE, forward_counters_touched FALSE).
- rc=7 live re-check this cycle: 0 ATS_* order env vars present (verbatim
  probe) — any order env makes the executor refuse rc=7 (V8 guard).

## VF3 DEMO RUNBOOK + OWNER BRIEF — v48 addendum
- First-confirm requirements (R124): n>=30/cell + ALL frozen gates on LIVE
  counters, then dossier+PROPOSE only. Currently NO track qualifies (VB1
  distances: A n=21 dist 9; H34 n=9; AJ n=0 bound; AC/AD/AG n=0 UNBOUND).
- AUTONOMOUS DEMO gate state: NOT AVAILABLE (pass-set=0 AND first-confirm NOT
  met AND no rung1 owner word). TINY-SIZE ladder rungs UNCHANGED (R111).
- New-bound cells this cycle: AJ 9 (bound 15:05:37Z, owner word). AK 29 staged
  INERT (binding requires owner word).

## VF4 LIVE CHECKLIST + CAPITAL + COMPLIANCE + LATENCY/SLIPPAGE — LOCKED (carried)
- v47.1 UD artifacts stand; no changes this cycle. Broker demo spread feed
  live (BROKER_DEMO); account snapshot staleness disclosed in VA3.

## VF5 TRUST LADDER (R111) — explicit rung table
- rung0 (shadow sustain + positive expectancy): LEG-24H MET; leg-100 82/100 at
  15:27Z accruing 6.50/h (ETA ~2.8h); expectancy honest NEGATIVE (-0.17R) —
  rung0alfa leg NOT satisfied (machinery-test accrual, R52) — disclosed; no
  rung promotion possible on negative expectancy (honest).
- rung1 AUTONOMOUS DEMO: requires pass-set>0 + first confirm + owner word —
  NOT met (all three legs closed).
- rung2 TINY-SIZE: requires >=100 demo trades positive + DD<=cap + slippage in
  bounds + owner TINY-SIZE-ACK — NOT met.
- rung3 SCALE: requires >=300 live trades positive + owner word — NOT met.
- NO AUTO-ADVANCE (tested: test_v471_trust_ladder.py 9 GREEN).
