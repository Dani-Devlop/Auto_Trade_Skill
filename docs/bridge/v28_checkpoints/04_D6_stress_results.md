# v28.1 D6 — STRESS / ROBUSTNESS SUITE (results; no promotion decisions)

Scope: all 8 REGISTERED forward cells (Track A 3 + Track E 5), battery-faithful fresh
OOS replay, stress conditions S1-S5 (cost 0.5/2/3x, slippage 1/3 bps RT, 5% bar-gap
recompute, +1-bar latency fill, ADX regime split). HOLD = PF>=1.5 AND expR>0 re-measured
under each condition (FULL B6 bar); regime-split HOLD = expR>0 in every evaluable segment.

## Results (artifact: data/battery/v28_d6_stress.json)

| cell | track | sym/tf | stress holds | regime split | note |
| --- | --- | --- | --- | --- | --- |
| V10-017850 | A | XAGUSD h4 | **8/8** | PASS | strongest Track A cell |
| V10-017900 | A | CHFJPY h4 | 1/8 | FAIL | fresh OOS pf 1.065 (n=26); only latency-shift holds; range segment expR -0.64 |
| V10-017853 | A | XAUUSD m15 | 1/8 | PASS | fresh OOS pf 1.454 (<1.5 marginal miss); range segment expR +0.002 (edge dies in range) |
| V10-023912 | E | XAGUSD m30 | **8/8** | PASS | |
| V10-024378 | E | XAGUSD m30 | **8/8** | PASS | |
| V10-005713 | E | XAUUSD h4 | **8/8** | PASS | |
| V10-016567 | E | XAUUSD m15 | **8/8** | PASS | |
| V10-002209 | E | XAUUSD m30 | **8/8** | FAIL | mixed-regime segment n=11 expR -0.405 (range-gated cell loses outside range) |

## Verbatim findings

1. Track E fresh-OOS stress-robustness is high (4/5 cells hold 8/8) — but Track E
   promotion remains gated by the C3 strict bar (PBO 0.705: n>=300 forward, PSR>=0.95,
   >=3 sub-periods, stress attach). Stress evidence attaches today; nothing promotes.
2. Track A 017900 would NOT hold the FULL bar on fresh OOS today (pf 1.065, n=26 —
   variance zone + below bar). No verdict (n<30 forward variance rule for FORWARD data);
   this is a PRE-PROMOTION evidence flag for C10, not an early-fail call.
3. 017853: range-regime segment is where the edge dies (expR +0.002, pf 1.00) — feeds
   the open A3 question (registered-cell m15 vs historical H1); owner fork pending; NO
   silent fix.
4. 002209 (range-gated) loses in mixed regime (n=11) — matches its registered range gate;
   the executor applies the gate, so forward trades occur only in range (fresh replay
   here measured the ungated regime split for evidence).

Status: D6 suite committed + results artifact; attaches to C3 item 4 for any future
promotion. PASS SET=0.
