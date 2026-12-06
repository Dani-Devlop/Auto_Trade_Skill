# Curriculum extractions (R1) — real source ingestion record

Fetched: 2026-12-06 (UTC). Method: pages fetched live (WebFetch tool + sandbox curl),
text extracted, then translated into mechanical, testable rule candidates. Every rule id
below exists in `learning/rules_registry.json` with `status=candidate` until its own
backtest card (`docs/research/cards/<id>.md`) proves otherwise. Doctrine §1.2 applies:
we learn RULES, never copy signals or claimed performance. Where a source publishes its
own backtest numbers, they are recorded as *claims*, never as our evidence.

Fetch log with verbatim failures: `data/fetch_log.json` (gitignored, summarized here),
raw page cache: `data/raw/sources/` (gitignored, sha256 in `data/manifest.json`).

## 1. BabyPips School of Pipsology — babypips.com

- **URL:** https://www.babypips.com/learn/forex (curriculum index), https://www.babypips.com/learn/forex/moving-averages (lesson)
- **Fetched:** 2026-12-06 (both live; `babypips_ma` via WebFetch). Direct curl of further lesson pages (`support-and-resistance`, `trading-breakouts-and-fakeouts`) returned **HTTP 403 (Cloudflare)** — recorded verbatim in fetch log; the curriculum index + the Moving Averages lesson were readable, and they are the teachable source used.
- **Extracted rules:**
  - `BP-MA-TREND`: price above MA + MA sloping up = uptrend context; below + down-slope = downtrend; flat MA = range (no trend trades). Lesson: "a single close above/below an MA is not a trend change".
  - `BP-MA-CROSS-10-20`: faster MA above slower MA = long context; below = short (10/20 short-term, 20/50 medium-term 4H/D1, 50/200 long-term D1).
  - `BP-MA-RIBBON-10-20-50`: three ordered MAs (10>20>50 for uptrend) as ribbon regime filter; entry on pullback toward the 20 band in an ordered ribbon.
  - SMA-vs-EMA doctrine: SMA smoother/fewer whipsaws, EMA faster/more fakeouts → both variants kept as parameters.
  - Range caveat (goes into gate logic): "MAs work best trending; in ranges S/R works better" — regime filter requirement, not a standalone rule.
- **Claimed performance:** none published (education only). No numbers copied.

## 2. TradingwithRayner (Rayner Teo) — tradingwithrayner.com

- **URLs:** https://www.tradingwithrayner.com/price-action-trading/ , https://www.tradingwithrayner.com/moving-average-crossover , https://www.tradingwithrayner.com/trend-following-strategies (403 via curl; first two fetched live via WebFetch)
- **Fetched:** 2026-12-06
- **Extracted rules:**
  - `RY-STAGE-FILTER-200`: 4 market stages on the 200-day MA — accumulation (price whips around flattening 200MA), advancing (price above rising 200MA), distribution (whip around flattening 200MA after rise), declining (below falling 200MA). Used as a *context filter* parameter for trend entries, never as a counter-trend licence.
  - `RY-MAE-20MA-CANDLE`: Market-structure (trend) + Area-of-value (pullback to respected 20MA / S/R) + Entry trigger (hammer: lower shadow 2-3× body, close in top ¼ of range; engulfing: body fully engulfs prior opposite body) → stop below trigger low, defined-R target.
  - `RY-MA-CROSS-50-200`: long 50MA cross above 200MA, short opposite, **3×ATR trailing stop**, 1% risk.
  - `RY-INSIDEBAR-BREAK`: inside-bar breakout, stop below mother-bar low.
  - S/R doctrine: draw the most obvious levels on ≥200-bar zoom-out, levels valid by number of touches (body or wick).
  - Volatility observation: tight close-clusters precede expansion (feeds range-break pre-condition).
- **Published claims (recorded as claims only, cited, NOT our evidence):** MA-cross 50/200 with 3×ATR trail on 3 markets 2000-2018: 534 trades, 43.26% win rate, 1.31%/yr; on 20 markets: 3,537 trades, 41.53% win rate, 14.30%/yr. Author's own caveat: poor on few markets, better on many → we test cross-universe aggregation.

## 3. SMB Capital — smbtraining.com

