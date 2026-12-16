# Profitable-Trade Anatomy (v24.1 cycle-1)

Generated corpora, separate counters, never summed with each other or with
the historical 8,125,655 replays for promotion purposes.

## A) Trade-level: FORWARD trades (real forward data)

- n=50 (scenarios: V10-019296)
- WR=0.360  PF=0.5842  exp_R=-0.7064  mean hold=21.9 bars
- winner R p50=1.755 | loser R p50=-2.305
- CROSS-CHECK vs counters.json track_c_metrics (n=50 wr=0.36 pf=0.5842 exp_R=-0.7064):
  recomputed wr=0.3600 pf=0.5842 exp_R=-0.7064 -> MATCH

### Per-feature expectancy lift (E[R|feature] - E[R]; buckets n>=8)

| feature | bucket | n | wr | exp_R | lift |
|---|---|---|---|---|---|
| session_utc | asia | 27 | 0.222 | -1.4209 | -0.7145 |
| session_utc | overlap | 10 | 0.7 | 0.2251 | 0.9315 |
| session_utc | london | 11 | 0.455 | 0.3599 | 1.0662 |
| weekday | sun | 16 | 0.0 | -2.7741 | -2.0677 |
| weekday | fri | 14 | 0.214 | -2.4043 | -1.6979 |
| weekday | sat | 20 | 0.75 | 2.1364 | 2.8427 |
| hold_quartile | q0 | 50 | 0.36 | -0.7064 | 0.0 |
| risk_frac_quartile | q3 | 13 | 0.308 | -0.9367 | -0.2303 |
| risk_frac_quartile | q0 | 13 | 0.385 | -0.8623 | -0.1559 |
| risk_frac_quartile | q2 | 12 | 0.25 | -0.857 | -0.1506 |
| risk_frac_quartile | q1 | 12 | 0.5 | -0.1374 | 0.569 |
| regime_adx | range(<20) | 47 | 0.34 | -0.8842 | -0.1778 |
| hour_bucket_6h | h0 | 19 | 0.211 | -1.2714 | -0.565 |
| hour_bucket_6h | h6 | 16 | 0.25 | -1.1521 | -0.4457 |
| hour_bucket_6h | h12 | 14 | 0.714 | 0.7172 | 1.4236 |

LOW POWER disclosure: n=50 trades total; bucket lifts are exploratory
evidence for Y6 variant proposals ONLY (each variant = NEW prereg + full gate).

## B) Scenario-level: committed battery corpus (v10_cells.jsonl)

Rows: 29586 scenarios (historical replays behind them; aggregates only).

- total historical trades behind rows: 5506988 (NEVER re-summed as forward)
- rows with exp_R>0: 8577 scenarios (1189803 trades)

### Weighted expectancy by feature (weights = row trade count n)

| feature | bucket | trades | weighted exp_R |
|---|---|---|---|
| session | all | 2108622 | -0.1666 |
| session | asia | 845587 | -0.1549 |
| session | london | 841262 | -0.1692 |
| session | ny | 721098 | -0.162 |
| session | overlap | 401155 | -0.1836 |
| session | kill_london | 319194 | -0.1498 |
| session | kill_ny | 270070 | -0.1743 |
| regime | all | 2967975 | -0.1621 |
| regime | trend | 1432240 | -0.1555 |
| regime | range | 1106773 | -0.1864 |
| tf | m15 | 2671732 | -0.2272 |
| tf | h1 | 1459196 | -0.1243 |
| tf | m30 | 843217 | -0.114 |
| tf | h4 | 506481 | -0.0589 |
| tf | d1 | 26362 | 0.1682 |
| klass | trend | 3227546 | -0.1409 |
| klass | meanrev | 1786620 | -0.2329 |
| klass | breakout | 430658 | -0.095 |
| klass | session | 35802 | -0.0785 |
| klass | daily | 26362 | 0.1682 |
| asset | fx_metal | 3227812 | -0.1025 |
| asset | crypto | 2279176 | -0.2541 |
| exit_family | R3 | 2252066 | -0.0749 |
| exit_family | atr_trail | 1210649 | -0.2527 |
| exit_family | be1r_t | 937810 | -0.252 |
| exit_family | R2 | 865394 | -0.2095 |
| exit_family | mm | 208285 | -0.0973 |
| exit_family | partial | 19218 | -0.0653 |
| exit_family | R4 | 13566 | 0.2764 |

## Actionable-filter candidates (Y6 proposals; each = NEW prereg + P1-P5 gate)

- trade-level: session_utc=london (n=11, lift=+1.066)
- trade-level: session_utc=overlap (n=10, lift=+0.931)
- trade-level: session_utc=asia (n=27, lift=-0.715)
- trade-level: weekday=sat (n=20, lift=+2.843)
- trade-level: weekday=fri (n=14, lift=-1.698)
- trade-level: weekday=sun (n=16, lift=-2.068)
- trade-level: risk_frac_quartile=q1 (n=12, lift=+0.569)
- trade-level: hour_bucket_6h=h12 (n=14, lift=+1.424)
- trade-level: hour_bucket_6h=h6 (n=16, lift=-0.446)
- trade-level: hour_bucket_6h=h0 (n=19, lift=-0.565)
- scenario-level: favor session=kill_london (trades=319194, wexp_R=-0.150)
- scenario-level: favor regime=trend (trades=1432240, wexp_R=-0.155)

