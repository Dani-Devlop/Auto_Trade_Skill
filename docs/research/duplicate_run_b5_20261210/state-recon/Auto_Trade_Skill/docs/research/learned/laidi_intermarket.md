# Learned: Currency Trading and Intermarket Analysis (Ashraf Laïdi)

**book_id:** laidi_intermarket · **author:** Ashraf Laïdi (Bloomberg Press/Wiley, 2008 — title pages verified in chunk_1) · **source sha256:** `9ab2824c167c…` · **pages:** 305 (pdf) · **distilled entries:** 523 · **figure notes:** 95 (68 figure + 27 table) · **needs_ocr pages:** 11 (front matter, blank versos, index)

Page convention: cites below are pdf pages; running heads give book p. = pdf p. − 24 (pdf p.25 = book p.1; verified at every chapter break).

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Three chunks cover 305 pages with full page accounting (255 actionable + 50 skipped: front matter, bibliography 273-274, author bio, blanks 276/304, index 277-303, back cover); nothing unaccounted.
- Correlations, spread thresholds and historical episode numbers copied from source text/charts; chart-derived values flagged where the printed axis was the only source.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/laidi_intermarket/ (chunk_1..3).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-102 | 85 | 187 | 34 | 8 |
| chunk_2 | 103-204 | 102 | 212 | 34 | 1 |
| chunk_3 | 205-305 | 68 | 124 | 27 | 2 |
| **total** | 1-305 | **255** | **523** | **95** | **11** |

- actionable pages (255): 255 of 305 total
- skipped (50 range entries): front matter/title/copyright, bibliography (p.273-274), author bio (p.275), blanks (p.276, 304), index (p.277-303), back cover (p.305)
- pages missing from accounting: none

## Entry kinds (S4)
| kind | count |
|---|---|
| analysis | 172 |
| figure | 89 |
| parameter | 83 |
| rule | 46 |
| definition | 31 |
| principle | 30 |
| example | 17 |
| warning | 15 |
| condition | 10 |
| macro | 10 |
| table | 6 |
| strategy/system_design/formula/other | 25 |

## Doctrine areas (S5)
| area | count |
|---|---|
| intermarket | 132 |
| fx | 130 |
| macro | 122 |
| portfolio | 27 |
| commodity | 26 |
| backtest | 19 |
| risk | 13 |
| system_design | 11 |
| analysis | 9 |
| seasonality | 9 |
| validation/execution/rates/other | 22 |

## Definitions
- **Aggregate currency return** (p.75, 78): yearly % change vs each of the other seven majors, aggregated and ranked — the cross-sectional strength meter.
- **Asset market model** (p.77): FX priced by cross-border portfolio flows; only ~1% of FX turnover is trade-related.
- **Equity/gold ratio** (p.43, 261): equity index priced in gold; peaks every 35-40 years, fully retraces to pre-advance lows — the real-vs-monetary regime gauge.
- **Anti-dollar** (p.39): EUR as the mirror currency to USD moves (USD index: EUR 57.6%, JPY 13.6%, GBP 11.9%, CAD 9.1%, SEK 4.2% — p.118).
- **Carry trade** (p.110, 137): borrow low-yield funding currencies (JPY, CHF), invest in high-yielders; return = differential ± FX move.
- **Risk appetite** (p.135, 145): willingness to lever; the lead FX dynamic since 2005 — gauges: VIX, junk spreads, regional equities, CME funding-currency futures.
- **Yield-curve inversion** (p.165-166, 250): 10Y-2Y short-above-long; inversion precedes Fed cuts and USD weakness; spread peaks precede hikes and USD/JPY bottoms.
- **Gold/oil ratio** (p.178-182): gold ÷ oil; 20-30% declines from highs preceded each of the last five US recessions; monthly gold-oil correlation 78% (1972-2007).
- **Twin deficits** (p.186-194): current-account + budget deficits; CA ≈ 90% trade balance since 1995; TICS flows expose the financing mix.
- **Commodity supercycle** (p.248): structural advance averaging 17 years; current cycle began 2001-02.
- **Commodity currencies** (p.235): AUD, NZD, CAD, BRL primary; NOK, RUB, CLP, PEN secondary; ARS excluded (managed band).

