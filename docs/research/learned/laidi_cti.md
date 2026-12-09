# Learned: Currency Trading and Intermarket Analysis (Ashraf Laidi)

**book_id:** laidi_cti · **author:** Ashraf Laidi · **source sha256:** `9ab2824c167c…` · **pages:** 305 (pdf) · **distilled entries:** 838 counted in committed chunk files (chunk stats lines sum to 805 — mismatch flagged in Coverage) · **figure notes:** 142 figure-kind entries covering 142 distinct figure ids (chunk stats lines sum to 148 — flagged in Coverage) · **needs_ocr:** 12 index-flagged pages, all resolved as skipped — 2, 4 = cover images; 9, 10, 20, 22, 24, 48, 74, 184, 276, 304 = part dividers ~130 chars each; none carry body text · **extra OCR flag:** chunk_2 p.159 (landscape Table 5.1 partially garbled in text layer; row values displaced — flagged inline, numbers preserved as printed)

Page convention: all cites below are pdf pages of the 305-page file, exactly as recorded in the chunk files.

## Honesty notes
- Own-language distillation; verbatim <=12 words; raw PDF never committed; every entry page-cited to pdf pages.
- All numbers preserved exactly as printed in the chunks; internal inconsistencies are flagged inline in the chunks (?uncertain) and never silently corrected. Carried examples: p.50 prints "nearly $300 million in ounces of gold" vs p.26's 280 million ounces for the 1971 gold-window close; p.60 GBP quote-convention garble ("45 cents to 93 cents" vs "more than doubling"); p.73 China oil unit inconsistency (billion vs million barrels/day); p.70/181 year typos (NIE GDP decline printed 1997, context 1998; "1997-2008 market crisis", context 1997-98); p.159 Table 5.1 row-2 stock value displaced; p.267 recession list prints six years for seven claimed; p.99 "13 nations" for the 2002 euro transition (Eurozone was 12); p.113 AUD GDP wording inconsistency; p.36 truncated sentence.
- No OCR was required for body text: the 12 low-char index-flagged pages all fall inside the chunks' skipped sets (covers, part dividers, blanks), verified against per-chunk skip accounting — nothing textual was lost.
- chunk_1b1 and chunk_1b2 were distilled manually by the pipeline orchestrator after repeated subagent failures (provenance noted in the chunk headers); their stats lines undercount the committed bullet entries (63 recorded vs 88 counted; 72 vs 80).
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/laidi_cti/ (chunk_1a, chunk_1b1, chunk_1b2, chunk_2, chunk_3).

## Coverage (S2/S3)
| chunk | pages | actionable | skipped | entries (recorded/counted) | figures (recorded/counted) | needs_ocr |
|---|---|---|---|---|---|---|
| chunk_1a | 1-52 | 31 | 21 | 143 / 143 | 18 / 23 entries (19 ids) | 0 |
| chunk_1b1 | 53-77 | 52 recorded, 24 verified | 1 (p.74) | 63 / 88 | 15 / 15 | 0 |
| chunk_1b2 | 78-102 | 25 | 0 | 72 / 80 | 15 / 15 | 0 |
| chunk_2 | 103-204 | 101 | 1 (p.184) | 303 / 303 | 59 / 57 entries (56 ids) | 1 flag (p.159) |
| chunk_3 | 205-305 | 68 | 33 | 224 / 224 | 41 / 32 entries (37 ids) | 0 |
| **total** | 1-305 | **249 verified** (277 by recorded stats) | **56** | **805 / 838** | **148 / 142** | **12 resolved** |

Accounting verification (actionable + skipped = pages total per chunk):
- chunk_1a: 31+21 = 52 ✓ · chunk_1b2: 25+0 = 25 ✓ · chunk_2: 101+1 = 102 ✓ · chunk_3: 68+33 = 101 ✓
- chunk_1b1: recorded 52+1 = 53 vs 25 pages in range — **MISMATCH FLAGGED**. Per-page sections enumerate 24 actionable (pp.53-73, 75-77) + 1 skipped (p.74) = 25 ✓; page coverage itself is complete; the recorded "actionable: 52" is a stats-line error (correct value 24). Recorded number preserved here, corrected value used in totals.
- Totals with corrected actionable: 249 + 56 = 305 ✓. With recorded actionable stats the sum is 333 ≠ 305 — mismatch caused solely by the chunk_1b1 stats line.
- Skipped consolidation: front matter pp.1-10, 12-15, 18 (jacket/praise/title/copyright/dedication/TOC continuation/foreword anecdote/preface chapter roadmap); blanks and part dividers pp.20-24 (blank/acknowledgments/part-opener), 48, 74, 184, 276; back matter pp.273-274 (bibliography), 275 (about-the-author), 277-304 (index), 305 (back-jacket advertisement).
- needs_ocr placement check: 2, 4, 9, 10, 20, 22, 24, 48 in chunk_1a skips (8); 74 in chunk_1b1 (1); 184 in chunk_2 (1); 276, 304 in chunk_3 (2) — 8+1+1+2 = 12 ✓, all cover images/dividers/blanks, no OCR pending.
- Entry/figure stat mismatches flagged explicitly: chunk_1b1 entries 63 recorded vs 88 counted; chunk_1b2 72 vs 80 counted; figures chunk_1a 18 recorded vs 23 counted (19 distinct ids), chunk_2 59 vs 57 (56 ids), chunk_3 41 vs 32 (37 ids). Counted values are used in the header; recorded values preserved in this table.

## Entry kinds (S4)
| kind | count |
|---|---|
| empirical | 292 |
| figure | 142 |
| rule | 90 |
| parameter | 84 |
| analysis | 47 |
| condition | 40 |
| principle | 34 |
| definition | 34 |
| warning | 18 |
| example | 18 |
| exception | 9 |
| table | 7 |
| checklist | 7 |
| regime | 5 |
| formula | 5 |
| microstructure | 3 |
| psychology | 2 |
| session | 1 |
| **total** | **838** |

## Doctrine areas (S5)
| area | count |
|---|---|
| intermarket | 442 |
| regime | 38 |
| portfolio | 21 |
| history | 14 |
| risk | 13 |
| analysis | 12 |
| backtest | 11 |
| system_design | 8 |
| parameter | 7 |
| microstructure | 7 |
| entry | 6 |
| exception | 3 |
| session | 2 |
| rule | 2 |
| validation | 1 |
| psychology | 1 |
| formula | 1 |
| exit | 1 |

Note: 590 entries carry a kind/area pair; the remaining 248 (all in chunk_2) carry a kind-only tag with no area, so S5 counts sum to 590, not 838.

