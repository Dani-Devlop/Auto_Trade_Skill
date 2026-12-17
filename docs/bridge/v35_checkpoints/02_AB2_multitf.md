# v35.1 (2Z.1) — AB2 MULTI-TIMEFRAME (HTF) CONFIRMATION (results)

- generated_utc: 2026-12-17T21:02Z; gate frozen in d806332 BEFORE evaluation.
- Artifact: data/battery/v35_ab2_multitf.json; 24 trials declared, 20 valid p_t (2 cells have
  n_oos=0, 2 cells n<10 -> no p_t).
- HTF map: m15/m30 -> h1; h1 -> h4; h4 -> d1 (EMA50 slope sign, side-aligned).
- Reproduction check: rebuilt OOS row counts match battery n_oos for ALL registry cells
  (121/26/187/85/129/21/12/74/83/0/93/0/8/388/196/70/85/53) — engine-exact.

## Result: ONE survivor — V10-017853 (Track A base + H1 slope overlay)

- base OOS n=187 PF 1.4540 expR 0.470 DD 6.75% -> filtered n=147 PF 1.9390 expR 0.8755 DD 3.63%
- legs: cost2x PF 1.8674 expR 0.8282 (PASS); shuffle(seed 1234) PF 1.6464 < 1.939 (PASS)
- p_t 0.001486; BH rank 13/20 rejected; ALL frozen gate clauses TRUE.
- => Track L2 PRE-REGISTERED: docs/preregistration/trackL2_htfalign_v35.md (R13: NEW pre-reg,
  N=24 disclosed, executor enqueue = PROPOSAL for owner words — NOT auto-enqueued, R25/R26).

## Full trial table (verbatim)

| Track | Cell | base n/pf | filt n/pf | p_t | gate |
| --- | --- | --- | --- | --- | --- |
| A | V10-017850 | 121/4.999 | 121/4.999 | 0.0 | False (h4->d1 overlay kept all; no delta clause) |
| A | V10-017900 | 26/1.0651 | 25/1.0696 | 0.450432 | False (n<50) |
| A | **V10-017853** | 187/1.4540 | 147/1.9390 | 0.001486 | **PASS + BH** |
| B | V10-022206 | 85/0.6865 | 78/0.6828 | 0.053288 | False (base pf<1.5) |
| B | V10-022208 | 129/1.1590 | 118/1.2555 | 0.115735 | False |
| B | V10-022211 | 21/0.9344 | 18/1.1861 | 0.364826 | False (n<50) |
| B | V10-022212 | 12/1.3294 | 12/1.3294 | 0.318516 | False (n<50) |
| B | V10-022223 | 74/1.9165 | 71/2.0830 | 0.001342 | False (n=71<... pf mult 2.083<2.299) |
| B | V10-022226 | 83/3.1570 | 83/3.1570 | 0.0 | False (overlay kept all; no delta) |
| B | V10-022227 | 0 | 0 | None | False (no OOS rows) |
| B | V10-026133 | 93/3.0698 | 88/2.8601 | 4e-06 | False (filt pf < base) |
| B | V10-026134 | 0 | 0 | None | False |
| B | V10-026168 | 8/2.9616 | 8/2.9616 | None | False (n<50) |
| E | V10-004543 | 388/1.7120 | 344/1.8378 | 3.7e-05 | False (1.8378 < 1.2x1.712=2.054) |
| E | V10-022785 | 196/1.8946 | 90/2.0328 | 0.008663 | False (n=90>=50 ok; pf mult 2.0328<2.2735) |
| E | V10-017311 | 70/2.0972 | 37/4.4158 | 0.000209 | False (n=37<50 clause) |
| E | V10-019306 | 85/1.5864 | 72/1.4563 | 0.100090 | False (filt pf < base) |
| E | V10-022475 | 53/1.6813 | 46/1.6914 | 0.106274 | False (n=46<50) |
| G | TRACKG-001-ML-XAUUSD | 479/2.2754 | 470/2.3043 | 0.0 | False (mult 2.3043 < 2.7305) |
| G | TRACKG-002-ML-XAGUSD | 497/2.2048 | 493/2.2279 | 0.0 | False (mult clause) |
| K | TRACKK-001-ML-SHORT-XAUUSD | 544/1.6198 | 544/1.6198 | 5.3e-05 | False (overlay kept all: shorts already slope-aligned) |
| K | TRACKK-002-ML-XAUUSD | 1071/1.9166 | 1028/1.9817 | 0.0 | False (mult clause) |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 75/2.2489 | 48/7.2229 | 0.000181 | False (n=48 < 50 clause — honest near-miss) |

## Honest negatives (verbatim highlights)

- K1: overlay keeps 544/544 — the meta-label already encodes HTF slope as feature f4; adds no
  information. K3: 1071 -> 1028, PF +3.4% (< 1.2x clause).
- H34: PF 2.25 -> 7.22 but n 75 -> 48 < 50 — recorded as honest near-miss; NO clause relaxation.
- E-017311: PF 2.10 -> 4.42 at n=37 — below frozen n>=50; disclosed, not promoted.
- B-022223/022785/004543: improvements real but under the frozen 1.2x clause; disclosed.
- B-017850-type cells (022226): overlay kept all rows (trend fams already HTF-aligned).

## Prior context

- v34.1 Track L (HTF-alignment + RSI rule, N=16, family bases): 0/14 valid passed — stands.
- L2 differs: slope-only overlay on the registry CELL (kill_ny mask included), no RSI clause.

## Scope

- Diagnostic + NEW pre-reg only. Forward counters untouched; pass-set=0; no orders; no
  promotion; demo/live gates unchanged. Bar WR55/PF1.5/DD15 untouched (R24).
