# Track E pre-registration — v27.1 (regime/session-gated variants, B2 passers)

Status: **PRE-REGISTERED, NOT YET FORWARD-STARTED** (cells begin accruing at their own forward_start =
first executor cycle after the next device tarball refresh; nothing before that counts).

Authorization: owner words this cycle — `AUTHORIZE TRACK E PREREG` ; `AUTHORIZE REGIME VARIANTS`.
Gate discipline R13 satisfied: gate artifacts committed BEFORE this pre-reg
(data/battery/tracke_b2_sweep.json, tracke_v27_gate.json, tracke_v27_results.json).

## Why these 5 (and why B1's 5 were refused)

B1 (near-bar families beyond tracked-3): ALL 5 failed the P3 shuffle-attribution leg — random entries
with the same exits keep PF 1.3–2.0 on 2024-25 long-only metals (gold bull beta). **0 enqueued.**
B2 (the battery's own regime/session-GATED cells of marginal families): 8 tested, 7 BH-FDR-rejected,
2 of the 7 fail shuffle (kama_er V10-009419, ewmac overlap V10-005651 — pure beta), and
V10-016321/V10-016567 are identical trade streams (duplicate — one registered). **5 eligible, registered.**

The distinguishing feature: gated variants show genuine entry-attribution (shuffle destroys edge:
pf → 0.88–1.34, expR → −0.10–0.25 vs base 2.36–8.65), i.e., the ADX/session gates carry real information
for these families — answering the "conditional edges tested unconditionally" concern from the ledger.

## Registered cells (verbatim from registry_v10.json; no param edits)

| cell | family | symbol | tf | session | regime | hist OOS n / PF / expR | shuffle pf / expR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V10-023912 | trend_3rules__p0__R3__long | XAGUSD | m30 | ny | trend | 117 / 8.646 / +1.801 | 0.883 / −0.098 |
| V10-024378 | trend_3rules__p1__R3__long | XAGUSD | m30 | all | trend | 301 / 4.459 / +1.235 | 1.344 / +0.252 |
| V10-005713 | ewmac_set__p1__R3__long__D1BIAS | XAUUSD | h4 | all | range | 102 / 6.763 / +1.772 | 2.221 / +0.704 |
| V10-016567 | profile_balance_break__p1__R3__long | XAUUSD | m15 | all | trend | 49 / 4.570 / +1.327 | 1.160 / +0.118 |
| V10-002209 | breakout_pullback__p1__be1r_t__long | XAUUSD | m30 | all | range | 63 / 2.355 / +0.928 | 0.980 / −0.019 |

P2 @2x costs (fresh, OOS): PF 8.378 / 4.282 / 6.628 / 4.479 / 2.283; expR all positive. P3: shift1
expR all positive (+0.585..+1.772); ±20% params expR all positive; OOS halves both positive. P5:
PSR_no_deflation 0.995–1.0; MinBTL_N1 5.4–25.0 vs n_oos 49–301 (all pass). P4 (set level): sessions
{ny, all, overlap} ≥2 ✓; regimes {trend, range} ≥2 ✓ — per-cell single-regime is STRUCTURAL for
gated cells (disclosed; criterion note committed in B1 checkpoint).

## Bar (UNCHANGED — no lowering, R10)

FULL B6 bar on FORWARD returns per cell, then track-level: WR≥0.55, PF≥1.5, DD≤15% at rung, costs
incl + 2x, ≥200 occ, ≥2 symbols, ≥2 regimes. Per-cell verdict gate: **n≥30/cell** (below = VARIANCE,
no verdict, no claim). N_confirm=1; PSR at N=1 on FORWARD returns only (AD-017 precedent); historical
DSR=0.0 at N∈{99, 19324, 29586} disclosed verbatim (gate artifacts). Rung 0.001 (0.10%/trade, Track A
convention); user cap 0.01; B2 fresh DD@rung 0.8–2.9% ≪ 15%.

## Honest accrual outlook (linear, wide error bars, recomputed each cycle)

Historical cadences → n=200 projections: V10-024378 ≈ 6–10 months; V10-005713 ≈ 10–14 months;
V10-023912 ≈ 14–20 months; V10-002209 ≈ 18–24 months; V10-016567 ≈ 24–30 months. **None reaches
n=200 within the 3-month campaign window** — Track E is a LONG-HORIZON track; Track A (2.65/day)
remains the only n200-relevant accrual inside the window. Per-cell n≥30 (first verdict gate):
V10-024378 possibly ~1–1.5 months; others 2–4+ months. Disclosed; no bar lowering to accelerate.

## Retirement conditions (fixed at pre-registration)

R1 cell fwd≥200 & PF<1.0 → retire cell · R2 fwd≥200 & WR<0.45 → retire cell · R3 forward DD>15% at
rung → retire cell · R4 PF@2x measured <1.2 on ≥200 fwd → retire cell · R5 cell n≥100 & WR<0.40 →
retire cell (track retires at 3/5 cells) · R6 rule-violation loss → trade invalidated, runner fixed
before further trades.

## Counters and attribution

Executor (scripts/v14_executor.py, committed this cycle) runs 40 scenarios: A 3 / B 14 / E 5 / C 18.
Track E: separate counters namespace (`track_e_trades_forward`, `track_e_cells_forward`,
`track_e_note` in counters.json); cells rows in cells_v14.jsonl carry per-cycle per-cell stats;
m30 series derived from m15 stores (1800s left-closed rule, same as h4-from-h1). Track E is NOT in
the A+B fwd_paper portfolio sim (own bar + N_confirm). PASS SET remains 0 until a genuine FULL
forward bar pass (B9/V8 path, owner CONNECT MT5 gate for demo — R11).