## Definitions
- **Shock-absorber principle** (p.16): under free floating, the currency — not interest rates or the real economy — absorbs stress; justifies reading FX as the residual of all other markets.
- **Aggregate currency return methodology** (p.75, 78): yearly return = sum of bilateral percentage returns vs the other seven majors (USD, EUR, JPY, GBP, CHF, CAD, AUD, NZD); results ranked against GDP, rates/CB action, capital flows, current account, commodities.
- **Gold-dollar inverse mechanics** (p.30): gold = inflation hedge via metal value; the dollar holds value via the interest rate commanded by it; a weaker exchange value means more dollars per ounce. Gold is demand/supply-driven and immune to issuance/monetary policy, unlike currencies, bonds, stocks (p.30, 33, 41).
- **Anti-dollar / EUR-USD polarity** (p.39, 99): euro is the most negatively correlated currency vs USD (largest pair, second-largest economy); USD-outperformance years (1999, 2000, 2001, 2005) = negative EUR returns and vice versa (2002, 2003, 2004, 2006, 2007).
- **USDX structure** (p.100, 118): six-currency weights EUR 57.6%, JPY 13.6%, GBP 11.9%, CAD 9.1%, SEK 4.2%, CHF 3.6%; the euro dominates, cementing the polarity.
- **Equity/gold ratio** (p.43): stock indexes vs the non-issuable real asset; peaked every 35-40 years (late 1920s, mid-1960s, late 1990s), each peak followed by multiyear stock decline + gold rally and full retracement to pre-advance lows (p.43-44, 261).
- **Gold/oil ratio** (p.177-178, 263-264): gold $/oz divided by oil $/bbl; historic monthly average 15.0 (p.177) and 15.2 since 1971 (p.263-264); bottoms flag energy-driven growth squeezes.
- **Currency carry trade** (p.110, 137): borrow low-yielder (JPY, CHF), deposit in high-yielder bonds/CDs; return = differential ± appreciation of the target; components currency-related + yield-related. Bond carry (p.137): short-term financing vs long-bond coupon.
- **Funding-currency logic** (p.139): current-account surplus nations (JPY, CHF) command low rates; deficit nations (US, UK) higher rates because they need foreign capital; the relevant rates are 5-10-year durations, not overnight benchmarks.
- **VIX** (p.147): 30-day expected S&P 500 option volatility in percent; >30 = fear, <20 = complacency; record 172 in the October 1987 crash; level-independent risk benchmark.
- **High-yield corporate spread** (p.156): junk bond yield minus similar-maturity Treasuries; widens on default-risk fear.
- **Yield curve** (p.162-163): yields by maturity for similar credit quality; short end 3m-2y (policy), middle 3-7y, long end 10-30y (inflation the main determinant); steepness = 10-2 spread or Fed funds minus 10-year.
- **Growth recession** (p.62): growth rate below 3 percent.
- **Benign neglect** (p.108, 114): Washington tolerates further dollar decline while orderly and not eroding confidence in US assets.
- **Balance of payments** (p.186-188): current account (trade balance, income payments, net unilateral transfers; exports-imports ≈ 90% of it since 1995, p.187), financial account (FDI = ≥10% ownership stake; portfolio investment = minority stakes), capital account (tangible-asset ownership changes).
- **TICS flows** (p.197): Treasury Information Capital System net foreign flows into Treasuries/agencies, corporate bonds, stocks (portfolio flows only, excludes FDI).
- **FX-model scorecard** (p.76-77): PPP (price-basket rates; works only 3-5 years, tradable goods only); interest rate parity (forward neutralizes differential — failed post-1990s as high-yielders appreciated, the carry anomaly); BOP model (current-account equilibrium; ignores capital flows); asset market model (only ~1% of FX volume is trade-related; asset flows dominate by hundreds of times).
- **Commodity boom** (p.217): price increase lasting ≥1 year; CRB = 28-commodity benchmark (p.220).
- **Freely traded commodity currencies** (p.234): AUD, NZD, CAD, BRL (Argentine peso excluded — prefixed 2.90-3.10 band).

## Intermarket correlation rules (all correlations captured by the chunks)

### Gold vs the dollar
- Monthly correlation gold vs USDX ran as high as −0.84 over Jan 1999-May 2008, with a slight break in 2005; the negative link is most striking vs the dollar given its reserve dominance (p.30).
- Average six-month rolling correlation Jan 2002-Jun 2008: USDX −0.53, the only negative series measured (p.39).
- Regime flip, 2005: April-December 2005 gold AND dollar appreciated together, correlation up to +0.66; drivers = Fed hikes putting US short rates above the Eurozone's (Q4 2004, first time in three years), HIA repatriation flows, Chinese gold/commodity demand, Eurozone political uncertainty (p.31-32).
- Early-2008 regime re-flip: four-week rolling USD correlations with gold and oil back near −0.80 in the first five months of 2008 (p.232).
- Decade map (Fig 8.13 data): strongest negative USD correlations by decade = oil in the 1990s, gold in the 1980s; 2000-2007 correlations weakened because the dollar rose in tandem with oil during 2000-2002 and with gold in 2005 — correlation regimes shift with macro leadership (p.231-232).

### Gold vs other currencies
- Gold's average six-month rolling correlations (Jan 2002-Jun 2008): EUR +0.53 and AUD +0.53 highest (AUD via its mining industry), JPY +0.39 lowest positive, NZD +0.43 average with a 0.78 spike in the final four months — commodity dependence alone did not sustain it (p.39).
- Jan 2001-May 2008: gold gained least vs AUD (+90.5%) vs +123% vs CAD → aussie the group's strongest; gains largest vs USD and CHF (p.33-34).
- Standing rule: gold-dollar inverse implies positive gold correlation with the currencies most negatively correlated to the dollar (euro first) (p.39).
- 2007: gold outperformed all eight currencies — none gained against the metal (p.38, 127).
- Gold-denominated ranking caveat: a currency's rank vs gold does not transfer to its rank vs other currencies (2000 CHF: third-worst vs gold, second-best overall) (p.38).

### Gold vs equities
- Gold bottomed in early 2000 about when equities topped → four-year inverse phase (Jan 1997-May 2008) (p.41).
- Jan 2002-May 2008: gold +221% vs S&P 500 +21% and Dow +25%; gold compounded ~10x faster than equities even after the 2003 recovery (p.41-42).
- Equity/gold cycle: ratio peaks every 35-40 years; reversion math from p.261 — with ratios >5x off 1999 highs, reaching early-1980s lows needs roughly another 70% ratio loss ≈ stocks −15% plus gold +50%, implying gold outperformance through 2008-2015 (p.43-44, 261).

### Gold vs other commodities
- Gold's rally preceded all other commodities: start Q3 2001, acceleration Q1 2002 at the dollar peak; +35% Jan 2001-Feb 2003 before oil caught up ahead of the 2003 Gulf War (p.46-47).
- Breadth rule: a gold rally accompanied by other commodity groups (2003, 2004, 2007) = broader secular USD pressure; gold strengthening alone = the dollar has more chance of holding its own (p.46).
- Rally sequence: gold 2001 → oil intensified 2002 → food/agricultural raw materials joined 2006 (p.263); metals the fastest group into early 2007 (copper +460% Jan 2003-Mar 2008 vs oil +250%) (p.216).

### Gold-oil ratio (the book's growth gauge)
- Gold-oil monthly correlation 78% across 1972-2007 despite disjoint fundamentals (p.178).
- Each of the last five US recessions (since the 1973 convertibility suspension) was preceded by 20-30% declines in the gold/oil ratio from recent highs (p.179).
- Prolonged ratio declines drag the economy and caused recession in the majority of cases; mechanism: oil rises enough relative to gold to slow world oil demand and growth; supply-driven oil spikes (wars, OPEC rhetoric, refinery outages) outpace gold and sink the ratio (p.178).
- Ratio bottoming has most often accompanied a peak in short-term rates, followed by cuts; recessions in 4 of 5 cases (exception: Q4 1985-1986, when the 1986 oil collapse was growth-positive) (p.183).
- Case marks: 34.0 (Jul 1973) → 12.2 (Jan 1974); 11.4 lows 1979/1981-82; 10.6 (1985, 1990); 11.1 (1999); 6.7 (Aug 2005, 35-year low); 6.0 (June 2008, record low); 6.5 (Jul 2008, printed as "all-time low" on p.182 — conflicts with the 6.0 June 2008 record-low print, p.263; both preserved as printed) (p.179-182, 263).

