# DOSSIER — Track U2 (tsmom D1 long + vol-percentile-40 gate) — PRE-ACTIVATION

dossier_id: DOSSIER_track_u2_v383j | generated_utc: 2026-12-19T17:20:00Z | status: STAGED (UNBOUND)
provenance: mining prereg 4415f38 (BEFORE run R13) -> run f8dd28e (2 BH-FDR ENQUEUE) -> IB2 validation
+ executor patch + prereg trackU2_tsmom_v383j.md (same commit chain). Cells: TRACKU2-001..004
(2 configs x XAUUSD/XAGUSD, d1, tsmom_daily__p0__R4__long registry verbatim; config B pins
horizon_cap=126).

## Validated performance (historical, 2024-2025, costs included — NOT a forecast)

| metric | CRCFG-d1-long-{}-v40 | CRCFG-d1-long-{"horizon_cap": 126}-v40 |
|---|---|---|
| pooled n | 828 | 828 |
| pooled WR / PF | 0.6039 / 4.6189 | 0.6159 / 4.4554 |
| regimes (flat/trend/range) | 153/358/317 | 153/358/317 |
| OOS (last 30%) n / PF / WR | 220 / 3.1399 / 0.5409 | 220 / 3.1399 / 0.5409 |
| sign-flip p | 0.000999 | 0.000999 |
| BH-FDR (q=0.10, ALL 294) | ranks 1-2 REJECT | ranks 1-2 REJECT |
| G1 base-pass symbols | XAUUSD (n187 DD 6.81%), XAGUSD (n75 DD 7.77%) | same |

## Regime-artifact caveat (verbatim, NOT hidden)

2024-2025 was a persistent metals bull regime; long-only daily momentum concentrates there.
This dossier does NOT claim the edge persists. The forward SPRT (p0=0.5, p1=0.55, alpha 0.025,
beta 0.2, n>=30/cell) is the judge. IC1 expectancy: CR positive in ALL three GMM states
(s0 +0.768R n380, s1 +0.369R n1406, s2 +0.545R n1080) — not single-state, but still in-window.

## Activation chain (4 steps, UNCHANGED — R50/R25/R49/R11)

1. Device applies the committed executor patch (GitHub-at-boot on next deploy/cycle) — U2 binds
   stay UNBOUND (count 0) until the first post-patch executor cycle is observed verbatim in
   executor.log ("... U2 2 / ..." with 57 scenarios); then TRACK_U2_FORWARD_START_UTC is set to
   that cycle UTC and committed (lesson-26 two-deploy bind).
2. Forward accrual on REAL broker demo quotes (paper; counters namespace track_u2; never summed
   with the historical 8,125,655).
3. At n>=30/cell the pre-staged SPRT gate evaluates (R50 — fires ONLY on live cross; never
   pre-applied). FULL B6 bar + C3 PBO-aware gate UNCHANGED.
4. On live CONFIRM: auto-dossier + PROPOSE promotion brief fires (device) -> await owner word
   CONNECT MT5 (pass-set>0 gate) — NO promotion before that word (R25); demo before live (R11);
   rc=7 shadow LOCKED until owner auth (R52).

## What the owner should know (decision support, not advice)

- Enqueue != promotion. The U2 cells enter the SAME forward evidence pipeline as A/E/F/K/H34...
- Failure mode is pre-declared: SPRT reject / DD rung breach -> mechanical retire path (v44
  gate-actions precedent), counters frozen, never rewritten.
- Educational software — NOT financial advice.