- **URL:** https://www.smbtraining.com/blog (index) and the public cheat-sheet PDF https://www.smbtraining.com/blog/wp-content/uploads/2024/03/Technical-Analysis-Range-Break-Trading-Cheat-Sheet.pdf
- **Fetched:** 2026-12-06. Blog index contains only weekly trade plans with no rules (recorded). The Range Break Trading cheat sheet PDF (274,829 bytes, sha256 in manifest) parsed successfully via pdftotext.
- **Extracted rules:**
  - `SMB-RANGEBREAK`: identify range (20 min–1h15m establishment window intraday; highs/lows = horizontal S/R), enter on the initial break with "clear change in price action / new momentum", stop $0.02 beyond the broken level (generalized: one tick beyond break extreme), **target 2:1 reward-to-risk**.
  - `SMB-RETEST-RECLAIM` (second chance): after the break, wait for retracement to the breakout level, enter on first candle closing in break direction after the retest ("TURN candle"), stop below the turn-candle low; take ½ profit at prior extreme, trail remainder.
  - `SMB-FAILED-BREAK`: price breaks the range then trades back inside = failed break; enter on first bar closing away from the broken range in reversal direction, stop below the failed-break extreme, **target = other end of the range**.
  - Range quality criteria: number of tests/responses at levels; early range = fast moves away, late range = fast approach + methodical departure; volume dry-up in range then expansion at break validates.
- **Claimed performance:** none published. No numbers copied.

## 4. Quantpedia — quantpedia.com

- **URLs:** https://www.quantpedia.com/strategies (index), https://quantpedia.com/strategies/currency-momentum-factor , https://quantpedia.com/fx-carry-value-momentum-strategies-over-their-200-year-history
- **Fetched:** 2026-12-06. Individual strategy pages with numeric IDs (`/strategies/0005`, `/strategies/0008`) returned **404 "not available or insufficient subscription level"** — recorded verbatim; the currency-momentum page and the 200-year FX study article were readable and are used.
- **Extracted rules:**
  - `QP-FX-MOM-12M`: universe 10-20 currencies vs USD; **12-month momentum**; long 3 strongest / short 3 weakest; monthly rebalance; cash at overnight rate.
  - `QP-CARRY-VALUE-MOM` (concept set): signal-weighted carry portfolio (Sharpe 0.391 on short rates, per the study); value = PPP reversal; momentum time-varying — the study states momentum "only produced positive returns during the latter half of the sample" and panel regressions failed to find robust FX momentum → **mandates our sub-period stability check**.
- **Published claims (claims only):** Currency Momentum Factor 1989-2009: 7.61%/yr, vol 10.22%, maxDD −45.87%, Sharpe 0.3 (DB Currency Momentum USD Index); out-of-sample "slightly negative with deteriorating alpha". This is exactly why the rule enters as a *candidate to be tested and probably retired*, not a promoted strategy.

## 5. CME Group Education — cmegroup.com

- **URL:** https://www.cmegroup.com/education/courses/technical-analysis (course index)
- **Fetched:** 2026-12-06. The course overview page was readable but contains **no concrete rules** (top-level topics only: reading charts, trend/reversal patterns, S/R, oscillators). Direct lesson fetch attempts failed **HTTP 403** — recorded verbatim in fetch log.
- **Extracted rules:** none mechanically extractable from accessible pages. CME's course *topic taxonomy* is mirrored in our gate structure (trend state → zone → trigger → invalidation). No candidate rule was invented from this source — honesty over padding.

## 6. TradingView public script descriptions — tradingview.com

- **URLs:** https://www.tradingview.com/scripts/supertrend/ (readable), https://www.tradingview.com/scripts/smartmoneyconcepts/ (redirects to keyword listing — individual script pages use hashed slugs; direct probes `/scripts/ictconcepts/`, `/scripts/ict-concepts/`, `/scripts/smart-money-concepts-8LCnFNKD/` returned listing pages or **404** — recorded verbatim)
- **Fetched:** 2026-12-06
- **Extracted rules:**
  - `TV-SUPERTREND-10-3`: standard SuperTrend = **ATR(10), factor 3**; band below price in uptrend / above in downtrend; **flip on a close through the band = entry/exit**; variants use factors 2-5 (kept as perturbation grid); usage: enter every flip with stop = band, 1R/2R/3R scale-out (we test single-target 2R and band-trail variants).
  - SMC/ICT script *descriptions* (order block / FVG / liquidity-sweep detection semantics) were not individually reachable; those mechanics enter from the published ICT concepts (below) instead, and TradingView scripts are treated as hypotheses only per the build doctrine.