### Oil vs the dollar
- Inverse USD-oil is most striking during PROTRACTED oil uptrends or downtrends (Fig 2.1, Jan 1971-Sep 2007) (p.50).
- 1970s chain rule: falling dollar → producers raise oil to defend purchasing power → inflation spiral → recession → Fed hikes → sharpest dollar rally in history (p.49, 51).
- The 1979-80 +200% oil jump was largely caused by a 20% dollar slide — the strong dollar itself framed as a third oil shock (p.59).
- Oil-break dollar trigger: in the 1990-91 Gulf cycle the dollar's losses bottomed once oil pulled back below the mid-$30s; ceasefire day coincided with USD momentum crossing zero (p.67).
- 2005 exception: dollar rallied alongside oil, gold, and most commodities (Fed hikes, HIA repatriation, China demand, robust G10 growth) — debunking a blanket inverse rule (p.114).
- Trade-balance regime table (p.192): dollar-down + oil-up has prevailed since 2002 (imports inflated); 2005 (dollar-up + oil-up) was the worst case for the US; dollar-down + oil-down is optimal but rare and short-lived over 30 years.

### Copper vs AUD
- Copper prices instrumental in aussie price action; 2003: copper +45% (China demand) → AUD +122% despite slowing GDP (p.104).
- Dominance rule: the copper correlation overrides growth and rates (2000: copper −3% after +31% 1999 → AUD −49%; 2002: H1 copper +16% reversed → AUD −13%) (p.88-89, 101).
- Timing refinement: judge copper by the LAST 3-6 months, not the calendar year; both year-end direction and the most recent intra-year shift matter — a late-year decline can sink the aussie even in an up year (p.101, 134).
- Copper is a leading indicator for economic growth via manufacturing/construction/electrical centrality (p.226).

### Food/dairy vs NZD
- NZD tracks food and agricultural prices (Fig 4.3); 2002 food prices +3.4% underpinned NZD +97% (p.97-98).
- Predominantly positive kiwi-milk price relationship (Fig 8.16, Jan 1997-Jan 2007) (p.236); 2007 dairy +200% flowed into NZ farm wages (+20%) and cow prices ($1,900) with visible NZD impact (p.230).

### Oil vs CAD (and oil currencies)
- CAD rallies track oil: 1999 crude +132-134% → CAD third; 2003 oil +16% in nine weeks → CAD +32%; 2004 oil +34% → CAD +12%; 2005 oil +41% → CAD +88% (best of 1999-2007); 2007 crude +60% → CAD top of league (p.81-82, 105, 111, 115, 127).
- Counter-case: 2006 oil hit a record $77 then gave back ALL Q4 gains (plus an income-trust tax shock) → CAD −44%; 2002 CAD −83% despite oil +56% — proximity to a US recession outweighed the commodity (p.101-102, 124).
- The loonie became an asset class of its own, representative of the secular oil rally (p.128); >90% of Canadian oil sold to the US; energy 20% of exports (p.240).
- Oil-currency set and asymmetry: NOK best-performing freely traded oil-exporter currency 2000-2007 (petroleum >50% of export revenue; 80% of exports to the EU = less US exposure); RUB managed float vs a 55/45 USD/EUR basket with oil +479% Jan 2002-May 2008; MXN ended LOWER despite oil +382%/+479% windows (80% exports to US, Cantarell field −25%/yr) (p.240-243).

### Metals vs CLP/PEN/ZAR/AUD
- Chilean peso: world's largest copper exporter (~55% of exports); copper +358% Jan 2000-May 2008, second only to oil (p.244, 246).
- Peruvian sol: 2nd-largest copper exporter; metal 25% of merchandise exports; sol +11% vs USD during copper +84% (Oct 2007-May 2008) while AUD gained 7% (p.245-246).
- ZAR-gold link BROKEN: South African gold output −73% (1970-2007); rand fell 10% in 2007 despite gold +100% — production trend outweighs price (p.245, 247).
- AUD leads the metal-currency set on copper/gold plus grains broadening (p.235, 246).

### Food/grains vs BRL/AUD/NZD/CAD
- BRL rally intensifies exactly when the soy/corn bull begins in 2005; soy +152% (Jan05-May08), corn +189%; Bovespa +440% (Jan 2002-Apr 2008) reinforced it (p.236-238).
- AUD and NZD dominated the long food/grain windows (Asia-Pacific demand); CAD is oil-driven but food/grain-dependent via 55% agro-food exports to the US (p.236).
- PLN flagged as a food play (agriculture ~5% of GDP; food/live-animal exports >8%) with 2009-2011 EMU-entry appreciation logic (p.238).

### JPY/CHF vs equities and volatility (risk appetite)
- After summer 2004 the correlation between major equity indexes and the low-yielding yen turned increasingly negative — near perfectly negative vs Dow and Nikkei; strongest in 2005 (G7 hikes ex-Japan) (p.146).
- USD/JPY and the S&P 500 increasingly positively correlated from the June 2004 start of Fed hikes through June 2006 (p.144).
- USD/JPY vs VIX recorded as moving together as the yen was sold on falling 2004-06 volatility (Fig 5.9 as printed) (p.150).
- EUR/JPY is a mirror image of the VIX — soaring volatility drives capital back to JPY (Fig 5.10) (p.152).
- Spiking VIX dragged down high-yielding AUD/USD and NZD/USD (Fig 5.11) (p.153).
- CHF volatility-spike gains: Mar 2 / Aug 17 / Nov 9, 2007 (S&P −5.2/−6.5/−4.7%) → CHF vs USD/AUD +0.2/+2.9, +1.7/+9.0, +3.3/+4.4% (p.130).
- Unwinds extend across all yen crosses (EUR/JPY, AUD/JPY, NZD/JPY, GBP/JPY, CAD/JPY) because EUR and USD trend similarly vs the yen (p.152).
- Rising risk appetite is correlated with declining JPY and CHF; among the three low yielders JPY is the most consistent carry loser/winner (p.133, 149).

### Speculative futures positioning (CME/IMM)
- Clearly positive correlation between speculators' yen commitments and USD/JPY; 2004-06 Fed hikes extended USD/JPY by lifting short-JPY interest; 2007 shorts flipped to net longs, dragging USD/JPY down (p.153-154).
- Excessive equity gains accompanied by extensive yen and swissy shorts = caution signal ahead (p.154).
- Gold vs CME net spec positioning: fairly positive correlation over 17 years (p.45); exception — Oct 2007-Jan 2008 record spec exit (201,859 net long → 74,343 net short in three months) yet gold rose $750→$895 on non-speculative drivers (p.46).
- Oil: speculators fueled the run but the prolonging forces are cyclical (growth) and structural (supply) — more durable than positioning (p.221); corn/soy positioning maneuvers around farmers' planting rotation (p.229).

