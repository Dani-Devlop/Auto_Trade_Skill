# PHASE 3L (v33) — 3L_IH1..IH6 — GATE MONITORING + FIRST-CONFIRM STATUS + CONTINGENCY

Generated: 2026-12-20T09:52:00Z. Owner word: `FIRST-CONFIRM DELIVERY`.
Artifact: `data/forward/reports/v313l_gate_distances.json` (refreshed this cycle;
monitor `scripts/v313l_gate_monitor.py`).

## IH1/IH4 — GATE-FIRE MONITORING + DISTANCES (R50 fire-on-live-cross only)

- Device dark **47.01h** at refresh => zero live accrual while dark; **NO GATE
  FIRED** (0 cells at live n>=30). No CONFIRM => no PROPOSE (R50/R25); no REJECT
  applied (A pre-staged switch verified; fires ONLY at the live n>=30 checkpoint).
- Distances (n -> dist=30-n; ETAs are DEVICE-ACTIVE days, day-for-day slip while
  dark): A-017853 n=11 dist=19 (~9.9 active days at 1.92/day); E-024378 n=5
  dist=25; H34-001 n=2 dist=28; F-003/F-005 n=2 dist=28 (x2); K-001 n=1 dist=29;
  remaining 10 cells n=0 dist=30. Track Y n=0 across all 59 cells (UNBOUND —
  zero counted impact until device deploy + bind observed, lesson-26).
- Honest ETA: with the device dark, ETAs slip day-for-day; A-017853 remains the
  nearest gate (~10 active days after resumption) — and it is PRE-STAGED
  auto-REJECT (DD-breach), so a fire there is a retirement event, not a promotion.

## IH2 — FIRST-CONFIRM DELIVERY STATUS

No gate crossed n>=30 live => no dossier fire. The pre-built dossier machinery
(3M IA3/ID2 + v45_dossier_build.py) remains armed; H34-001 PROPOSE-on-CONFIRM
ready. Delivery will fire on the live cross only (R50); await device accrual.

## IH3 — ON A REJECT (armed, unchanged)

Pre-staged A-017853 auto-REJECT (v39.1, DD-breach): on the live n>=30 checkpoint
the pre-declared predicate applies retirement VERBATIM (remove A3, freeze
counters) via `scripts/v44_gate_actions.py ACTION A_REJECT` — state-side switch
only; the monitor never pre-applies verdicts.

## IH5 — DAY-30 CONTINGENCY (2027-01-11) — ladder carried verbatim (3K IA12)

- RUNG1 (default): continue counted tracks; research stopped; acceptance criteria
  per brief 4. RUNG2: ACCEPT_HONEST_ZERO closes the campaign with the honest-zero
  ledger. RUNG3: owner extends (RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS — new
  pre-reg cycle R13/R46). RUNG4: owner pivots (RELAX words are OWNER-ONLY, R10/R25).
- Day-for-day slip: while dark, gate ETAs slip day-for-day; ladder dates hold
  unless the owner re-baselines.

## IH6 — DECISION FORKS (restated; agent defaults in force — no decision beyond
## ruin default)

1. Device recovery: DEPLOY REBUILD (deploy/Dockerfile via Railway dashboard, KEEP
   /root) vs ROTATE NOW — OWNER dashboard action; harness verifies either.
2. Promotion: PROMOTE RELAXED / RELAX WR40 / RELAX RR15 — owner-only; defaults stand.
3. Demo execution: CONNECT MT5 (after pass-set>0) — owner-only (R49/R11).
4. Live: TINY-SIZE-ACK then CONNECT LIVE / AUTONOMOUS LIVE — owner-only (R53).
5. Honest zero: ACCEPT_HONEST_ZERO — owner-only.
6. Forward N: RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS — owner-only.
7. Stop: STOP CAMPAIGN — owner-only.

Counters EXACT 8,125,655 / fwd_demo=0 / never summed; pass-set=0; no orders.
