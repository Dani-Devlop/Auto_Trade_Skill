# Learned: Currency Momentum Strategies (Menkhoff, Sarno, Schmeling & Schrimpf)

**book_id:** menkhoff_currency_momentum · **authors:** Lukas Menkhoff, Lucio Sarno, Maik Schmeling, Andreas Schrimpf · **source:** BIS Working Papers No 366 (Monetary and Economic Department, December 2011) — working-paper version of the JFE-published paper; identified from title page (pdf p.1) · **source sha256:** `dc204925f1ec…` · **pages:** 89 (pdf) · **distilled entries:** 208 · **figure notes:** 113 (22 figure + 91 table) · **needs_ocr pages:** 1 (appendix divider, empty by nature)

Page convention: pdf p.1-2 are BIS cover/imprint; printed page = pdf p. − 3 (title/abstract p.3 = printed p.1). Cites below are pdf pages.

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Single chunk covers all 89 pages with full page accounting (81 actionable + 8 skipped: BIS boilerplate p.2, references p.46-51, appendix divider p.72); nothing unaccounted.
- All headline statistics (returns, t-stats, Sharpes, turnover, net-of-cost figures) copied exactly from tables; the working-paper vintage is flagged so the JFE typeset version is not confused with this source.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/menkhoff_currency_momentum/ (chunk_1).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-89 | 81 | 208 | 113 | 1 |
| **total** | 1-89 | **81** | **208** | **113** | **1** |

- actionable pages (81): 81 of 89 total
- skipped (8): p.2 BIS copyright/ISSN boilerplate; p.46-51 references (5 pp); p.72 appendix divider
- pages missing from accounting: none

## Entry kinds (S4)
| kind | count |
|---|---|
| table | 91 |
| analysis | 51 |
| figure | 22 |
| definition | 14 |
| parameter | 12 |
| condition | 7 |
| principle | 5 |
| formula | 3 |
| example | 2 |
| warning | 1 |

## Doctrine areas (S5)
| area | count |
|---|---|
| momentum | 66 |
| fx | 41 |
| portfolio | 28 |
| cost | 19 |
| backtest | 17 |
| risk | 15 |
| analysis | 12 |
| validation | 6 |
| seasonality | 4 |

## Definitions
- **Currency excess return** (p.14): rx(t+1) = i(k,t) − i(t) − Δs(t+1) ≈ f(t) − s(t+1); monthly log rates, 1-month forward maturity.
- **MOM(f,h)** (p.16): dollar-neutral sextile sort — long top sixth on lagged f-month excess returns, short bottom sixth, held h months, monthly rebalance for h=1.
- **Net-return convention** (p.14-15): forward leg crossed every month; spot leg crossed only on portfolio entry/exit; BBI/Reuters indicative spreads make this a conservative lower bound.
- **Momentum2** (p.20): momentum-of-momentum — rank 144 (f,h) strategies on trailing returns, form 9 portfolios, long best ninth / short worst ninth.
- **IVOL** (p.35): absolute residual of the monthly regression on constant + Dollar factor + HMLFX; median split, lagged.
- **CRISK / XSTAB** (p.36): ICRG composite country risk and exchange-stability risk, log deviation from the US rating (from Jan 1985).
- **Limits to arbitrage** (p.7): momentum risks not captured by covariance measures that impede exploitation — the paper's organizing explanation.
- **Turnover** (p.31): share of constituents switched per month; >70%/month at f=h=1 (High 74.3%, Low 72.2%, average 77.8%).