### Corporate bond spreads vs VIX
- Positive correlation: rising VIX coincides with widening junk spreads; VIX measures market volatility, spreads measure credit risk; fear can widen spreads while macro fundamentals stay solid (p.157).
- Leading scenario: risk appetite falls (VIX up, stocks down) WITHOUT any spread pickup → junk-spread widening is near and will fuel the existing aversion (p.158).
- Excessively low spreads = complacency warning (p.157).

### EUR/USD vs sovereign yield spreads
- Widening German-US 10-year differentials left "little choice" but higher EUR/USD (Fig 4.21, Jan 2002-Apr 2008); 2007's widening German premium bolstered the pair (p.129).
- Round-number levels act as confidence gates ($1.30 regained Oct 2006 on German>US growth reports) (p.122).

### Rates, current account, and the dollar
- Clearly inverse relationship between current-account % GDP and interest rates; positive-CA nations carry low rates (Fig 5.1) (p.140).
- Dollar cycles vs the CA balance: +83% (1980-84) flipped surplus to deficit; −47% (1985-94) cut the deficit four straight years; +47% (1995-2001) quadrupled it to 4.8% of GDP; the 2002-08 bear finally stabilized the trade gap (peak Q3 2006, −14% through Dec 2007) (p.189-190).
- Budget-deficit vs dollar correlation is regime-dependent with no lasting 37-year relationship (positive 1970-76 and 1992-2002 and post-2002; negative early/late 1980s) (p.193-194).

### Rates vs currencies (differential rules and their limits)
- Weighted global interest rate vs JPY: higher global rates drove the yen down as investors funded higher yielders (Fig 4.14); global rate = growth-adjusted weighted average of the top eight (p.119).
- The PATH of relative rates matters as much as levels (Fig 5.2) (p.141).
- Yield-advantage trap: 1977-78 US rates 5.9→9.5% vs Germany 4.5→3.5 / Japan 5→3.5 — the yield advantage tripled yet the dollar collapsed; rate differentials alone are not directional when credibility erodes (p.55).
- Differential-direction rule: the dollar rallies especially when CLOSING the margin below foreign counterparts (p.61); 1981-84 Fed easing 20%→3% still saw the dollar double vs DEM/GBP — growth/capital-flow dominance (p.61).
- Recession-year rule: markets reward the BOLDEST cutting central bank (2001 USD +48% while cutting 475bps) (p.89-91).
- 2005: yield differential restored to 225bps + repatriation flows → USD +58% (p.116).

### Yield curve vs the dollar, stocks, and the economy
- Curve inversions precede dollar selling by two weeks to nine months; the LATTER stages of inversion (looming-cut expectations pulling 2y yields down) reliably precede selling (Fig 6.8) (p.175).
- Inversion-to-event lags (Table 6.1): USDX peak +11 days (1998) to +9 months (2000); S&P peak +1.5 to +18 months; first cut +3 to +19 months (p.175-176).
- The curve detects stocks-economy divergences better than equities themselves (Fig 6.7) (p.173).

### Dollar vs stocks (annual/partisan)
- 7 of 10 negative S&P 500 years (1971-2008) coincided with negative dollar years; prominently positive co-movement in the early 1980s (Volcker rates) and late 1990s (foreign equity inflows) (p.267).

### Regional growth hedges and cross-currency structure
- Asia-Pacific activity acts as a quasi hedge for AUD/NZD against Western headwinds; aussie aggregate returns vs NIAE GDP growth particularly robust; China's 2004-05 iron-ore demand offset Australia's housing bust (p.134).
- EUR and GBP showed similar annual return magnitudes in 1999, 2000, 2001, 2005, 2006; the link faded from Q3 2002 on UK-US Iraq alignment (Fig 4.8) — geopolitical alignment shifts break currency correlations (p.106).

## Central-bank & rates frameworks

### Fed
- Volcker regime break Oct 1979: money-supply targeting replaced rate targeting; one-day funds-rate whipsaws; 20% funds by 1981; rates became secondary to the monetary aggregate (p.28, 60).
- Inflation-peak timing rule: the dollar turns up when domestic inflation peaks (1974 peak → 1975-76 rebound) (p.53).
- 2001 easing: −475bps to 1.75% while USD gained 48% — two intermeeting surprise cuts signaled urgency and front-runner status; the currency rewards the perceived recovery leader (p.90-91).
- 2004-06 campaign: 17 consecutive 25bp hikes to 5.25%, ending June 2006 (p.116, 121, 124).
- 2007 pivot: hold at 5.25% with inflation the "predominant concern" → emergency discount cut 50bps nine days later; 100bps total in 2007; 125bps in nine days in January 2008 (225bps in four months) — speed of the shift itself was a dollar driver (p.152, 174, 132).
- Benign neglect 2002-07 (Treasury: dollar value "decided by the markets") (p.108, 114); Bernanke's June 3, 2008 explicit dollar talk-up broke the Treasury-only dollar-policy tradition (p.255).

### ECB
- 1999 debut collapse aided by hawkish credibility error (inflation emphasis amid slowing growth) (p.83); 2000: +175bps "too little too late" — inflation under the 2% ceiling all year while M3 ran above the 4.5% reference; hawkishness punished growth (p.87).
- 2005: held a historic-low 2.0% while the Fed hiked to 4.25% — the yield gap drove EUR −44% (p.31, 117-118).
- 2006 normalization: hikes so well telegraphed that outcomes were never surprises — communication credibility as a currency support (p.121).
- H1 2008 bind: inflation >1pp above the 2% mandate while growth slowed toward contraction — stagflation risk class (p.257).

### BoJ
- ZIRP era 1999-2006: overnight rate near zero; households' interest income fell 88%; July 2006 hike to 0.25% (first in six years) was fully telegraphed and barely lifted the yen; officials talked the yen down to counter hike-driven advances (p.143, 150).
- Deflation trap rule: with negative inflation, REAL rates exceed nominal — policy powerless at zero (JPY worst performer 2001) (p.93-94).
- Intervention modes: jawboning alone often steered the yen; 2003 near-monthly actual interventions; 2004 selling confined to the first four months at greater scale, then ceased (Treasury holdings dwindled thereafter) (p.112, 203).
- Last major central bank to hike, least tightening — carry anchor (p.144).

### BoE, SNB, RBA/RBNZ/BoC
- BoE: 2002 the only unchanged year since May 1997 independence; five hikes Nov 2003-Aug 2004; surprise Aug 2006 hike; forced 25bp cut Dec 2007 as housing/banking deteriorated (p.100, 111, 120, 131).
- SNB: target-range manager — 0.00-0.75% floor era (2003, easing deliberately to deter safe-haven flows); 3.5% 2000; ~0.75% hold July 2002 onward; five raises to 2.0% in 2006 (p.86, 107, 118, 123).
- Commodity-CB exception 2002: only RBA/BoC/RBNZ raised rates while the world eased (p.96); RBNZ held 7.25% through 2006 (verbal intervention) then hiked four times to 8.25% in 2007 and intervened (three failed kiwi-selling attempts) (p.123, 130); RBA at 12-year-high 7.25% spring 2008 (p.244); BoC −350bps to 2.5% in 2001 (second-biggest cutter, rewarded) (p.92).

