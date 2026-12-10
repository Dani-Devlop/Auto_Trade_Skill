# Learned: Day Trading and Swing Trading the Currency Market (Kathy Lien)

**book_id:** lien_day_swing_currency · **author:** Kathy Lien (Wiley, 3rd ed., © 2016 — copyright page verified in chunk_1; chunk_2's initial "2nd ed" guess corrected by the copyright page) · **source sha256:** `ef81cef64b7e…` · **pages:** 292 (pdf) · **distilled entries:** 466 · **figure notes:** 42 (26 figure + 16 table) · **needs_ocr pages:** 8 (front matter, chart-only and index pages)

Page convention: cites below are pdf pages; running heads give book p. = pdf p. − 14 (pdf p.67 = book p.53).

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Three chunks cover 292 pages with full page accounting (217 actionable + 75 skipped, chart-only/index pages reasoned in chunk files); nothing unaccounted.
- All pip figures, rates and event-day statistics copied from source tables (2004 EURUSD data-move table, 2013-14 session ranges); no invented parameters.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/lien_day_swing_currency/ (chunk_1..3).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-98 | 79 | 163 | 22 | 5 |
| chunk_2 | 99-196 | 65 | 150 | 14 | 1 |
| chunk_3 | 197-292 | 73 | 153 | 6 | 2 |
| **total** | 1-292 | **217** | **466** | **42** | **8** |

- actionable pages (217): 217 of 292 total
- skipped (75 range entries): title/copyright/front matter, 13 chart-only pages, blank p.200, appendix-less index (pdf 283-291), back cover — reasons per chunk
- pages missing from accounting: none

## Entry kinds (S4)
| kind | count |
|---|---|
| analysis | 114 |
| rule | 77 |
| example | 58 |
| definition | 52 |
| parameter | 34 |
| strategy | 26 |
| figure | 26 |
| principle | 25 |
| condition | 21 |
| table | 16 |
| warning | 16 |
| formula | 1 |

## Doctrine areas (S5)
| area | count |
|---|---|
| macro | 202 |
| analysis | 67 |
| entry | 43 |
| intermarket | 37 |
| execution | 28 |
| risk | 21 |
| fx | 11 |
| portfolio | 11 |
| exit | 11 |
| system_design | 11 |
| psychology | 9 |
| momentum/seasonality/sizing/backtest | 11 |

## Definitions
- **OTC FX market** (p.15): decentralized dealer network, 24h, no central exchange/clearing house; all exchange-traded FX prices off spot.
- **Balance of payments** (p.47, 55): trade + capital accounts; zero equilibrium sustains valuation — the master FX direction model.
- **Purchasing power parity** (p.58-59): basket-equality equilibrium rate; 5-10 year valuation tool (Big Mac, OECD), not timing.
- **Interest rate parity** (p.59): forward premium/discount should equal the rate gap (US 3% vs JP 1% → USD −2% forward); empirically weak.
- **Risk reversal** (p.96, 201): 25-delta call IV minus put IV — the options-market positioning poll FX uses because spot volume is unobservable and COT lags 3 days.
- **Perfect order** (p.98, 157): SMA stack 10>20>50 (100/200 below) — the strongest early-trend momentum signature.
- **Double Bollinger Bands (DBB)** (p.121): price beyond a 1-SD band = trend regime; between the two 1-SD bands = range regime — the book's master regime switch.
- **Double zeros** (p.125): round numbers with two trailing zeros; stops cluster beyond, take-profits at the level — fade asymmetry.
- **Carry trade** (p.167-169): long high-rate vs short low-rate currency; earns the differential (AUD 4.75% − CHF 0.25% = 4.50%) minus adverse spot moves.
- **Invisible floor** (p.210-211): fear of repeated intervention that caps downside; intervention days can triple the ~100-pip daily range.

## Strategy specs (the critical section — parameters as printed)
1. **Regime classifier** (p.90, 95): ADX(14) < 20 falling + narrow Bollinger + RR ≈ 0 → range mode; ADX(14) > 25 rising + perfect MA order + one-sided RR → trend mode.
2. **DBB top/bottom** (p.117): between-band position, close across the 1-SD band; stop 50 pips below (long) / 30 above (short) the band; half at 1R → BE, rest 2R or trail; entry 5pm NY.
3. **DBB new trend** (p.121-124): close beyond 1-SD band after two candles inside; 65-pip stop; +50 pips half-out, +195 remainder.
4. **Double-zero fade** (p.126-127): 15-min; enter 10-15 pips before the double/triple zero; 20-pip stop beyond figure; half at 1R → BE → trail; quiet days, crosses/commodity pairs only.
5. **The real deal** (p.131-133): GBPUSD 6-7 GMT NY range; ≥25-pip stop-run + reversal; stop-entry 10 pips beyond opposite extreme; 35-pip stop; +50 half → BE, +105 remainder.
6. **Inside-day breakout** (p.137-139): ≥2 inside days; stop-entry 10 pips beyond prior inside-day extreme; stop-and-reverse bracket 10 pips beyond nearest extreme; 2R exit or trail.
7. **The fader** (p.143-144): ADX(14) < 20 falling; ≥15-pip false sweep of prior-day extreme; entry beyond opposite extreme; ≤20-pip stop; half at 1R → BE → trail; skip NFP-class days.
8. **20-day breakout** (p.149-151): 20-day high → two-day low within a day → buy the 20-day break within 3 days; stop beyond two-day extreme; half at 1R → BE → trail.
9. **Channel bracket** (p.153-154): entries 10 pips beyond both channel lines; stop at opposite line; 2R exit (half-at-1R + trail when risk > 20 pips).
10. **Perfect-order entry** (p.157-162): SMA stack + ADX(14) rising > 20; enter 5 candles after formation; stop at crossover-day extreme (fallback 20-day SMA); exit on 10/20 cross-back; skim at +250-300 pips.
11. **Risk doctrine** (p.101-103): move stop to breakeven once profit = initial risk; reward:risk ≥ 2:1; risk ≤ 2% equity per trade; SAR stop swap once SAR crosses entry.
12. **Event sizing** (p.76-78): NFP full size (124 pips 20-min / 193 daily, 2004 stats), GDP half size (43/110); 15-30 minute reaction window (p.79); range systems stand aside NFP day.
13. **Session filter** (p.68-73): day-trade the 8am-12pm EST US-Europe overlap ≈70% of European / ≈80% of US session range; 2013-14 ranges: EURUSD 51/87/78 pips (Asia/Europe/US), GBPJPY 140 London.
14. **Correlation guard** (p.82-84): block same-direction entries at 1-month |corr| > ~0.9 (EURUSD/NZDUSD +0.94; EURUSD/USDCHF −0.99); recompute 1/3/6/12-month windows monthly.
15. **Risk-reversal contrarian** (p.201-204): RR = 25Δ call IV − 25Δ put IV; extremes = contrarian zones, chart-marked thresholds time turns.
16. **Vol term-structure regime** (p.206-208): 1M vs 3M implied vol — ST << LT → breakout watch; ST >> LT → range/fade; range positions force-exit when ST vol collapses adversely.
17. **Intervention rules** (p.209-215): bet with official warnings, never against; mandatory stops; expect 150-250 pip bursts; coordinated follow-through preferred (BoJ 2011/2015, ECB 2000 cases).
18. **Bond-spread direction** (p.199, 233): big 10-yr spread move without a pair move = imminent pair move; widening DE−US spread = long EURUSD bias (up to a year of lag).
19. **Currency-profile filters** (p.219-281): per-currency central-bank template (Fed/ECB/MPC-RPIX 2.5%/SNB/BoJ-MoF/RBA 2-3%/RBNZ OCR ±25bp/BoC MCI 3:1) + commodity leads (gold-AUD ~80%, gold-CAD 0.67, oil two-stage, dairy-NZD) + JPY fiscal-year-end flows.

## Playbook candidates (16, candidate status)
- LK-DBB-TOPBOTTOM LK-DBB-NEWTREND LK-DBB-REGIME-FILTER LK-DZERO-FADE LK-REALDEAL LK-INSIDEDAY-BO LK-FADER LK-20DAY-BO LK-CHANNEL-BRK LK-PERFECT-ORDER LK-RR-CONTRA LK-VOL-REGIME LK-CARRY-REGIME LK-COMMODITY-LEAD LK-RATESPREAD-TREND LK-SESSION-RANGE (full parameterizations in Strategy specs above; event-sizing and correlation guards are global gates)
