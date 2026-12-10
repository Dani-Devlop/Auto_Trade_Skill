# Learned: Market Intraday Momentum (Gao, Han, Li & Zhou)

**book_id:** gao_intraday_momentum · **authors:** Lei Gao, Yufeng Han, Sophia Zhengzi Li, Guofu Zhou (author list verified from title page in chunk_1) · **source sha256:** `c4dfaef5c274…` · **pages:** 57 (pdf) · **distilled entries:** 149 · **figure notes:** 43 (8 figure + 35 table) · **needs_ocr pages:** 0

Page convention: pdf p.N = journal page 1:1 (no offset); cites below are pdf pages.

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Single chunk covers all 57 pages with full page accounting (51 actionable + 6 skipped: title/copyright and references); nothing unaccounted.
- All coefficients, R², Sharpe ratios and cost figures copied exactly from tables; agent full-page texts were consulted where the 600-char digest truncated sentences.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/gao_intraday_momentum/ (chunk_1).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-57 | 51 | 149 | 43 | 0 |
| **total** | 1-57 | **51** | **149** | **43** | **0** |

- actionable pages (51): 51 of 57 total
- skipped (6): title/copyright pages; references/bibliography
- pages missing from accounting: none

## Entry kinds (S4)
| kind | count |
|---|---|
| analysis | 45 |
| table | 35 |
| condition | 16 |
| definition | 12 |
| formula | 11 |
| principle | 10 |
| figure | 8 |
| parameter | 6 |
| validation | 3 |
| strategy | 2 |
| warning | 1 |

## Doctrine areas (S5)
| area | count |
|---|---|
| momentum | 82 |
| backtest | 22 |
| portfolio | 12 |
| execution | 10 |
| analysis | 10 |
| strategy | 6 |
| risk | 3 |
| validation/system_design/seasonality/entry | 4 |

## Definitions
- **r1** (p.8): first half-hour return, prior day 4:00pm close → 10:00am ET (captures overnight + early information).
- **r12 / r13** (p.8): 3:00-3:30pm and 3:30-4:00pm half-hour returns; r13 is the predictable object.
- **First-half-hour realized volatility** (p.9): from one-minute returns inside the first half hour; tercile-sort basis.
- **ROS** (p.11): out-of-sample R² vs recursive historical-mean benchmark (window through Dec 1997, extended monthly).
- **CER** (p.21-22): certainty-equivalent gain of forecast-based allocation vs historical mean, γ = 5, weights clipped [−0.5, 1.5].
- **Success rate** (p.20): % of trading days with zero or positive strategy return.
- **Late-informed investors** (p.17-18): traders executing early-arriving information late in the day, near the liquid close — mechanism one.
- **Ancerno order imbalance** (p.15): (buy − sell)/(buy + sell) institutional flow (≈10% coverage; timestamps unreliable) — mechanism two evidence.

## Key parametrized results (S6 — the critical section)
1. **Predictive regression** (p.9-10): r13 = α + β1·r1 + β2·r12; in-sample β 6.94/11.8 (×100), t 4.08, joint R² 2.6% (SPY, Feb 1993-Dec 2013, TAQ half-hour prices); out-of-sample β 3.34/5.74, ROS 1.4%/2.0%.
2. **Sign-timing strategy** (p.18): η(r1) = +r13 if r1 > 0 else −r13 → 6.67%/yr gross, Sharpe 1.08, success 54.37% vs 0.29 buy-and-hold.
3. **Agreement filter** (p.19): trade only when r1, r12 same sign; success 77.05%; 4.39%/yr all days, 8.85%/yr traded days.
4. **Mean-variance allocation** (p.21-22): w = (1/γ)·r̂13/σ̂²13, γ = 5 → CER 6.02% (r1) / 6.18% (r1+r12).
5. **Conditioning** (p.13, 23-25): joint R² 3.3% high-vol tercile vs 0.6% low; 1.1→2.3→3.1% by first-half-hour volume tercile; recessions 6.6% vs 1.0%; FOMC-minutes days R² 11.0% (timing 20.04%/yr, Sharpe 3.43); MCSI/CPI/GDP days R² 5.5/5.0/3.0; up mornings R² 4.5% vs down mornings 0.9%.
6. **Costs** (p.26-28): execution at 3:30pm ask/bid + $2-$10/side commissions; post-2005 break-even implementation shortfall 0.80-1.64%/yr — net profit survives.
7. **Replication** (p.28-29, 53-54): rule across QQQ/XLF/IWM/DIA/EEM/FXI/EFA/VWO/IYR/TLT; CER up to 17.71% (FXI) and 20.52% (IYR joint r1+r12).
8. **Overnight leg** (p.32, 56): the close→open leg carries the signal (SPY slope 7.78***); open→10am leg insignificant.
9. **Prior-day r13 reverses** (p.55): today's r13 negatively predicted by yesterday's r13 (SPY −9.12**; negative in all 11 ETFs) — do not chase the close.
10. **Mechanisms** (p.31): autocovariance decomposition θTS = θXS/(2Nσ²m) + (1′Ω1N − trΩ)/(2N²σ²m) — negative cross term explains the market-level prior-close reversal; portfolio rebalancing near the close + late-informed trading drive the r1→r13 link.

## Playbook candidates (12, candidate status)
- IM-close-trend (p.18): long/short SPY at 3:30pm on r1 sign, exit at close; 6.67%/yr, Sharpe 1.08.
- IM-agree-filter (p.19): trade only when r1 and r12 agree; 77% success.
- IM-vol-gate (p.13): enable/upsize in top first-half-hour vol tercile (R² 3.3% vs 0.6%).
- IM-volume-gate (p.13): weight by first-half-hour volume tercile (R² 1.1→3.1%).
- IM-fomc-day (p.24): always trade FOMC-minutes days (R² 11.0%, 20.04%/yr, Sharpe 3.43).
- IM-news-overlay (p.23-24): upsize on MCSI/CPI/GDP release days.
- IM-recession-tilt (p.23): larger size in NBER recessions (R² 6.6% vs 1.0%).
- IM-overnight-leg (p.32/56): predict from prior-close→open return, not open→10am.
- IM-etf-basket (p.28-29): apply the rule across the 11-ETF basket; CER to 20.52%.
- IM-no-lag13 (p.55): never chase prior-day last-half-hour direction (it reverses).
- IM-down-morning-caution (p.25): weak edge on down mornings (R² 0.9% vs 4.5%).
- IM-cost-check (p.27-28): model 3:30pm spread + $2-10/side fees; breakeven IS 0.80-1.64%/yr.