### Yield-curve signal framework
- Curve state rules: normal/upward = expansion pricing; flat = approaching slowdown OR early-recovery steepening base; inverted = slowdown harbinger, historically 12-18 months before recession (p.163-165).
- Track record: of 8 recessions 1957-2008 only the first two (1957-58, 1960) were NOT preceded by inversion; of 8 inversions since the 1950s only 1966 and 1998 were not followed by recession; the Fed cut in EACH inversion (p.166).
- Transmission: inverted curves squeeze bank deposit/loan margins, penalize short-bond/long-bond asset managers, raise floating mortgage costs → housing drag; self-enforcing while inflation stays low (p.166).
- 86% accuracy vs the Fed's rejection: Greenspan/Bernanke dismissed the 2005-06 flattening (savings-glut / conundrum narrative: CA deficit $300B→$800B+ depressed long yields worldwide) (p.168-169).
- Inversion cases and dollar impact: 1998 (June inversion; dollar peaked two weeks later, −9% in two months; USD/JPY −18% in days on Russia/carry unwind); 2000 (11-month inversion; USD −8% index, −16% vs EUR late Nov 2000-mid Jan 2001); 2006-07 (18-month inversion; dollar peaked two months in, then two-year 18% slump) (p.170-176).
- Hike-prediction side (reverses the inversion logic): all four tightening cycles (Feb 1994-Feb 1995; Mar 1997; Jun 1999-May 2000; Jun 2004-Jun 2006) were preceded by peaking 10-2 spreads as 2-year yields rose faster; spread-peak → first-hike lags 10, 13, 8, 11 months; spread peaks occur at steady funds rates or exactly at the last cut (p.250-252, 254).
- USD/JPY confirmation: each hike cycle was preceded by a USD/JPY bottom (carry positioning front-runs the Fed); bottom→hike lag 2-6 months in the three recent cycles, 21 months for 1997 (p.253-254).

### Risk-appetite indexes the book defines
- Four yardsticks shaping currency markets: (1) equity indexes, (2) VIX, (3) speculators' futures commitments (CME/IMM), (4) corporate bond spreads (p.145).
- Equity gauges by session: S&P 500 during US hours (~75% of US equities); after 4pm ET use equity futures or Nikkei-225; Hang Seng and China CSI 300 for Asia-Pacific; FTSE-100/DAX/CAC-40 for UK/Germany/France (p.145).
- VIX thresholds: >30 fear; <20 complacency; equity drops only count as fear with VIX confirmation (stocks −2.5% + VIX +2-3% = meaningful) (p.147-148).
- Futures reading: commercial vs speculator split; yen shorts vs the dollar = the extent of carry; Table 5.1 records 13 equity-decline periods 1999-2007 — 9 of 13 lifted JPY/CHF (exceptions: pre-priced war gains, Fed-hike dollar cases, prior unwind overhang) (p.153, 158-160).

## Session & timing notes
- S&P 500 is the preferred risk gauge during the US session; after 4pm ET hand off to equity futures or the Nikkei (p.145).
- Yen risk-off gains accelerate between the US equity close (4pm EST) and Tokyo open (8pm EST) on thinner volumes; moves may prolong through the Tokyo session as US confidence loss spills into Asia (p.147).
- Intraday yen-stocks linkage: Q3 2007-Q1 2008 S&P 500 selloffs concentrated in the last 30 minutes, 25-30 points ≈ 1.5-1.8% (p.146).
- CFTC/IMM commitment reports carry a one-week lag — a chasing risk intraday but an advantage for spotting break/reversal points once positioning extremes coincide with price extremes (p.155-156).
- VIX horizon is the next 30 days — regime reads decay on that scale (p.147).
- Curve-signal timing: inversion → first cut 3-19 months (longer inversions signal later); inversion → USDX peak +11 days to +9 months; spread peak → first hike 8-13 months; USD/JPY bottom → hike 2-6 months (p.175, 251-254).
- Event-window precedents: geopolitical oil shocks peak BEFORE hostilities (1990: +48% in two months pre-war, −50% post-ceasefire); invasion→outbreak 165 days, war 42 days (p.66).
- GBP streak precedent: trade-weighted index fell seven consecutive months Nov 2002-May 2003 on war alignment + BoE cuts (p.101, 106).

## Setup rules with parameters (PLAYBOOK MATERIAL — feeds gates G6/G11)
1. **Gold-benchmark ranking**: chart each major against gold; buy the strongest vs the weakest — Jan 2001-May 2008 the best leg was long AUD/short USD (gold +90.5% vs AUD, the least); contrarians can fade ranking extremes (p.33, 47, 272).
2. **Gold-commodity breadth filter**: gold up WITH other commodity groups = sell USD broadly; gold up alone = dollar may hold (p.46).
3. **AUD copper gate**: copper direction over the last 3-6 months plus year-end direction gate AUD exposure; copper overrides growth/rates readings (p.101, 134); rare triple-boost confirmation = domestic hikes + Fed cuts + multiyear copper highs (2003) (p.104).
4. **EUR/USD yield-spread gate**: direction of the 10-year German-US spread is the primary EUR/USD gate (p.129); $1.30-class round numbers as confidence gates (p.122).
5. **Curve gates**: latter-stage 10-2 inversion opens a dollar-selling window (2 weeks-9 months lag); 10-2 spread PEAK opens a hike anticipation window (8-13 months); USD/JPY bottom confirms the hike cycle (2-6 months) (p.175, 251-254).
6. **Gold/oil ratio gate**: a 20-30% decline from recent highs = growth-downturn/rate-cut risk; ratio bottoms align with short-rate peaks; compare the INTERACTION, not separate % moves (p.178-183, 263).
7. **Carry-unwind entry**: any unwind trigger list (high-yielder decline/low-yielder rise/rate-cycle ends/sudden appetite drop) + VIX >30 + equity confirmation; scale by VIX percentage moves (p.138, 147-148).
8. **Contrarian carry-top setup**: net yen shorts at four-year highs + USD/JPY at multiyear highs + VIX/equities judged extreme → little catalyst needed for reversal; use futures lag as the timing edge (p.155-156).
9. **Junk-spread divergence setup**: VIX rising + stocks falling with spreads NOT yet widening → expect spread widening to extend the risk-off move (p.158).
10. **Commodity-currency baskets**: oil set NOK/CAD/RUB/MXN; metal set AUD/CLP/PEN/ZAR; food/grain set AUD/NZD/CAD/BRL (PLN satellite); active-trading basket AUD, NZD, CAD, NOK, BRL, RUB (p.236-248).
11. **Oil-break dollar trigger**: dollar longs restore once oil breaks back below crisis levels (1991: mid-$30s) — pair the commodity reversal with the currency turn (p.67-68).
12. **Equity/gold reversion sizing**: ratio down >5x from 1999 highs; remaining reversion ≈ stocks −15% + gold +50% → stay long gold vs equities until early-1980s ratio lows (p.261, 263).

