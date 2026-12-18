# v40 BA4 — SEASONALITY (checkpoint)

- Prereg frozen in-script header; artifact `data/battery/v40_ba4_seasonality.json`; script `scripts/v40_ba4_season.py`.
- Corrections disclosed: mean/t unpack swap (fixed before any published number); crypto d1 absent in sandbox → DECLARED in-script h1→d1 aggregation (>=20 h1 bars/day); two-sided p bug fixed to erfc + rerun.

## Results (879 declared tests; BH alpha .01 within family; gate |NW t|>=3 + shuffle-attribution 200 draws)
| family | valid | BH k | survivors |
|---|---|---|---|
| E1 DOW (h1) | 210 | 0 | **0** |
| E2 month (d1) | 462 | 2 | **2** |
| E3 turn-of-month | 39 | 0 | **0** |
| E4 session-open | 102 | 0 | **0** |

## The two E2 survivors
- **XAUUSD September**: d1 mean +0.304%/day, t=4.454, BH-reject — gold September strength is investor lore; here it clears BH on 2y histdata. n≈21 obs (2y × 1 month) — TINY sample, disclosed; not tradable alone (cadence ~1/month → 30-trade verdict ≈ 30 months).
- **CHFJPY July**: +0.124%/day, t=4.201, BH-reject. Same tiny-n caveat.
- Near-miss family (top raw |t|, not BH-survivors): XAGUSD Oct/Apr (+0.25%, +0.25% d1), BCOUSD May (−0.13%).

## Honest negative headline
DOW, TOM, and session-open effects are **dead** on this universe at strict multiple-testing (E1/E3/E4 all k=0). Month effects are nearly dead (2/462). This is the verbatim record; **no bar lowering, no enqueue** (seasonality filters on registry bases would be NEW hypotheses requiring owner word; the 2 month-survivors would carry ~30-month verdict timelines at their cadence — see BA5 power table).
