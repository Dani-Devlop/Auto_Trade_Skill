# Learned: The Obstinate Passion of Foreign Exchange Professionals: Technical Analysis (Menkhoff & Taylor)

**book_id:** menkhoff_taylor_obstinate · **authors:** Lukas Menkhoff, Mark P. Taylor · **source:** Journal of Economic Literature, Vol. XLV (December 2007), pp. 936-972 (verified from title page) · **source sha256:** `f66fc2c189f5…` · **pages:** 37 (pdf) · **distilled entries:** 122 · **figure notes:** 20 (7 figure + 13 table) · **needs_ocr pages:** 0

Page convention: pdf p.1 = journal p.936 (offset +935); cites below are pdf pages.

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Single chunk covers all 37 pages with full page accounting (32 actionable + 5 skipped: journal cover matter and reference lists p.33-37); nothing unaccounted.
- Survey percentages (SF1-SF6) and profitability-study results copied exactly from the text and tables; journal-page mapping noted for citation cross-checks.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/menkhoff_taylor_obstinate/ (chunk_1).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-37 | 32 | 122 | 20 | 0 |
| **total** | 1-37 | **32** | **122** | **20** | **0** |

- actionable pages (32): 32 of 37 total
- skipped (5): journal front matter; reference lists (pdf p.33-37)
- pages missing from accounting: none

## Entry kinds (S4)
| kind | count |
|---|---|
| analysis | 51 |
| definition | 19 |
| table | 13 |
| figure | 7 |
| principle | 9 |
| condition | 8 |
| rule | 6 |
| parameter | 5 |
| example | 3 |
| warning | 1 |

## Doctrine areas (S5)
| area | count |
|---|---|
| analysis | 44 |
| fx | 25 |
| psychology | 18 |
| validation | 15 |
| backtest | 12 |
| portfolio | 8 |
| system_design | 7 |
| risk/entry/exit | 6 |

## Definitions
- **Technical analysis** (p.1): forecasting price moves from inductive analysis of past price/volume data, qualitative or quantitative.
- **Trend-following vs oscillator** (p.3): momentum-type rules profit only in definite trends; overbought-oversold gauges anticipate reversal.
- **RSI** (p.4): 100·U/(U+D) over ~14 days; 70/30 overbought/oversold triggers.
- **Filter rule** (p.4): buy after >x% rise from most recent low; sell after >x% fall from most recent high.
- **Data snooping** (p.14): dataset reuse inflating apparent skill; detected by White's reality-check bootstrap.
- **Information ratio** (p.17): mean excess return / σ; √T × IR ≈ t-ratio — IR 0.5 needs ~11 years to clear 5% significance.
- **Coordination channel** (p.25): intervention coordinates fundamentalists to re-enter after TA-driven trends.
- **Big figures** (p.27): round levels (1.6100/1.6150) where stop-loss and take-profit orders cluster (Osler 2003, ~10,000 customer orders).
- **SF1-SF6** (p.5-6, 12): the paper's six stylized facts on TA usage and profitability.

## Key findings (S6 — the critical section)
1. **SF1 — near-universal use** (p.5-6): eight questionnaire studies (1988-2001; London, Frankfurt, Hong Kong, Singapore, Tokyo, New York, Zurich) — ~90%+ of FX professionals use TA; marginals increasingly weight it at short horizons.
2. **SF2 — complementary** (p.7-9): TA is blended with fundamentals; mutual exclusivity ≤10%; average TA weight 30-53% of the mix.
3. **SF3 — horizon effect** (p.7-8): TA weight rises as the horizon shortens — dominant intraday, marginal beyond months.
4. **SF4 — profitability** (p.11-12, 14-15): excess returns survive realistic transaction costs and interest carry; MA + channel-breakout rules 1%-significant on 7 USD rates after White reality-check (Qi-Wu 1973-98); LeBaron 1999 >5%/yr on MA rules — profits concentrate around intervention episodes.
5. **SF5 — volatility link** (p.12): volatile currencies yield higher TA profits.
6. **SF6 — instability** (p.12, 18): performance unstable over time; 1970s MA profits largely vanished in the 1990s.
7. **Significance arithmetic** (p.17): √T × IR ≈ t; IR 0.5 → ~11 years for 1.645 — short backtests cannot certify TA skill.
8. **Explanation verdict** (p.28-31): irrationality profile rejected (chartists indistinguishable in age/education/seniority, χ² p > 0.23); intervention only partly explains profits (Neely: intervention chases the same trends); best-supported channel — TA informs on nonfundamental influences: order clustering at big figures, psychology, self-fulfilling loops.
9. **MA profitability band** (p.26): short MA 5-10 days vs long MA ≤ ~150 days (Saacke 2002).
10. **Round-number mechanics** (p.27): support reverses downtrends at clusters; breakouts accelerate after breaks — stops and targets should respect the clusters.
11. **Options overlay** (p.18): put-call open-interest overlay lifts MA-rule returns.
12. **Volatility reducer** (p.22): TA overlay cuts return volatility at similar profit (Curcio-Goodhart).

## Playbook candidates (8, candidate status)
- OP-horizon-weight (p.7): tilt technical signals intraday (TA weight rises as horizon falls); fundamental weight beyond months.
- OP-blend (p.7-9): backtest TA+fundamental hybrids; exclusivity ≤10% is the norm among professionals.
- OP-cost-realism (p.12): charge realistic spreads + carry; profits shrink but survive (SF4).
- OP-vol-screen (p.12): tilt TA rules toward higher-volatility pairs (SF5).
- OP-patience-test (p.17): demand ~11 years of IR-0.5 persistence before declaring 5%-significant skill.
- OP-instability-watch (p.12, 18): monitor rolling rule-vs-benchmark spreads; expect significant underperformance stretches (SF6).
- OP-round-levels (p.27): place stops/targets with big-figure order clusters in mind; anticipate reversals at support, acceleration after breaks.
- OP-intervention-regime (p.24-26): treat strong short-run trends near intervention as a distinct regime; MA profits concentrate there (LeBaron >5%/yr).
