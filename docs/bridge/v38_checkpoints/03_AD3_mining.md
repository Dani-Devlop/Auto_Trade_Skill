# v38 AD3 — NEW MINING (checkpoint 03)

Owner word: NEW MINING. R13 discipline: family N=8 + selection rules FROZEN in
`scripts/v38_ad3_mine.py` BEFORE evaluation; gate legs mapped to the mission's
P1-P5 language (P1 sample n>=50 | P2 edge pf>=1.5 AND pf>=1.2*base | P3 costs
cost2x | P4 attribution shuffle+p_t | P5 BH-FDR alpha .05 within the family).
Artifact: `data/battery/v38_ad3_mine.json`. PASS SET=0. No orders. No enqueue
(AD3 rule: enqueue ONLY if gate pass).

## Declared family (frozen before eval)

| id  | class             | base / rule | disclosure |
|-----|-------------------|-------------|------------|
| O1  | battery           | mechanical top-1 committed-table PF (n>=200, pass_bar False, family unused): ewmac_set__p0__R3__short__D1BIAS -> V10-005457 (BNBUSDT h1, committed PF 1.9784 n=226) | |
| O2  | battery           | mechanical top-2: sr_test_hold__p0__be1r_t__long -> V10-022475 (SPXUSD h4, committed PF 1.8813 n=222) | |
| O3  | regime            | V10-002209 (XAUUSD m30) keep ONLY reg==1 | complement of v36 M3 (reg==2); same base, different cell |
| O4  | regime            | V10-024378 (XAGUSD m30) keep ONLY reg==0 | complements v36 M4 (reg==1) and Track N (CGATE) |
| O5  | altdata CGATE     | V10-017850 (XAGUSD h4 pullback long) side*COT_z>0 | v36 M7 was XAG m30 on 024378; A-family h4 base never CGATE-tested |
| O6  | altdata FGATE     | V10-005713 (XAUUSD h4) funding contra-crowd block | v36 M8 was XAGUSD 023912 |
| O7  | metalabel TRANSFER| v32_trackG PINNED XAUUSD weights (theta 0.55, mu/sd/w verbatim, NO refit, zero new params) on V10-002209 frame | transfer test; mismatch risk disclosed (params fit on pullback_ma m15 rows) |
| O8  | multi-TF LEVEL    | h1 close vs EMA50(h1) level alignment on V10-002209 | AB2 tested SLOPE only; level class NEW; 1 trial, honest negative OK |

Session class not re-mined (v36 M5/M6); slope overlay not re-tested (AB2 exhausted;
sole survivor = Track L2). G/K/H34 own bases not re-mined.

## Results (verbatim; N=8 declared, 7 evaluated, 1 not-evaluable, 0 survivors)

- **O1 NOT_EVALUABLE (structural)**: local series cache has no BNBUSDT h1 ->
  rebuild impossible locally ("series missing for V10-005457"). Frozen family NOT
  substituted (substitution after error = post-hoc selection, prohibited).
- **O2 FAIL**: base_oos n=53 (committed-table n=222 is full-sample; OOS-only 53) ->
  P1-equivalent n>=200 FAILS; p_t 0.0880 > 0.05; shuffle PF 1.6813 == filt PF
  (placebo tie). filt PF 1.6813 expR 0.8985.
- **O3 FAIL (empty)**: filt n=0 — all 63 OOS rows of 002209 outside regime 1.
- **O4 FAIL**: filt n=5 (of 301) < 50. reg==0 is a near-empty bucket on this base.
- **O5 FAIL (gate non-binding)**: side-aligned CGATE kept 121/121 (side*z>0 at
  every OOS entry) -> filt == base -> P2 relative leg impossible. No selection, no
  edge delta. (Base itself: n=121 PF 4.999 WR 81.0% — that is the A-track cell's
  own historical record, carried, not a new claim.)
- **O6 NOT_APPLICABLE (structural)**: XAUUSD = metals, NO funding series on the
  engine -> FGATE branch drops all rows (v37 AC1 funding-NA precedent; v36 M8
  XAGUSD had the same structural issue). filt n=0.
- **O7 NEAR-MISS FAIL**: pinned transfer kept n=47 PF 3.2884 expR 1.1598
  (cost2x PF 3.1826 expR 1.1598 DD 0.82%; shuffle PF 3.2013 < 3.2884; p_t 0.00199;
  BH rejected rank 2/4) — ALL legs pass EXCEPT P1: n=47 < 50 by 3 trades.
- **O8 NEAR-MISS FAIL**: level overlay kept n=60 PF 2.6951 expR 1.0902
  (cost2x PF 2.6097 expR 1.0092 DD 0.85%; shuffle PF 2.2181 < 2.6951; p_t 0.00278;
  BH rejected rank 3/4) — ALL legs pass EXCEPT P2: 2.6951 < 1.2*2.3553 = 2.8264.

BH-FDR: n_tests=4 (valid p_t), bh_rejected_rank=3 (O5 0.0, O7 0.00199, O8 0.00278
rejected; O2 0.088 not). Survivors = gate_pass AND bh_reject = **0**.

## Verdict

N=8 declared (disclosed). Genuine-edge survivors: **0** — target "3-5" NOT met;
reported honestly (no bar lowering, R10/R24; no retroactive gate edits).
NO enqueue (nothing passed). **Leads recorded verbatim, NOT actionable** (owner
may authorize a NEW pre-reg with its own bind for any lead; that would be a NEW
hyp with the SAME frozen bar):
1. O7 pinned-G transfer on breakout_pullback m30 XAUUSD: n=47 PF 3.29 p_t 0.002 —
   n>=50 blocked by 3 trades.
2. O8 h1 EMA50-level overlay on the same base: n=60 PF 2.70 p_t 0.0028 — 1.2x-leg
   blocked by 0.13 PF.
3. O2 SPXUSD h4 sr_test_hold: OOS n=53 PF 1.68 p_t 0.088 — sample too small.
PASS SET=0. No orders. Next: AD5 promotion pipeline.