## Risk & sizing notes
- Leverage magnification example: $10,000 pharma position — own funds −40% vs borrowed-at-7% −357%; upside +40% vs +1,837%; environmental optimism (favorable FDA climate, sector bull) inflates appetite without fundamental change (p.135-136).
- Retail FX margin: 50-100x deposits; a 5% differential is expanded up to 500x — profit and risk both (p.143).
- Carry math: ¥100,000 at 0.70% funding $1,000 at 5% = 4.3% carry; ±5% FX swing → +9.3% / −1.3% total (p.137).
- Unwind mechanics: buildup reinforces profitability; margin calls accelerate unwinding; a 3-5% differential is fully eroded by a ~6% adverse move in either leg (p.138).
- Carry risk triplet: target-currency decline, funding-currency rise, or differential compression (p.145); four forms of increasing risk: concentration, high-loss-probability payoff skew, high volatility, borrowing to amplify (p.135).
- Funding-rate logic: CA deficit nations pay more (5-10-year durations), surplus nations less; Canada's rate collapse 5.75%→2.0% (2000-02) followed its CA flip (p.139).
- Caution signals: extensive yen/swissy shorts with excessive equity gains; excessively tight junk spreads; both precede reversals (p.154, 157).
- Structural exposure: Japan's $14T household assets only 1-2% overseas — the carry magnet's depth (p.140); net external borrowing growing 17%/yr → US net debtor 30% of GDP in <10 years at writing (p.207).

## Tables & checklists
- **Table 5.1** (p.159): 13 risk-appetite episodes 1999-2007, columns stocks/VIX/junk spread/CHF/JPY futures; 9 of 13 lifted JPY/CHF; four exceptions decoded (p.158-160).
- **Table 6.1** (p.175): four inversions → USDX peak / S&P peak / first-cut lags (1989-90: +5m/+18m/+18m; 1998: +11d/+1.5m/+3m; 2000: +9m/+2m/+11m; 2006-07: +2m/+18m/+19m).
- **Table 8.1** (p.218): 14 current commodity booms vs historical averages (start, % change, duration) — e.g., crude Dec-01 +210.1% 73 months; copper Oct-01 +212.5% 75 months; current booms longer and broader than typical.
- **Table 9.1** (p.254): spread-peak → hike lags and USD/JPY-bottom lags across four cycles.
- **Table 9.2** (p.265): annual USDX %/S&P 500 % by partisan control 1971-2008 (raw regime matrix).
- **Table 9.3** (p.269): 14 Treasury secretaries vs USDX performance; Wall Street-background chiefs (Simon, Regan, Rubin) = best dollar runs; policy/industry chiefs = weakness eras; pattern broke with Paulson (p.269-270).
- **Checklists**: 2003 aussie triple boost (p.104); kiwi 2006 three drags (verbal intervention, carry unwind, RBNZ hold) (p.123); four forms of increasing risk (p.135); five carry-unwind trigger classes (p.138); carry-reversal fundamental triggers (p.156); four risk-appetite yardsticks (p.145); metals supply-constraint list (underinvestment, power shortages, strikes, labor, permitting) (p.243, 40); oil-demand growth epochs 1976-79, 1994-97, 1999-2000, 2003-06 (p.73).