## Key parametrized rules (S6 — the critical section)
1. **Gold-USD inverse** (p.30, 39): corr −0.84 (Jan 1999-May 2008); rolling 6-month: USDX −0.53, EUR/AUD +0.53.
2. **Carry P&L identity** (p.110, 137-138): return = differential ± FX; a 6% adverse move erases a 3-5% differential; leverage at 7% funding turns ±40% into −357%/+1,837% on equity (p.135-136).
3. **Carry-unwind triggers** (p.138): high-yielder decline; funding-currency rise; high-yielder hikes end; funding CB hikes; sudden risk-off — VIX spikes mark systemic episodes (p.148-150).
4. **Risk-off response table** (p.158-160): 13 equity-selloff events 1999-2008 — JPY/CHF strengthen in 9 of 13; JPY amplified 4-8pm EST on thin liquidity (p.147).
5. **Curve timing** (p.165-166, 176, 254): inversions lead recessions 12-18 months (6/8 since 1957, 2 false); every inversion → Fed cuts; 1989: USDX peak +5 months post-inversion, cuts +18 months; spread peaks lead first hike by 8-13 months and USD/JPY bottoms by 2-21 months (4 cycles).
6. **Gold/oil-recession rule** (p.179, 182): last 5 recessions preceded by 20-30% ratio declines (4/5 confirmed); ratio bottom ≈ short-rate peak.
7. **Dollar-CA elasticity** (p.190): −47% USD (1985-94) → 4 years of deficit shrinkage; +47% (1995-2001) → deficit 1.5%→4.8% of GDP.
8. **Correlation regime flag** (p.232): 4-week USD-gold/oil correlations ≈ −0.80 = weak-dollar/commodity-bull regime (2008); mixed when USD and commodities rise together (2000-02, 2005).
9. **Metal-currency beta** (p.246): copper +84% (Oct 2007-May 2008) → PEN +11% > AUD +7%; ZAR decoupled (production −73% since 1970) — rank by China-bound export share.
10. **Oil-currency ranking** (p.242-243): since Jan 2002 NOK/CAD lead RUB/MXN across all windows; two-stage oil effect on CAD (initial move follows oil, medium-term can reverse) — p.280.
11. **Trend persistence** (p.266): 18/20 USD down-years and 17/18 up-years 1971-2008 occur in ≥2-year runs; only 1990/1998/2005 are singles.
12. **Equity/gold projection** (p.261): 1999 peak → reversion leg 7-15 years; reaching 1980s lows needed ≈ −70% ratio (stocks −15% + gold +50% window 2008-2015).
13. **AUD copper tail** (p.89, 101): trailing 3-6 month copper change dominates AUD returns (2000: +31% year → −3% final months → all-time low).
14. **Politics overlay** (p.265-270): 7/20 USD down-years under unified same-party control; weakest-dollar Treasury cohorts non-Wall-Street; 6/8 recessions under Republican White House.

## Playbook candidates (14, candidate status)
- LA-gold-usdx-inverse (p.30): fade USDX rallies when rolling 6-month gold-USDX corr < −0.4 at gold highs.
- LA-copper-aud (p.101): long AUD when trailing 3-6-month copper change positive; short on negative turn.
- LA-cad-oil (p.87): long CAD when oil rises >20% in a 5-month window.
- LA-rank-rotation (p.47, 75, 78): monthly-rank 8 majors by aggregate returns; long top vs short bottom.
- LA-fed-cuts-usd (p.91): long USD in global recession years when the Fed cuts boldest among G7 (2001 template).
- LA-vix-toggle (p.133, 151, 160): VIX rising + equities falling → flip high-yielder longs to JPY/CHF or close carry.
- LA-jpy-window (p.147): restrict risk-off JPY entries to 16:00-20:00 EST.
- LA-spread-confirm (p.158): require junk-spread widening before adding risk-off exposure (false-signal filter).
- LA-carry-exit (p.138): unwind carry when target tightening ends, funding CB hikes, or FX leg moves ~6% adverse.
- LA-curve-usd (p.165-166, 175-176, 250): 10-2 inversion → short-USD bias 12-18 months + equity de-risk; spread peak → pre-position USD/JPY long.
- LA-goldoil-macro (p.179, 182): 20-30% gold/oil decline from highs → cut USD exposure, expect Fed easing.
- LA-metal-beta (p.246-247): rank metal currencies by copper/China exposure; long PEN/CLP vs AUD; fade ZAR.
- LA-oil-rank (p.242-243): long NOK or CAD vs MXN/RUB on rising oil.
- LA-gold-hedgebook (p.225-226): bullish gold on record-low producer hedge books + rising ETF/COT longs.
