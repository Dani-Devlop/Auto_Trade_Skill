# VB1 GATE DISTANCES + VB3 FIRST-CONFIRM + VB4 A PRESTAGED-REJECT — v48 cycle-1
As-of 2026-12-23T15:26Z (LIVE counters verbatim)

## VB1 distances (n -> 30/cell)
| track | cells | counted | bound | distance | honest ETA |
|---|---|---|---|---|---|
| A (V10-017853) | 1 (of 3 A cells) | 21 | 2026-12-12 | 9 | ~5 days (rate ~1.67/day since Dec 12; range 3-10) |
| H34 | 1 | 9 | 2026-12-17T20:15:24Z | 21 | ~16 days (~1.3/day; regime-state-bound, range 10-25) |
| G | 2 | 9 (6+3) | 2026-12-17T13:13:52Z | 21/cell | ~12-16 days (~1.5/day combined) |
| AC | 25 | 0 (all) | UNBOUND | 30/cell | UNMEASURABLE until bind + 48h |
| AD | 2 | 0 | UNBOUND | 30/cell | UNMEASURABLE until bind + 48h |
| AG | 3 | 0 | UNBOUND | 30/cell | UNMEASURABLE until bind + 48h |
| AJ | 9 | 0 (all) | 2026-12-23T15:05:37Z | 30/cell | UNMEASURABLE (bind window ~25 min; first estimate after 48h) |

- Gate-actions monitor VERBATIM (hourly): "no gate crossed (honest no-op):
  A_reject_candidates=0 H34_n=8->9" (14:50:11Z latest).

## VB3 FIRST-CONFIRM (R124)
- NO track satisfies n>=30 + ALL frozen gates on LIVE counters today.
- NO dossier delivery/PROPOSE fired. Monitor continues hourly (v44_gate_actions).

## VB4 A PRESTAGED-REJECT (verbatim, NOT pre-applied per R50)
- A-017853: n=21 (was 20 at v47.1 14:06Z). dd 28.25% > 15 bar.
- REJECT fires VERBATIM at n>=30 on LIVE counters. NOT APPLIED at n=21.
- On fire: retirement + freeze + counters frozen-not-rewritten (R99 precedent).
- track_a_cells_forward = {"V10-017850": 0, "V10-017900": 2, "V10-017853": 21}.

## Invariants
- pass-set=0; rc=7 LOCKED; no REAL orders; no auto-promotion (R25); no bar
  movement (R10); never_summed preserved.