## Figures (one line each)
- Fig 1.1 (p.27): gold vs USDX 1971-2008 — persistent inverse with event annotations.
- Fig 1.2 (p.28): US CPI vs gold 1970-2008 — inflation drives, Volcker kills the 20-year bear.
- Fig 1.3 (p.31): monthly gold-USDX correlation 1999-2008 to −0.84; 2005 break.
- Fig 1.4 (p.32): gold and USD rise together Apr-Nov 2005.
- Fig 1.5a (p.34): gold vs AUD/EUR/CAD/NZD (Jan 2001=100) — least appreciation vs AUD.
- Fig 1.5b (p.34): gold vs USD/CHF/JPY/GBP (Jan 2001=100) — largest gains vs USD and CHF.
- Fig 1.6 (p.35): gold multicurrency Jan 2007=100 — weakest vs AUD and JPY.
- Fig 1.7 (p.36): 1999-2008 aggregate gold returns vs eight currencies.
- Fig 1.8 (p.38): 2000 gold returns — NZD/AUD worst under commodity slump.
- Fig 1.9 (p.38): 2007 gold returns — mirror image of 2000.
- Fig 1.10 (p.39): six-month rolling correlations vs gold — USDX only negative series.
- Fig 1.11 (p.41): world gold production 1998-2006 declining.
- Fig 1.12 (p.42): gold, Dow, S&P (Jan 2002=100) — gold 10x faster.
- Fig 1.13 (p.42): 1997-2008 percent change — gold bottom at equity top.
- Fig 1.14 (p.43): Dow/gold and S&P/gold ratios since 1920 — 35-40-year peaks.
- Fig 1.15 (p.44): equity/gold ratio bounce off March 2008 lows — rebound limited.
- Fig 1.16 (p.45): gold vs CME spec positioning — positive over 17 years.
- Fig 1.17 (p.47): gold's rally preceded other commodities (gold, silver, CRB, oil).
- Fig 2.1 (p.50): USDX vs oil 1971-2007 — inverse in protracted trends.
- Fig 2.2 (p.53): US/Japan/UK rates vs USD 1970-72 — falling differentials dampen USD.
- Fig 2.3 (p.54): USDJPY 1975-78 — talk-down collapse ~40%.
- Fig 2.4 (p.55): USDX late-1970s −22%.
- Fig 2.5 (p.56): three oil shocks → inflation up, G7 growth down.
- Fig 2.6 (p.57): oil-dollar 1978-86 shock-response cycle.
- Fig 2.7 (p.58): world crude demand 1978-88 peak-and-decline under double-digit rates.
- Fig 2.8 (p.61): USD vs JPY/GBP/DEM Jan 1979=100.
- Fig 2.9 (p.61): USDX vs Fed-funds-minus-Germany/Japan differential.
- Fig 2.10 (p.64): oil imports per GNP, Japan/US/Germany 1972-89.
- Fig 2.11 (p.65): currencies vs USD during the 1986 oil plunge — DEM/JPY +21%, GBP +3%.
- Fig 2.12 (p.67): USD vs JPY/CHF and oil around invasion/outbreak/ceasefire.
- Fig 2.13 (p.68): net foreign US stock vs Treasury purchases through the Gulf crisis.
- Fig 2.14 (p.69): Asian growth rate vs crude price 1993-2007.
- Fig 2.15 (p.71): USD vs gold/oil (Jan 2002=100) — USDX −40% to Nov 2007 low.
- Fig 2.16 (p.72): China oil consumption share 5.8%→~9% (axis mislabel flagged).
- Fig 3.1 (p.79): 1999 aggregate returns — JPY best despite lowest rates.
- Fig 3.2 (p.79): 1999 bilateral returns — yen crosses at the bottom.
- Fig 3.3 (p.80): Nikkei 1986-2001 — 12-year lows Oct 1998.
- Fig 3.4 (p.81): record 1999 net foreign inflows to Japanese stocks/bonds.
- Fig 3.5 (p.84): 2000 aggregate rank — USD CHF CAD GBP EUR JPY AUD NZD.
- Fig 3.6 (p.85): 2000 bilateral — USD pairs on top.
- Fig 3.7 (p.85): net foreign flows by US asset class 1989-2007.
- Fig 3.8 (p.88): EURUSD 1999-2001 "Euro's Painful Start".
- Fig 3.9 (p.90): 2001 aggregate rank — USD GBP CHF CAD NZD EUR AUD JPY.
- Fig 3.10 (p.90): 2001 bilateral — USD top, JPY crosses bottom.
- Fig 3.11 (p.91): 2001 Fed cuts vs rising USD.
- Fig 4.1 (p.96): 2002 aggregate rank — NZD CHF EUR GBP JPY AUD CAD USD.
- Fig 4.2 (p.97): 2002 bilateral — NZD pairs dominate.
- Fig 4.3 (p.98): NZD tracks food/agricultural prices.
- Fig 4.4 (p.99): USD vs EUR annual returns — diverging polarity paths.
- Fig 4.5 (p.103): 2003 aggregate returns — commodity currencies on top.
- Fig 4.6 (p.103): 2003 bilateral — AUD/NZD legs top every ranking.
- Fig 4.7 (p.104): copper vs AUD/USD Oct 02-Sep 04 — copper leads the aussie.
- Fig 4.8 (p.106): EUR/GBP breakout on UK-Iraq alignment.
- Fig 4.9 (p.108): 2004 aggregate — NZD top, USD bottom third year.
- Fig 4.10 (p.109): 2004 bilateral — USD and AUD pairs at the bottom.
- Fig 4.11 (p.112): UK home-price growth vs GBP TWI — housing as GBP regime gate.
- Fig 4.12 (p.114): 2005 aggregate — CAD top, USD second among commodity currencies.
- Fig 4.13 (p.115): 2005 bilateral — CAD prevails in every top pair.
- Fig 4.14 (p.119): weighted global rate vs JPY index — global hikes sink the yen.
- Fig 4.15 (p.119): 2006 aggregate — GBP EUR AUD lead.
- Fig 4.16 (p.120): 2006 bilateral — GBP/EUR tops, USD/CAD/CHF bottoms.
- Fig 4.17 (p.122): EUR/USD 2005-06 — $1.30 regained as confidence gate.
- Fig 4.18 (p.126): 2007 aggregate — CAD top on oil.
- Fig 4.19 (p.127): 2007 bilateral — commodity pairs top, USD pairs bottom.
- Fig 4.20 (p.128): EUR/JPY vs AUD/JPY — yen crosses as the volatility-sensitive carry expression.
- Fig 4.21 (p.129): EUR/USD vs US10-EU10 spread — the primary EUR/USD gate.
- Fig 5.1 (p.140): current account vs interest rates — clear inverse.
- Fig 5.2 (p.141): policy rates eight economies 2002-08 — path matters as much as level.
- Fig 5.3 (p.142): Nikkei vs Japan overnight rate — bubble burst froze policy 15 years.
- Fig 5.4 (p.142): UK/Germany/Japan/US rates 1993-2008 — Japan's slide seeds carry.
- Fig 5.5 (p.144): S&P 500 vs USD/JPY 1998-2007 — joint carry lift.
- Fig 5.6 (p.146): Nikkei+Dow vs yen index — weak yen fuels equities.
- Fig 5.7 (p.148): VIX 1990-2008 annotated with every major risk event.
- Fig 5.8 (p.149): VIX vs S&P 500 — falling VIX marks complacency.
- Fig 5.9 (p.150): USD/JPY vs VIX 1998-2007 — yen sold as volatility fell (as printed).
- Fig 5.10 (p.152): VIX vs EUR/JPY — mirror image.
- Fig 5.11 (p.153): AUD/USD, NZD/USD vs VIX — spikes drag high yielders.
- Fig 5.12 (p.154): net yen futures vs USD/JPY (inverted scale) — shorts flip 2007.
- Fig 5.13 (p.155): yen/franc net positions vs majors — carry financing visible.
- Fig 5.14 (p.155): CHF/JPY net interest vs VIX — falling VIX, falling futures interest.
- Fig 5.15 (p.157): junk spread vs VIX 1998-2007 — positive correlation.
- Fig 6.1 (p.164): flat-vs-steeper US curve June-July 2007 — steepening priced cuts.
- Fig 6.2 (p.164): late-March 2006 flat curve.
- Fig 6.3 (p.165): inverted curve Jan 18, 2007.
- Fig 6.4 (p.167): 10y minus Fed funds 1955-2006 — same signal, different spread.
- Fig 6.5 (p.167-168): curve spread vs payrolls and ISM — track record validated.
- Fig 6.6 (p.170): Fed funds vs 10y, GDP, S&P 1998-2008 — curve calls turnarounds.
- Fig 6.7 (p.173): S&P vs 10-2 spread; housing starts vs payrolls — curve sees what stocks miss.
- Fig 6.8 (p.175): 10-2 spread vs USDX 1998-2007 — inversions precede dollar selling.
- Fig 6.9 (p.178): gold vs gold/oil ratio vs GDP — ratio bottoms flag downturns.
- Fig 7.1 (p.187): current account % world GDP by bloc 1999-2007.
- Fig 7.2 (p.188): net foreign assets % world GDP — Japan biggest lender.
- Fig 7.3 (p.189): US current account vs USDX 1971-2007.
- Fig 7.4 (p.191): twin balances vs rates 1980-2007.
- Fig 7.5 (p.192): CA deficit vs oil-import share 2001-08.
- Fig 7.6 (p.194): budget balance vs USD 1970-2007 — no lasting correlation.
- Fig 7.7 (p.195): foreign-owned US assets vs US-owned abroad — net debtor since 1986.
- Fig 7.8 (p.196): financial-account surplus vs CA deficit 1980-2007.
- Fig 7.9 (p.197): net financial flows vs USD 1999-2007.
- Fig 7.10 (p.198): net foreign capital flows by asset class — equities the only riser.
- Fig 7.11 (p.199): asset-class share of net inflows.
- Fig 7.12 (p.201): foreign holdings of US public debt rising.
- Fig 7.13 (p.202): Japan vs China Treasury holdings 2005-07.
- Fig 7.14 (p.203): gross FDI 1980-2007 — outward exceeds inbound.
- Fig 7.15 (p.204): annual net FDI into the US turns negative.
- Fig 7.16 (p.206): net income vs Fed funds — the US borrows cheap and lends dear.
- Fig 7.17 (p.207): US net purchases of foreign stocks/bonds exceed inflows since 2003.
- Fig 7.18 (p.208): US resident outflows into foreign assets.
- Fig 7.19 (p.209): reserve composition USD vs EUR — euro's minor progress.
- Fig 8.1 (p.216): commodity indexes vs USD — metals fastest.
- Fig 8.2 (p.218): number of large commodity booms nearing 1970s record.
- Fig 8.3 (p.219): PPI metals/farm since 1914 — current real strength exceptional.
- Fig 8.4 (p.220): oil/gold/soy/corn/CRB/copper across four windows — oil and copper lead.
- Fig 8.5 (p.221): oil vs speculative net positioning.
- Fig 8.6 (p.224): gold vs silver, CRB, oil (Jan 2001=100) — gold at the core.
- Fig 8.7 (p.225): gold vs CME net futures — positioning tracks bullion.
- Fig 8.8 (p.226): copper vs gold (Jan 2003=100).
- Fig 8.9 (p.227): food share of CPI by country — Asia most food-sensitive.
- Fig 8.10 (p.228): global kcal/day consumption to 2030.
- Fig 8.11 (p.229): corn/wheat/soy rotation (Dec 2005=100).
- Fig 8.12 (p.229): spec positions in corn vs soy.
- Fig 8.13 (p.231): USD correlation with commodity groups by decade.
- Fig 8.14 (p.233): Chinese urban beef/poultry consumption 1982-2007.
- Fig 8.15 (p.234): China urban vs rural population — arable conversion.
- Fig 8.16 (p.236): NZD/USD vs milk prices — positive.
- Fig 8.17 (p.237): food/grain currency returns across four windows.
- Fig 8.18 (p.237): growth in food/grain currencies since 2005 — BRL ignition.
- Fig 8.19 (p.242): oil-dependent currency returns — krone leads, peso lags.
- Fig 8.20 (p.243): growth in oil currencies since 2002.
- Fig 8.21 (p.246): metal-dependent currency returns — AUD leads, ZAR diverges.
- Fig 8.22 (p.247): growth in metal currencies 2000-2008 — rand stripped by output decline.
- Fig 9.1 (p.250): inversions precede Fed cuts and USD declines.
- Fig 9.2 (p.251): 10-2 spread vs Fed funds — spread peaks precede all four hike cycles.
- Fig 9.3 (p.253): USD/JPY bottoms precede hikes.
- Fig 9.4 (p.258): Fed funds vs 10y 2002-2008 — hikes failed to lift long yields.
- Fig 9.5 (p.259): foreign participation in 2-year auctions waning since 2005.
- Fig 9.6 (p.259): foreign participation in 10-year auctions descending.
- Fig 9.7 (p.261): S&P 500 vs CRB 1981-2008 — commodity handoff from stocks.
- Fig 9.8 (p.262): S&P/CRB ratio at 12-year lows.
- Fig 9.9 (p.263): S&P/CRB ratio since 1981 — halfway to 1980s lows.
- Fig 9.10 (p.264): gold/oil ratio 1971-2008 annotated; average 15.2.
- Fig 9.11 (p.272): USDX secular journey: −20%, +83%, −47%, +47%, −36%.

