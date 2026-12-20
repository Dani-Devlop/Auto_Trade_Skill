# DECISION BRIEF 1/5 — WHEN TO PROMOTE (owner: Dani-Devlop)

Question: under exactly which conditions does a candidate move from research to forward, and from
forward to demo/live?

## The ladder (verbatim rule lineage; NO step may be skipped)
1. **Mining gate (G1-G5) + multiplicity**: candidate must pass the pre-registered gate ladder —
   G1 per-symbol base (n>=50, WR>=0.55, PF>=1.5, DD<=15%, costs included), G2 pooling (pooled
   n>=200, >=2 symbols), G3 regime coverage (ADX trend>=25 AND range>=25 buckets), G4 OOS
   (70/30 split, n>=60, PF>=1.3, WR>=0.52), G5 multiplicity (sign-flip 1000 shuffles seed
   20261219 + BH-FDR q=0.10 over ALL trials in the family). Verbatim: v45 GB3 / v36k / v36m /
   v383j preregs. NO bar movement (R10) — thresholds never relax to admit a candidate.
2. **Enqueue ≠ promotion (R25)**: an ENQUEUE verdict only STAGES a forward cell (own forward_start,
   UNBOUND until first post-patch device cycle — lesson-26). It grants nothing else.
3. **Forward confirmation**: per-cell n>=30 verdict gate + FULL B6 bar + C3 PBO-aware gate +
   forward SPRT. Historical replays (8,125,655) are NEVER summed with forward counters.
4. **Live cross (R50)**: pre-staged gates fire ONLY when the device live data crosses the
   pre-declared threshold — never pre-applied, never forecast.
5. **PROPOSE**: the gate engine PROPOSEs; the OWNER decides. No auto-promotion (R25).
6. **Demo before live (R11/R49)**: demo activation is LOCKED until rehearsal passes on-device and
   the owner issues CONNECT MT5 with pass-set>0.
7. **Live**: further gated by shadow sustained (>=24h or >=50 signals, R52), fire-drill readiness
   (R53), TINY-SIZE-ACK, and explicit owner words (CONNECT LIVE / AUTONOMOUS LIVE).

## Current state of the ladder (2026-12-19)
- 4 mining cycles: 770 + N=294 (3J, 2 survivors -> U2 staged UNBOUND) + N=24 regime-v2 (0) =
  1,088 variants total; pass-set=0; fwd_demo=0.
- Track U2: staged, UNBOUND, awaiting first device cycle post-deploy.
- Gate events pending: A ~12-29 (auto-REJECT pre-declared v39.1), H34 ~12-30, F ~01-06, K ~01-12.

## Bottom line
Nothing is promotable today. The next ladder step that can move is DEVICE-side: deploy -> executor
cycle -> U2 binds -> accrue toward n>=30. Ask for: DEPLOY REBUILD, then CONNECT MT5.

## Trace
data/battery/v383j_ib1_results.json; docs/preregistration/*.json; inbox/state.json (counters);
docs/bridge/v31_checkpoints/3K_00..IA4; scripts/v313k_regime_ia1.py (gates assert-equal).

## 2W update (2026-12-20)

- Track AG (3 cells, 2W LB1 meta-label survivors) is now in the enqueued set — UNBOUND,
  zero counted impact until device deploy + bind. Promotion path UNCHANGED: n>=30 + all
  gates + dossier + owner words. No bar movement.
- Portfolio refuse re-affirmed at 10k MC — promotion to demo remains blocked by
  pass-set=0 AND the ruin gate on current evidence.