## Key parametrized results (S6 — the critical section)
1. **Baseline returns** (p.16-18): MOM(1,1) 9.46% p.a. [t 5.31], SR 0.95; MOM(6,1) 8.54% [4.78], SR 0.79; MOM(12,1) 6.16% [3.40], SR 0.61 — gross, 1976:01-2010:01, up to 48 currencies vs USD.
2. **Holding-period decay** (p.18): only h=1 survives; 9.46% → 5.75% p.a. by h=12 — momentum is short-horizon.
3. **Spot-driven** (p.18): H-L returns almost entirely spot changes, not interest differentials.
4. **Carry independence** (p.26): double sort FD × momentum — H-L 5.06% (high-FD) vs 5.36% (low-FD); combined quadrant (high-momentum + high-FD long, low/low short) 10.52% p.a.; momentum-carry H-L correlation ≈ 0 (0.04/0.01/0.07); in 2007-09 momentum +0.80%/month vs carry −0.05%.
5. **Skew** (p.24): momentum +0.06 vs carry −0.69 — momentum lacks carry's crash profile.
7. **Time robustness** (p.32 + appendix): subperiod/crisis-window/rolling checks rather than calendar effects; post-Jan-1992 net MOM(1,1) 7.27% [2.85] (Table A.11); the committed slice contains no calendar-seasonality test (audit canary).
7. **Factor resilience** (p.33): macro regressions R² ≈ 0 (exception: MOM(12,1) loads global FX vol, β −4.29); FF3+UMD alphas 8.73/8.02/5.16% p.a.; technical-rule controls (MA crossovers) leave alphas 6.9-7.8%, max R² 26%.
8. **Under/overreaction hump** (p.27): Fama-MacBeth coefficients 0.16/0.30/0.28 (l = 1/6/12, all t ≥ 4); continuation peaks 8-12 months post-formation, reversal beyond — equity-like.
9. **Costs** (p.30-31): full quoted spreads cut MOM(1,1) 9.46% → 3.92% net [2.20] (f=3: 4.41%); effective spreads at 75%/50% of quoted → 5.28%/6.64% [2.98/3.76]; winner/loser spread markup 2.5-7bp/month; post-Jan-1992 net 7.27% [2.85].
10. **Universe scope** (p.19, 38): profit plateaus near N=36 currencies; developed-15-only net ≈ 0.79% p.a. — EM minors are the profit pool.
11. **IVOL/risk halves** (p.35-37): high-IVOL half 8.09% vs low 3.97%; high-ICRG-risk half 8.72% vs low insignificant — profits concentrate where limits to arbitrage bind.
12. **Tradability filters** (p.39-40): Chinn-Ito >0/>1, broker restrictions, ex-NDF (8 EM currencies excluded) — H-L stays 6.36-10.52% p.a. across filters; 8.10% ex-NDF.
13. **Momentum2** (p.20-21): B-W 7.67% p.a. [4.31] at L=1; profits robust to lookback L ∈ {1..120}.
14. **Pegs distort** (p.43, 11): excluding EMS-type pegs lifts cumulative MOM(1,1) ≈ 40% → ≈140% (1990-98 window).

## Playbook candidates (9, candidate status)
- CM-FX-MOM-1M (p.16-18): monthly sextile sort on 1-month lagged excess return, hold 1 month; 9.46% gross [5.31] / 3.92% net of full quoted spreads.
- CM-FX-MOM-6M (p.18): 6-month lookback, hold 1 month; 8.54% [4.78].
- CM-FX-MOM-12M (p.18): 12-month lookback, hold 1 month; 6.16% [3.40].
- CM-FX-MOM2 (p.20-21): re-rank all (f,h) strategies monthly on trailing 1-month returns; long best ninth, short worst ninth; 7.67% [4.31].
- CM-FX-MOM-CARRY-COMBO (p.26): long high-momentum + high-forward-discount, short low/low; 10.52% p.a.
- CM-FX-IVOL-FILTER (p.35-36): trade momentum only above-median IVOL; 8.09% vs 3.97%.
- CM-FX-CRISK-FILTER (p.37): restrict to above-median ICRG country-risk half; 8.72%.
- CM-FX-AVOID-PEG-CLUSTERS (p.43): exclude tightly pegged/EMS-type currencies.
- CM-FX-UNIVERSE-SCOPE (p.19, 38): universe ≥36 currencies incl. EM minors; budget >70%/month turnover and 2.5-7bp/month corner-currency spreads.