## Doctrine emphasis — intermarket/regime rules for gates G6/G11 (PLAYBOOK MATERIAL)
- The correlation rules section (gold-dollar with −0.84/+0.66/−0.80 regime flips; decade USD-commodity map; copper-AUD override; oil-CAD; yen-equity/VIX mirror; spread-VIX; EUR/USD yield-spread; gold/oil ratio) plus the setup rules with parameters are the book's gate-grade material: they are binary/conditioned regime filters, not signals.
- For G6 (intermarket/regime filter): use the pair-specific gates — copper for AUD, milk/food for NZD, oil for CAD/NOK, yield spreads for EUR/USD, VIX/equities for JPY/CHF, curve state for USD — each with its direction condition and regime-flip caveat (2005-type joint rallies; decade correlation rotation) recorded above.
- For G11 (risk-appetite gate): the four-yardstick stack (equities, VIX, IMM positioning, junk spreads) with the leading-divergence scenarios (spread lag behind VIX = risk-off extension; positioning extremes = contrarian reversal) is the parametrized expression; see playbook candidates below.

## Playbook candidates (candidate status; none promoted)
1. **LAI-gold-mcu-rank** (candidate): rank 8 majors by gold-denominated annual returns; long strongest vs weakest; contrarian fade at ranking extremes (p.33, 38, 47, 272).
2. **LAI-gold-breadth-usd** (candidate): gold rally breadth filter — gold-only vs broad-commodity gate on USD direction (p.46).
3. **LAI-copper-aud-gate** (candidate): AUD exposure gated on copper last-3-6-month direction + year-end direction; overrides rates/growth reads (p.88-89, 101, 104, 134).
4. **LAI-eurusd-spread-gate** (candidate): EUR/USD gated on 10y German-US spread direction; round-number confidence levels (p.122, 129).
5. **LAI-curve-inversion-usd** (candidate): dollar-selling window opened by latter-stage 10-2 inversion; lag budget 2 weeks-9 months (p.165, 170-176).
6. **LAI-spread-peak-hike** (candidate): 10-2 spread peak = hike-anticipation timer (8-13 months); USD/JPY bottom confirmation (2-6 months) (p.250-254).
7. **LAI-goldoil-recession-gate** (candidate): gold/oil ratio −20-30% from highs = downturn/rate-cut risk state; ratio bottom = short-rate peak marker (p.178-183, 263-264).
8. **LAI-carry-unwind-yen-chf** (candidate): risk-off entry long JPY/CHF on unwind triggers + VIX >30 + equity/VIX confirmation; extends across all yen crosses (p.130, 138, 146, 151-153).
9. **LAI-contrarian-carry-top** (candidate): fade carry at positioning extremes — yen shorts at four-year highs, swissy shorts extensive, USD/JPY at multiyear highs + VIX/equity extremes (p.154-156).
10. **LAI-junk-spread-lag** (candidate): leading risk-off setup when VIX/equities deteriorate before junk spreads widen; also complacency exit when spreads are excessively low (p.157-158).
11. **LAI-vix-equity-confirm** (candidate): fear needs confirmation — equity −2.5% moves count only with VIX +2-3%; VIX >30 fear / <20 complacency thresholds (p.147-148).
12. **LAI-oil-break-dollar** (candidate): restore dollar longs once oil breaks back below crisis thresholds (1991 mid-$30s precedent); trade oil-currency pairs on the same break (p.63, 65, 67-68).
13. **LAI-commodity-basket-split** (candidate): trade currencies through their commodity sub-baskets — oil (NOK/CAD/RUB/MXN), metals (AUD/CLP/PEN/ZAR), food-grain (AUD/NZD/CAD/BRL); production trends override prices (ZAR counter-case) (p.236-248).
14. **LAI-boldest-cutter-regime** (candidate): recession-year FX rule — back the boldest cutting central bank / perceived recovery leader (2001 Fed; 1975 dollar-inflation-peak turn) (p.53, 89-91).
15. **LAI-partisan-secretary-filter** (candidate): slow regime overlay — annual USDX matrix by partisan control + Treasury-secretary background pattern; consecutive-run tendency of dollar years (p.265-270).

## Open questions
- **Regime-flip detection**: the 2005 gold-dollar joint rally and decade correlation rotations are identified in hindsight; what real-time trigger (rolling-window sign change + duration) separates a regime flip from noise (p.31, 114, 232)?
- **Window/cadence**: chunks mix six-month rolling correlations (p.39), four-week rolling (p.232), monthly gold-oil (p.178), and annual aggregates (p.75) — which windows and recompute cadence for live gates?
- **Threshold translation**: recorded coefficient levels (−0.84, +0.66, −0.80, +0.53) are descriptive, not tradeable cutoffs; what correlation strength and persistence qualify for G6 activation?
- **Post-2008 validity**: data ends mid-2008 (QE, negative rates, ETF-ized commodities since); do the oil-dollar, carry, and gold-oil rules survive (p.217, 248, 224)?
- **Session windows**: 4pm-8pm EST yen window and S&P-session gauge mapping are EST-fixed; DST, holidays, and 24-hour FX need mapping to our execution stack (p.145-147).
- **Gold/oil ratio dating**: bottoms "precede" recessions/cuts without formal lead times per case; needs event-dating rules before gate use (p.178-183).
- **Annual regime tables**: partisan/secretary overlays are yearly and USDX-based; translation to trade-frequency filters is undefined (p.265-270).

## Distilled notes location
Full per-page distilled notes (S4) live in docs/research/learned/_chunks/laidi_cti/ (chunk_1a pp.1-52, chunk_1b1 pp.53-77, chunk_1b2 pp.78-102, chunk_2 pp.103-204, chunk_3 pp.205-305; each ends with a chunk stats line). This file is the book-level summary + accounting; playbook candidates and gate mapping continue in docs/research/learned/synthesis/laidi_cti.md.
