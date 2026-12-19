# DECISION BRIEF 2/5 — WHEN TO RETIRE (owner: Dani-Devlop)

Question: under exactly which conditions is a track/candidate retired, and can it come back?

## Retirement triggers (any one, mechanically applied)
1. **DD-breach auto-REJECT**: a counted cell that breaches its pre-declared DD gate at its first
   n>=30 checkpoint is REJECTed mechanically. Precedent: A-017853 auto-REJECT pre-declared v39.1
   (checkpoint 03); the A track's other cells continue independently.
2. **Owner word**: B RETIRED (v38 2026-12-18): 14 cells removed from executor (53->39), forward
   counters FROZEN at n=35, no new accrual. Frozen means frozen — the 35 trades are never summed
   with anything.
3. **Structural failure**: a family whose structure makes the gate ladder unsatisfiable is retired
   from mining with the reason recorded verbatim. Precedent: DC single-symbol structural FAIL
   (disclosed CJ-verbatim at 3J IB1).
4. **Honest-zero exhaustion**: a research surface that produces zero BH-FDR survivors across
   cycles goes to STOP-until-new-surface (see brief 3), not deletion — the surface stays
   documented for revival only via NEW prereg.

## Revival rules (strict)
- A retired track does NOT revive by re-running the same prereg. Revival requires a NEW structural
  prereg (R10/R13): new hypothesis, new gates declared before run, BH-FDR family re-declared.
- Frozen counters stay frozen forever; a revived track gets its own forward_start (lesson-26),
  its own n>=30 gate, and never inherits old trades.
- RETIRED-with-frozen-counters (like B) has NO revival path in the current registry — a revival
  would need an explicit owner word creating a NEW track id.

## What retirement does NOT do
- It does not delete artifacts (everything stays committed + traceable).
- It does not touch the counters' monotonicity (frozen cells keep their counts, excluded from
  new accrual only).
- It does not change the bar (R10) — retirement is not a way to make survivors look better.

## Current registry status (2026-12-19)
- A (3 cells; 1 auto-REJECT pre-declared), B RETIRED frozen35, E (5 cells), F (5 cells),
  G research-only, K (2), H34 (1), L2/M/N/P/R (1 each), C research 129 trades, T/T2, U2 staged
  UNBOUND (4 cells). 57 scenarios code. Dossiers 10/10.

## Trace
inbox/state.json (per-track notes + frozen notes); docs/dossiers/README.md; 3K IA12 checkpoint.
