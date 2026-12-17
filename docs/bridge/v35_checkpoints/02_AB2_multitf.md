# v35.1 (2Z.1) — AB2 MULTI-TIMEFRAME (HTF) CONFIRMATION (results — CORRECTED E SET)

- generated_utc: 2026-12-17T21:16Z; gate frozen in d806332 BEFORE evaluation.
- Artifact: data/battery/v35_ab2_multitf.json; 24 trials declared, 20 valid p_t.
- CORRECTION (R12/R4): first commit (6b73817) used a WRONG Track E set (v27 audit candidates;
  see 01_AB1 correction). E rows below rebuilt with the AUTHORITATIVE forward set
  (023912/024378/005713/016567/002209). Survivor unchanged: V10-017853. BH rank 15/20.
- HTF map: m15/m30 -> h1; h1 -> h4; h4 -> d1 (EMA50 slope sign, side-aligned).
- Reproduction check: rebuilt OOS row counts match battery n_oos for ALL registry cells
  (121/26/187/85/129/21/12/74/83/0/93/0/8/117/301/102/49/63) — engine-exact.

## Result: ONE survivor — V10-017853 (Track A base + H1 slope overlay)

- base OOS n=187 PF 1.4540 expR 0.470 DD 6.75% -> filtered n=147 PF 1.9390 expR 0.8755 DD 3.63%
- legs: cost2x PF 1.8674 expR 0.8282 (PASS); shuffle(seed 1234) PF 1.6464 < 1.939 (PASS)
- p_t 0.001486; ALL frozen gate clauses TRUE.
- => Track L2 PRE-REGISTERED: docs/preregistration/trackL2_htfalign_v35.md (R13: NEW pre-reg,
  N=24 disclosed, executor enqueue = PROPOSAL for owner words — NOT auto-enqueued, R25/R26).

## Full trial table (verbatim, corrected)

| Track | Cell | base n/pf | filt n/pf | p_t | gate |
| --- | --- | --- | --- | --- | --- |
| A | V10-017850 | 121/4.999 | 121/4.999 | 0.0 | False (h4->d1 overlay kept all) |
| A | V10-017900 | 26/1.0651 | 25/1.0696 | 0.450432 | False (n<50) |
| A | **V10-017853** | 187/1.4540 | 147/1.9390 | 0.001486 | **PASS** |
| B | V10-022206 | 85/0.6865 | 78/0.6828 | 0.053288 | False |
| B | V10-022208 | 129/1.1590 | 118/1.2555 | 0.115735 | False |
| B | V10-022211 | 21/0.9344 | 18/1.1861 | 0.364826 | False |
| B | V10-022212 | 12/1.3294 | 12/1.3294 | 0.318516 | False |
| B | V10-022223 | 74/1.9165 | 71/2.0830 | 0.001342 | False (pf mult 2.083 < 2.299) |
| B | V10-022226 | 83/3.1570 | 83/3.1570 | 0.0 | False (overlay kept all) |
| B | V10-022227 | 0 | 0 | None | False |
| B | V10-026133 | 93/3.0698 | 88/2.8601 | 4e-06 | False (filt pf < base) |
| B | V10-026134 | 0 | 0 | None | False |
| B | V10-026168 | 8/2.9616 | 8/2.9616 | None | False |
| E | V10-023912 | 117/8.6458 | 117/8.6458 | 0.0 | False (overlay kept all) |
| E | V10-024378 | 301/4.4593 | 301/4.4593 | 0.0 | False (overlay kept all) |
| E | V10-005713 | 102/6.7628 | 99/7.4884 | 0.0 | False (n=99>=50; mult 7.49 < 8.12 clause) |
| E | V10-016567 | 49/4.5697 | 42/5.2419 | 0.0 | False (n=42<50) |
| E | V10-002209 | 63/2.3553 | 60/2.6951 | 0.002776 | False (mult 2.695 < 2.826) |
| G | TRACKG-001-ML-XAUUSD | 479/2.2754 | 470/2.3043 | 0.0 | False (mult clause) |
| G | TRACKG-002-ML-XAGUSD | 497/2.2048 | 493/2.2279 | 0.0 | False (mult clause) |
| K | TRACKK-001-ML-SHORT-XAUUSD | 544/1.6198 | 544/1.6198 | 5.3e-05 | False (overlay kept all) |
| K | TRACKK-002-ML-XAUUSD | 1071/1.9166 | 1028/1.9817 | 0.0 | False (mult clause) |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 75/2.2489 | 48/7.2229 | 0.000181 | False (n=48<50 — honest near-miss) |

## Honest negatives (verbatim highlights)

- Overlay keeps ALL rows for trend-family cells (A-017850 h4->d1; B-022226; E-023912/024378;
  K1): these families already encode HTF alignment (family trend EMA / meta feature f4) —
  the overlay adds no information.
- E-005713: PF 6.76 -> 7.49 but under the 1.2x clause (7.49 < 8.12) — disclosed, not promoted.
- H34: PF 2.25 -> 7.22 but n 75 -> 48 < 50 — honest near-miss; NO clause relaxation (R10).
- B-026133: overlay slightly WORSENS (3.07 -> 2.86) — h1-slope filter removes winners in
  late-trend; disclosed.

## Prior context

- v34.1 Track L (HTF-alignment + RSI rule, N=16, family bases): 0/14 valid passed — stands.
- L2 differs: slope-only overlay on the registry CELL (kill_ny mask included), no RSI clause.

## Scope

- Diagnostic + NEW pre-reg only. Forward counters untouched; pass-set=0; no orders; no
  promotion; demo/live gates unchanged. Bar WR55/PF1.5/DD15 untouched (R24).