## Honest limitations

- historical TRADE-LEVEL corpus unavailable in this environment (V1: bars/trades
  VPS-local; data/ deleted from working copy). Trade-level anatomy uses the 50
  FORWARD trades only; scenario-level uses committed aggregates.
- MAE/MFE, VWAP/EMA distance, candle-pattern features NOT in the tuple schema;
  not fabricated. Candidate feature additions require engine-side re-run on the
  historical VPS data (owner decision) or forward accrual.
- Track A/B forward trades = 0 today; their anatomy accrues as forward occurrences build.
- no counters changed; nothing summed for promotion; PASS SET=0 unchanged.

## v25 cycle-1 refresh (2026-12-16, Z1+Z3 evidence)

Session/regime lifts (forward Track C, n=50 — selection-biased extremes, LOW POWER,
no inference): asia-session entries and sun/fri entries carry the most negative lifts;
consistent with the pre-registered Track D session-filter rationale tested this cycle.

New v25 evidence integrated:
- Z1 under-power diagnosis: Track A/B H4/H1 accrual 0-0.25 signals/day (t200 400-800d or
  NEVER); 10/35 cells data-blocked (no 15m wired for SI=F/CHFJPY=X); 6 h4 cells blocked
  (h1 ctx ~1600 < 2400); pool mechanic (<30-signal cells unpooled) disclosed. Only
  XAUUSD m15 cells accrue (Track A V10-017853: 2.75/day; Track C round_number_fade:
  12.5/day — WR 36% PF 0.58 exp −0.71 at n=50, losing).
- Z3 Track D cycle-1 (n per variant 2.4k-40k OOS, deep evidence): NO anatomy of winners
  because there are none — crypto fast-TF variants are uniformly negative (WR 19.5-41.3%,
  exp −0.17..−1.12R; BH-FDR rejects all 18 crypto; PBO 0.88). Feature-wise: the only
  cell with expR>0 was XAUUSD m15 vol_breakout (n=18, insufficient) — consistent with the
  battery's metals-biased edge map; crypto needs its own strategy species, not a TF transfer.
- Broker M1 (ACTIVATED, instance-3) now accrues 4-symbol closed-M1 (EURUSD/XAUUSD/XAGUSD/
  CHFJPY) — future anatomy gains spread-at-entry (real, per-minute) once cross-check
  coverage builds; not yet computed (disclosed).

Anatomy conclusion unchanged: profitable anatomy so far points to metals/FX h4/h1
mean-reversion-with-trend pullbacks in specific sessions; fast-TF crypto is a confirmed
negative space at current cost structure. Winners-vs-losers distribution updates only on
real forward occurrences (Track A/B at 0 counted; Track C n=50).

## v26.1 refresh (2026-12-16, cycle-1 after data fixes)

Forward anatomy now has real signal flow (data-starvation fixed; STARVED_CELLS 9/17 -> 0/17):

- Track A (pullback_ma long, XAUUSD m15 cell V10-017853): 11 cell-level forward trades in 4.06d,
  WR 45.45%, PF 0.33 — small n, losing so far; h4 Track A cells (XAGUSD/CHFJPY) load and replay
  with 0 signals yet (honest). Rate 2.71/day -> n200 ~2027-02-28 (linear, regime-dependent).
- Track B (squeeze_break + vol_breakout_lowvol, 14 cells): 10 forward trades (7 arrived within
  the first hour after the 15m unblock: XAGUSD m15 n=5, CHFJPY m15 n=2, XAUUSD m15 n=2,
  XAUUSD h1 n=1) — rate 2.46/day -> n200 ~2027-03-07.
- Portfolio counter semantics: forward_paper_trades stays 0 until a cell reaches the
  pre-registered n>=30 trades-save threshold (pool assembly prerequisite) — cell-level n is the
  honest flow; engine semantics untouched.
- Session/regime lift measurement resumes once the m15 cells accumulate; h4 contribution starts
  from ~zero by construction (low per-bar signal frequency) — that was the slow-TF under-power
  cause, now documented (ledger lessons 17-19).
- Broker M1 (ACTIVE, isolated) keeps accruing 4-symbol closed-M1 for cost calibration and
  cross-check; counted source remains exchange feeds (R9/AD-017).

Anatomy conclusion unchanged: profitable anatomy points to metals/FX mean-reversion-with-trend
pullbacks in specific sessions; crypto fast-TF is a confirmed negative space at current cost
structure (Track D retired, not revived). Winner-vs-loser distribution updates only on real
forward occurrences; PASS SET = 0.
