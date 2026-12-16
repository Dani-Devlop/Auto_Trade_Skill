# Y6 — Correction/Variant Loop (v24.1 cycle-1)

Trial-count disclosure (P5): **N=2 variants proposed this cycle** (cap ≤20 respected).
Both are hypotheses derived from Y5 findings (base corpus n=50 forward trades — LOW POWER;
selection across ~10 examined buckets inflates extremes). No variant passes any gate this
cycle. No retroactive pre-reg edit (R10). PASS SET stays 0.

## Variant D1 — round_number_fade XAUUSD m15, ASIA-ENTRY SKIP

- Parent (research reference only): V10-019296 round_number_fade__p0__be1r_t__long,
  XAUUSD m15, session=all — historical n=5126 WR 53.59% exp_R +0.2869;
  forward n=50 WR 36.0% exp_R −0.7064 (forward regression flag, per-loss post-mortems running).
- Y5 evidence: asia-session entries (UTC 00–08) n=27 exp_R −1.4209 (lift −0.715);
  winners concentrate london/overlap.
- Rule change (exact): skip entries whose entry bar hour_utc ∈ [0,8). ALL other params
  UNCHANGED (primitive/exit be1r_t/risk/universe identical → within user locks).
- Multiple-testing note: chosen because it is the WORST session bucket (selection bias);
  gate must treat it as 1 extra trial.
- Status: **BLOCKED-BACKTEST-DATA** — historical bars for XAUUSD are not present in this
  environment (V1: bars/trades VPS-local). Historical replay + walk-forward OOS + P1–P5
  gate CANNOT run honestly here → NO Track-D forward enqueue (enqueue without OOS
  improvement evidence would violate the pre-test integrity gate).

## Variant D2 — round_number_fade XAUUSD m15, WEEKEND-FRIDAY ENTRY SKIP

- Y5 evidence: weekday sun n=16 exp_R −2.7741, fri n=14 exp_R −2.4043 (losers);
  sat n=20 exp_R +2.1364 (winner — likely a weekend-liquidity artifact of the broker
  histdata m15 series; disclosed, not assumed).
- Rule change (exact): skip entries where entry weekday_utc ∈ {sun, fri}. All else unchanged.
- Status: **BLOCKED-BACKTEST-DATA** (same reason as D1). NO forward enqueue.

## Lesson recorded (Y7 ledger cross-ref)

The correction loop exists and produces concrete, rule-exact candidates — but this
environment cannot validate them historically. What is needed to unblock: either
(a) historical VPS bars made available to this environment, or (b) metaeditor-free
broker HISTORY (EA v3.04 has no RATES/HISTORY action — upgrade is an owner decision),
or (c) forward-only accrual design change (would need owner words; NOT done unilaterally).

## Counters unchanged

forward_paper_trades=0, research_trades=50 (from the 2I-v14 pipeline, untouched);
historical 8,125,655 never re-summed; Track C never counts toward promotion.