## 7. YouTube seed channels (Rayner Teo, SMB Capital, TradingView, Humbled Trader, ICT)

- **Attempted:** 2026-12-06, video `ggnIGZiDoFY` (Rayner Teo, trend following) as representative probe.
- **Verbatim blocker:** `GET https://www.youtube.com/api/timedtext?lang=en&v=ggnIGZiDoFY&fmt=vtt` → **HTTP 200, 0 bytes** (empty caption payload); `GET https://video.google.com/timedtext?lang=en&v=ggnIGZiDoFY` → **HTTP 200, 0 bytes**; watch-page HTML (1,392,057 bytes) contains **no `captionTracks`** (player payload not served to this client). Transcript tooling is blocked from this environment.
- **Fallback per R1:** channel **written articles** used instead (§2 Rayner articles; §3 SMB PDF/blog). Recorded in task.md "Broke" section.

## 8. Books — published concepts with citations (no pirated text; concepts only)

1. **Alexander Elder — *The New Trading for a Living*** (cited edition concept, triple screen + 2%/6%):
   - `ELDER-TRIPLE-SCREEN`: weekly trend filter (weekly close vs 26-week EMA; mechanically proxied on daily data by weekly resample), daily trigger (close crossing 13-day EMA after pullback), stop 1×ATR(22); **risk rules: max 2% per trade, max 6% open risk** — mapped to risk-manager caps (already enforced: per-trade cap + weekly limit), never to entries.
2. **John J. Murphy — *Technical Analysis of the Financial Markets***:
   - `MURPHY-MA-SLOPE`: MA defines trend only with slope confirmation; single-close crossings are not trend changes (mirrors BabyPips; independent corroboration).
   - `MURPHY-ADX25`: ADX(14) ≥ 25 = trending regime, trade with DI direction; ADX < 20 = range → disable trend entries (testable on OHLC universes).
3. **Al Brooks — price action series** (*Trading Price Action: Trends/Ranges/Reversals*):
   - `BROOKS-2ND-ENTRY`: in an established trend (20EMA slope + closes on trend side), first pullback low forms bar-1; a second, deeper pullback that holds above the trend extreme and closes back in trend direction = second-entry trigger; stop below second-entry low; measured 2R target. Simplified mechanical version documented in the card.
4. **Mark Douglas — *Trading in the Zone***:
   - Discipline rules (pre-define risk; take every A-signal without selective skipping; never move a stop away; accept the risk before entry) → implemented as **journal adherence metrics + gate hard-blocks**, not a backtest candidate (behavior, not signal).
5. **ICT / Smart Money Concepts core material (published charter/lecture concepts):**
   - `ICT-SWEEP-RECLAIM`: liquidity sweep = wick beyond a prior swing extreme followed by a close back inside → reversal entry, stop beyond sweep extreme, defined-R target.
   - `ICT-FVG-RETRACE`: fair value gap = 3-candle imbalance (gap between candle-1 high and candle-3 low for bullish); entry at consequent encroachment (50% of gap) after a **displacement leg** (body ≥ 1.5×ATR); stop beyond far gap edge.
   - `ICT-OB-RETEST`: order block = last opposite-direction candle before displacement; entry on first retest of the block; stop beyond block extreme.
   - Note: these require true OHLC wicks; on close-only universes (ECB daily) they are untestable and are run only on wick-bearing data (crypto/gold, FX intraday when a source is reachable).

## 9. Supplementary source (via web search, full rule set quoted in result)

- **ChartingLens — Opening Range Breakout guide:** https://chartinglens.com/blog/opening-range-breakout-strategy
- **Fetched:** 2026-12-06 (content captured in search result).
- **Extracted rules:** `ORB-S-30M`: mark first 5/15/30-min range; enter on candle **close** beyond the range (with volume filter when volume exists); stop opposite side of range (or mid); target 1R-2R or trail on trend days; the source itself states **realistic 40-60% win rate** — expectation-setting claim, recorded, not copied as evidence.

## Extraction → registry mapping

Every rule id above is registered in `learning/rules_registry.json` with `status=candidate`,
its source citation, hypothesis, parameters, instrument universe, timeframe and the card
path where its own backtest evidence must appear (`docs/research/cards/<id>.md`).
Concepts that are behavior/process (Douglas discipline; Elder 2%/6% sizing) are mapped to
gate/risk/journal modules and are deliberately NOT backtest candidates.
