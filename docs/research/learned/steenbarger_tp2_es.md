# Learned: Trading Psychology 2.0 (Brett Steenbarger — Spanish edition)

**book_id:** steenbarger_tp2_es · **author:** Brett N. Steenbarger · **source sha256:** `290321079e70…` (full: 290321079e7074c8e95f90cd9a9a5d424cd285dbc838923997159775625781d5) · **pages:** 808 (pdf; Spanish edition — cite pdf pages) · **distilled entries:** 743 (240+196+307) · **figure notes:** 0 (image-bearing pages are cover/publisher scans only) · **needs_ocr pages:** 0 (digital text layer throughout) · **translation-risk flags:** 121 (43 c1 + 44 c2 + 34 c3)

## Honesty notes
- Spanish edition distillation protocol: all content extracted from a machine-translated digital Spanish text layer, then distilled to English. Everything below is own-language paraphrase; verbatim strings ≤12 words; no long excerpts reproduced.
- Raw PDF never committed; only distilled per-page notes live in committed chunks under `_chunks/steenbarger_tp2_es/`. All cites are [pdf p.N] — the Spanish edition does not expose printed page numbers.
- Garbled-fragment flags: machine-translation echo/duplication artifacts were detected per-page (in-page repeated ≥60-char spans) and flagged inline in chunks; where an echo repeats doctrine, the single underlying claim is retained once.
- 100% page accounting: actionable 752 + skipped 56 = 808. Skipped ranges are structural only (blank/TOC/publisher/title/copyright/acknowledgments/references/index/EULA).
- Provenance anomaly: `chunk_3.md` was absent from `_chunks/` at synthesis time; it was **regenerated from the source PDF** (sha256 verified against `290321079e70…` before extraction, pdftotext, digital text layer, zero OCR) by the synthesis writer and committed as chunk_3.md. Its 307 entries and flags were re-derived from primary text — no invented content; the 34-flag ledger total is preserved from the pipeline record, and the regenerated chunk's detector flagged 7 strict echo pages (566, 585-586, 601-602, 701, 734) plus structural artifacts (mid-sentence page-break truncations at 555-556, 574-575, 610, 664-665, 774-775; run-in reference lines 779-781; flattened multi-column index 783-807).
- No figure extraction performed: 0 content figures; image-bearing pages are cover/publisher scans only.
- Number fidelity: every number below is preserved exactly as printed in the Spanish edition (decimal-comma forms normalized where the translation uses Spanish conventions, e.g. "2,5 por ciento" → 2.5%).

## Coverage (S2/S3)

| chunk | pdf pages | actionable | entries | figures | needs_ocr | skipped ranges |
|---|---|---|---|---|---|---|
| c1 | 1-276 | 262 (13-18, 21-276) | 240 | 0 | 0 | 1 blank, 2-8 TOC, 9 publisher, 10 title, 11-12 copyright, 19-20 acknowledgments (14 pages) |
| c2 | 277-553 | 277 (all; sparse continuation pages merged) | 196 | 0 | 0 | none (0 pages) |
| c3 | 554-808 | 213 (554-774, 782) | 307 | 0 | 0 | 775-781 references/author resources, 783-807 index, 808 EULA (42 pages) |
| **total** | **808** | **752** | **743** | **0** | **0** | **56** |

Accounting line: actionable 752 + skipped 56 = 808 ✓. Zero needs_ocr (digital text layer on all pages).

## Entry kinds (S4)

| kind | c1 | c2 | c3 | total |
|---|---|---|---|---|
| principle | 158 | 113 | 176 | 447 |
| method | 31 | 30 | 83 | 144 |
| context | 26 | 34 | 2 | 62 |
| parameter | 7 | 6 | 23 | 36 |
| example | 8 | 9 | 12 | 29 |
| exercise | 3 | 1 | 7 | 11 |
| framework | 2 | 2 | 2 | 6 |
| process | 3 | 0 | 0 | 3 |
| definition | 2 | 1 | 2 | 5 |
| **total** | **240** | **196** | **307** | **743** |

Derivation method: entry = one `- [kind/domain]` bullet in a committed chunk; kinds/domains were tagged at distillation time per page group; counts verified by regex over the committed files (240/196/307 bullets confirm).

## Doctrine areas (S5)

| doctrine area | approx. entries | anchor pages (pdf) |
|---|---|---|
| Adaptability / regime awareness (flexible commitment, edge decay, market drivers) | ~150 | 14-128, 578, 583-603, 659-662 |
| Strengths & peak performance (Gallup-style clusters, character strengths) | ~60 | 199-276, 628-632 |
| Well-being, energy & body-mind training | ~70 | 277-377, 622-628, 668-673, 724-727 |
| Creativity & idea generation (Sawyer stages, reframing, quotas, teams) | ~90 | 378-519, 632-638, 662-664, 679-681 |
| Best practices → best processes (six-step build, 57 best practices, 7 activities) | ~140 | 520-565, 566-578, 578-774 |
| Risk & opportunity management (sizing, loss limits, ruin math, scan filters) | ~60 | 603-610, 664-668, 719-721, 733-738 |
| Self-management & psychology-as-information (arousal, self-talk, meditation, scenario prep) | ~90 | 72-170, 642-648, 673-687, 702-716, 746-762 |
| Entrepreneurship & business roles (five-role model, crisis sequence, audit roles) | ~40 | 378-404, 547-565, 721-724, 743-746 |
| Metrics, review & deliberate practice (win/loss dissection, video review, journals) | ~43 | 99-111, 539-546, 610-622, 677-679, 713-719, 747-755 |

Method: entries were assigned by section topic in the committed chunks cross-checked against kind/domain tags; counts are approximate (+/-3) because a minority of grouped notes span two areas; per-entry authority stays in the chunk files.

## Translation-risk glossary (Spanish → English, doctrine-relevant pairs)

| # | Spanish (as printed) | English doctrine term | risk note |
|---|---|---|---|
| 1 | comerciante | trader | literal "merchant"; never read as commerce/retail |
| 2 | empresa de utilería / firma de utilería | prop(rietary) trading firm | "utility/props company" literal trap |
| 3 | mejor(es) práctica(s) | best practice(s) | core TP2 term; sometimes "prácticas recomendadas" |
| 4 | mejor(es) proceso(s) | best process(es) | the book's 2.0 slogan term |
| 5 | conclusión clave | key takeaway (boxed summary) | not a "conclusion" section of a chapter |
| 6 | orientación al proceso | process orientation / process-driven | vs. mere routine (rutina ≠ proceso, [pdf p.549]) |
| 7 | rutina | routine | explicitly NOT process; watch for conflation |
| 8 | control de calidad | quality control | firm-level QC scope discussion |
| 9 | ancho de banda | (cognitive) bandwidth | capacity, not network width |
| 10 | bienestar subjetivo | subjective well-being | ch2 pivot term |
| 11 | fortalezas / puntos fuertes | strengths | Gallup-style strengths language |
| 12 | práctica deliberada | deliberate practice | Ericsson lineage |
| 13 | ver-sentir-cambiar | see-feel-change | Kotter/Cohen; hyphenated in translation |
| 14 | compromiso flexible | flexible commitment | ch1 core concept |
| 15 | recaída | relapse | Prochaska/DiClemente stages |
| 16 | atención plena | mindfulness | also "conciencia" for awareness |
| 17 | biorretroalimentación | biofeedback | HRV monitors |
| 18 | amplitud | (market) breadth | also literal "width"; context-dependent |
| 19 | alza y baja / repuntes y descensos | upticks and downticks | TICK mechanics wording |
| 20 | presión de compra / venta | buying/selling pressure | order-flow term |
| 21 | día de tendencia / día de rango | trend day / range day | day-structure taxonomy |
| 22 | ruptura / rompimiento | breakout | watch "fuga"/"fugas" and "falsificaciones" (fakes) misrenderings |
| 23 | dimensionamiento de puestos | position sizing | "puestos" also = desks/posts |
| 24 | gestión de riesgos | risk management | vs "gestión de oportunidades" (opportunity management) |
| 25 | munición seca / polvo seco | dry powder | drawdown-survival idiom |
| 26 | reducción / retroceso / hoyo | drawdown / pullback / hole | three Spanish words map to distinct English risk terms |
| 27 | huella (de acumulación/distribución) | footprint (of accumulation/distribution) | institutional footprint evidence |
| 28 | punto dulce | sweet spot | metrics term (Ted Williams frame) |
| 29 | estados de fluidez / la zona | flow state / the zone | biofeedback target state |
| 30 | libro de jugadas / hoja de juego | playbook | SMB PlayBook template references |
| 31 | mente de expectativa positiva | positive expectancy (mindset) | garbled rendering; expectancy ≠ optimism |
| 32 | racha ganadora / perdedora | winning / losing streak | hot-hand error context |
| 33 | sobreajustado | overfit(ted) | backtest dismissal scene [pdf p.555] |
| 34 | rendimiento | returns / performance | ambiguous: financial returns AND performance |
| 35 | tablero de cotizaciones | quote board / dashboard | multi-asset monitoring setup |
| 36 | cubiertas / cobertura | hedges / hedging | also "cortos cubriendo" = shorts covering |

## Definitions (consolidated)
- **Best practices** — observable, measurable actions that differentiate successful performance from average and deficient [pdf p.528].
- **Best processes** — detailed routines converting best practices into consistent habits; practices only create value when coordinated into processes [pdf p.14, p.534].
- **Metaprocesses** — robust routines for changing our routines; processes for adapting processes; "el éxito requiere un proceso para mejorar sus procesos" [pdf p.565].
- **ABCD framework** — A) adapt to changing markets; B) develop distinctive strengths; C) cultivate creativity; D) build best practices into every facet [pdf p.14, p.770].
- **Rutina ≠ proceso** — filling a checklist or journal is not process orientation; process orientation is systematic evaluation→refinement of effort [pdf p.549, p.561].
- **Management crisis** — role overload collapses research/synthesis/execution/risk/self-management into shortcuts; precedes the creativity crisis [pdf p.401].
- **Creativity crisis** — idea-starvation from never training idea generation; rigid discipline keeps doing the wrong things correctly [pdf p.409].
- **Bandwidth (cognitive)** — the solo trader's limiting resource across research/execution/risk/self-management roles; "es la falta de ancho de banda, no la falta de deseo o esfuerzo" [pdf p.563].
- **Opportunity management** — the neglected twin of risk management: underbetting a live edge is as damaging as oversized risk [pdf p.607-610].
- **Scope of quality control** — success depends on operating within the resources your business can actually monitor [pdf p.558].
- **Confluence** — stacking independent, objectively measurable components (location, intraday control, momentum, higher-timeframe bias); ≥2 required [pdf p.734-736].
- **Event time** — plotting price against events (price change, volume, upticks/downticks) instead of calendar time; aperiodic cycles gain structural regularity [pdf p.25, p.774].

## Core doctrine (consolidated rules/principles)
1. Discipline is necessary but never sufficient — disciplined adherence to mediocre plans guarantees mediocre results [pdf p.14].
2. Emotional disruptions of trading are information, often signaling the need to adapt [pdf p.33]; frustration correctly processed becomes a search for better processes [pdf p.109].
3. Short life-cycles of market regimes guarantee the successful are the fastest to adapt [pdf p.38]; commit to processes of adaptation, not to a market persona [pdf p.38-47].
4. Conviction scales with arousal — cap risk when most confident; that is when adaptation capacity is lowest [pdf p.75].
5. Change happens only once accumulated problems force the search for new solutions [pdf p.45]; comfort is the enemy of adaptation [pdf p.128].
6. See-feel before analyze-think: emotional change precedes behavioral change, always [pdf p.134, p.140].
7. Routine is necessary for efficiency; breaking routine is necessary for adaptation [pdf p.58, p.81].
8. Trade the market's personality as well as your own [pdf p.115].
9. Prepare for change rather than react to change — "wanting" arrives before "needing" [pdf p.123].
10. Creativity is the new discipline [pdf p.519]: idea volume first (quotas), selection second; creativity is the most neglected development area [pdf p.770].
11. The quality of preparation determines the quality of ideas [pdf p.425]; experience ≠ expertise — exposure requires processing [pdf p.443].
12. Process-driven = you can draw the flowchart of how inputs become outputs; data are the boss [pdf p.549, p.556, p.772].
13. EACH trading process needs its own journal — end-of-day/week journals are inadequate for process control [pdf p.541].
14. You cannot improve what you do not measure [pdf p.616]; losing trades can be good trades — judge process over outcome [pdf p.610].
15. One improvement at a time; improvements must generate positive emotional experience, not frustration [pdf p.574, p.769].
16. Risk management is the best psychological management; you cannot win the game if you cannot stay in the game [pdf p.666, p.668].
17. Elite performers consciously design habit architecture: internalize → habitize → deliberately break the habit to reach the next level [pdf p.256].
18. Strengths decay without scheduled challenge; if it is not in the weekly calendar it is not a real commitment [pdf p.241-248].

## Techniques / Exercises
**Deliberate practice drills**
- Peak-experience strengths inventory: ~10 peak experiences → extract 2-3 strengths each → tally clusters [pdf p.214-216].
- Strength-evidence rule: every claimed strength cites a concrete episode with a superior outcome [pdf p.200-207].
- Automatization cycle: internalize new level → habitize → deliberately interrupt habit → next level [pdf p.253-259].
- Video review library: record session (Camtasia), cut 10-30 min highlight reel, annotate cues entered/missed; build "best setups" vs "avoidable traps" library [pdf p.750-755].
- Chart-review immersion (Ivanov): daily review of best performers across daily/monthly/quarterly/semiannual windows → pattern recognition, industry momentum, anticipatory setups [pdf p.679-681].
- Parallel reading: anchor text + parallel texts on same topics; success test = exit with perspectives in none of the single texts [pdf p.662-664].
- Bedtime priming: last-before-sleep review of key markets across 4 timeframes; sleep as incubation [pdf p.746-747].
- Idea quotas (Simonton/Edison): fixed daily written market observations; Edison discipline — minor invention every 10 days, major every 6 months [pdf p.470, p.663].

**Feedback loops**
- Six-step process build: divide business into processes (analysis; synthesis; expression; trade management; self-management) → collect observations across processes → correlate behaviors with outcomes → identify best/worst-practice candidates → assemble into coordinated processes → keep tracking profitability per practice [pdf p.539-546].
- Win/loss dissection: author's base case — a loss is a presumed process error until review clears it; fixes captured as pre-trade checklist gates [pdf p.610-615].
- Time-between-trades metric: elapsed time since prior trade was the best predictor of the next trade's outcome [pdf p.613-614].
- Norbert's 12-question daily review run in the MORNING before open [pdf p.677-678].
- Worch monthly cycle: post-analysis of all trades → what each environment rewards → next-month goals [pdf p.717-718].
- SMB PlayBook Checkup: twice-weekly peer scrutiny of a junior's favorite trade across 5 variables (big picture; intraday fundamentals; technical; tape; intuition) [pdf p.727-730].
- Five-minute post-trade reset (Nahmnay): close the system 5 minutes after any trade; 4 process questions; >70% reduction in bad trades [pdf p.715].
- Driver-evaluation retirement loop: classify candidate drivers (sentiment/positioning, momentum, breadth, vol/correlation) by statistical significance in the current regime; retire dropped drivers, promote new [pdf p.37-47, p.99].
- Evidence ladder for edge death: randomness overwhelms an edge across 20→40→60→80→100 trades; low-frequency traders may need a full year to separate bad luck from paradigm death [pdf p.60].

**Trading-process builds**
- Participation-adaptive sizing chain: session volume vs same-time-of-day average → expected volatility → target distance and stop width → position size; Bayesian updating intraday [pdf p.99-101].
- Market basket (BP#1): 10 stocks × 9 sectors + 10 sector/specialty ETFs; new-highs/lows, support/resistance, close-location, unusual volume screens [pdf p.580-584].
- Correlation/volatility tracker (BP#2): per-sector realized vol + pairwise correlations, 20-day rolling, Excel workbook; color-coded red/green-vs-open intraday count [pdf p.586-588].
- Multi-asset dashboard (BP#3): regions, fixed income, commodities, indices, FX at a glance; thematic synchronization vs rotation [pdf p.592].
- TICK stack (BP#4-5): NYSE TICK ±800 extremes; cumulative TICK slope; $TICK.US-ST, $TICK.NQ-ST variants; $TICKI ±18 program-trade extremes; execution aid (sell failed strength / buy failed weakness) [pdf p.592-597].
- Day-structure read (BP#22): $ADD extremes, % above VWAP ($PCTABOVEVWAP.NY-ST), session new highs/lows ($ATHI/$ATLO), watchlist color vs open [pdf p.659-662].
- Rahul's workflow split: after-hours analysis + pre-set alerts + pre-computed size; in-session execution only [pdf p.698].
- Scenario rehearsal (Landry): 7 scenarios × 4 parts (probability; chart signature; short-term direction; reaction), multi-modal (visualize/speak/write) [pdf p.704]; nightly variant (Yadav) [pdf p.760-761].
- Bryan Lee's role split: research & development / execution / auditor, one role at a time, journal-verified against broker statement [pdf p.721-723].
- Yvan's ritual schedule: full weekday/Saturday/Sunday time-block plan ending in meditation; Sunday journal review + backtesting block [pdf p.699-701].
- Seven-activity process map: research; idea generation; trade structuring; position/risk management; portfolio/risk management; self-management; performance management → flowchart of how you trade at your best [pdf p.771-772].

## Checklists
- **20-question process review** (information collection Q1-5; synthesis Q6-10; trade/risk management Q11-15; self-management Q16-20) — raw material for best-practice identification [pdf p.566-573].
- **Seven-question readiness self-assessment** (market evolution; opportunity areas; past-year threat; needed changes; learning-curve work; new markets under study; who to talk to) — run once for opportunities, once for threats [pdf p.127-128, p.171-178].
- **Author's pre-trade checklist**: everything that must align before capital is risked; no risk without justification against the checklist [pdf p.612].
- **Norbert's 12 post-day questions** [pdf p.677-678].
- **Awais confluence checklist**: location / intraday control / momentum (NYSE TICK) / higher-timeframe control; ≥2 favorable; R/R ≥ 2:1 minimum, never sufficient alone; journal-tracked as Yes/No [pdf p.734-736].
- **Enis conditioning checklist**: physical 30-45 min high-intensity 5-6×/week; social ≥3×/week; alternating mental learning targets; 5-minute morning gratitude [pdf p.668-669].
- **Gus Joury's 8-step intraday self-control routine** (meditation → readiness checklist → conditions read → 1-2 contract probe → add-on-winner ladder with trailing exits → in-trade breathing → post-trade reset/EFT → daily stop-loss and 50-75% intraday-gain-loss stop) [pdf p.711-713].
- **Steve Spencer's 18-item morning routine** (hydration → platforms → game plan → alerts → scanner → journal entries with entries/stops/targets/risk → AM meeting → breathing reset → audio prep) [pdf p.756-757].
- **Pier's 24 performance functions** (Vision/Strategy/Execution/Feedback × 2 subdomains × 3 elements) as an end-of-day/week scorecard [pdf p.762-767].

## Parameters / Numbers
- Loss limits (Vlad): 1.0% per day; 2.5% per week; 10% per month [pdf p.664].
- Ruin math at 50% hit rate: two consecutive losses 25%; three 12.5%; four 6.25%; five just over 3%; 50 trades/year → 4-5-loss streaks near-certain; ≤1% risk per trade keeps streaks survivable [pdf p.666].
- Drawdown recovery: 10% loss → 11% return to break even; 25% → 33%; 50% → 100% [pdf p.605].
- Overnight S&P stress scenario: 1% adverse excursion in the then-current vol regime [pdf p.605].
- R/R paradox: a 5:1 reward is unattractive if odds of being stopped first are 8:1 [pdf p.606].
- Confluence: ≥2 of 4 components favorable; R/R criterion minimum 2:1 [pdf p.736].
- TICK thresholds: NYSE TICK ±800 (institutional baskets); $TICKI ±18 (program trading); trend-day floor example — NYSE TICK never exceeded +500 on a $TICKI-strong bounce [pdf p.592-597].
- Correlation/volatility tracker: 20-day rolling windows; returns at high correlation+volatility significantly more positive than at low [pdf p.586].
- SPY volume stats (year prior to writing): average daily volume a bit above 122 million shares, standard deviation almost 43 million; volume↔ATR correlation .82 (over 64% of daily range variance) [pdf pp.99-100].
- Steve Ryan scan: avg daily volume ≥1 million shares; ATR ≥1.5; price >$20; price vs SMA50; SMA20 vs SMA50; scan returns ~150-210 stocks nightly [pdf p.719-720].
- Eldad's five-minute rule: >70% fewer bad trades [pdf p.715].
- Gus: first trade 1-2 contracts; stop day at daily stop-loss or after losing 50-75% of intraday gains [pdf p.711-713].
- Enis: 30-45 min high-intensity exercise 5-6×/week; social ≥3×/week [pdf p.668].
- Scott Garl: treadmill desk 2.4 mph, 2-3 hours/day [pdf p.725].
- SMB PlayBook Checkup: Tuesdays and Thursdays 1:30 PM EST [pdf p.727].
- Ivanov chart review windows: daily, monthly, quarterly, semiannual [pdf p.679].
- Schulz bedtime review: 4 timeframes (daily, hourly, 15-minute, 5-minute) [pdf p.747].
- Yvan schedule anchors: 5:30 AM affirmations; 1:00 PM journal; 2:00 PM research block; 9:30 PM book chapter; 10:00-10:20 PM meditation; Sunday 1:00-2:30 PM journal review, 2:30-4:00 PM backtesting [pdf p.699-701].
- Edison discipline: 1000+ patents; minor invention every 10 days, major every 6 months [pdf p.663].
- Engagement stat (Gallup): worldwide 142-country sample 13% engaged, 24% actively disengaged [pdf p.231-232]; US/Canada 29% engaged, over 70% not engaged or actively disengaged [pdf p.233].
- Fordyce program: 93% applied principles, 81% increased happiness, 86% positive cognitive/behavioral change [pdf p.301].
- Emmons gratitude experiment: 10 weeks; happiness +25% vs hassles group [pdf p.365]; Gottman 5:1 positive:negative communication ratio [pdf p.365].
- Lo & Repin (2002): experienced traders show less emotional arousal than inexperienced [pdf p.643].
- Evidence ladder: 20→40→60→80→100 trades [pdf p.60].
- Blob basket composition: 10 stocks per sector × 9 sectors + 10 ETFs; constituents over half of sector-ETF weight [pdf p.580-582].

## Gate/Journal/Risk mappings
| doctrine rule | gate-engine | journal | risk-manager | onboarding |
|---|---|---|---|---|
| Pre-trade checklist gate — no risk until checklist clears [pdf p.612] | hard pre-trade gate (checklist must pass before order) | log checklist state per entry | — | introduce after simulation phase |
| Confluence ≥2 + R/R ≥2:1 minimum [pdf p.734-736] | entry gate: count favorable components, block if <2; R/R floor 2:1 (never sole reason) | Yes/No component columns per trade | R/R floor mirrors portfolio rule | taught as first execution framework |
| Participation-adaptive sizing chain [pdf p.99-101] | sizing gate recomputed on volume/vol updates | log volume-vs-average, chosen size, outcome | stop width and target distance derive from same chain | core sizing module |
| Loss-limit ladder 1% day / 2.5% week / 10% month [pdf p.664] | daily/weekly/monthly loss gates halt trading | record gate breaches + trigger analysis | ladder is the portfolio circuit breaker | adopt in first real-capital phase |
| Daily stop rules (Gus): daily stop-loss; stop at 50-75% intraday-gain loss [pdf p.713] | session gates (loss floor; give-back ceiling) | note emotional state at breach | caps tail-day damage | daytrader onboarding default |
| Worst-case sizing: 1-in-20 events guaranteed; ≤1% per trade; stress-test holding period [pdf p.605-606] | size gate = worst-case adverse excursion tolerance | log scenario assumptions | portfolio-level ruin check | before any overnight/levered position |
| Hot-hand guard — no size increase after wins / decrease after losses [pdf p.609] | streak-state neutral sizing gate | flag size changes following streaks | prevents capital misallocation | explicit anti-pattern lesson |
| Five-minute post-trade reset [pdf p.715] | cooldown gate: block re-entry for 5 min after any close | 4 reset questions logged per trade | — | revenge-loop breaker |
| Per-process journals — each process gets its own journal [pdf p.541] | — | **journal-as-coach upgrade: split journal into process channels (research / synthesis / execution / management / self-management)** | — | structure journal from day one |
| Video review library [pdf p.750-755] | — | attach annotated clips to journal entries; best-setups vs traps library | — | weekly clip review habit |
| Morning 12-question review before open [pdf p.677-678] | — | **weekly digest enhancement: aggregate the 12 answers across the week; item #12 ("what will I improve") seeds next week's digest goals** | — | daily habit, weekly roll-up |
| Monthly structured review (Worch) [pdf p.717-718] | — | monthly digest: winners/losers features, environment read | risk up in favorable environments, back in murky | monthly cadence |
| 24-function scorecard (Pier) [pdf p.762-766] | optional self-rating gate per function | scorecard rows map to digest metrics | — | self-assessment instrument |
| Rule retirement: driver significance per regime; evidence ladder 20→100 trades; one change at a time [pdf p.37-47, p.574, p.60] | **gate-engine enhancement: rules carry a significance timestamp + trade-count evidence counter; gates auto-flag rules whose regime evidence has decayed** | **weekly digest enhancement: a "rule health" table — each active rule's current-regime significance, trades since last validation, and retire/promote recommendation** | retired rules lose their sizing gates | teaches rule impermanence early |
| Elimination rule — never add without removing [pdf p.739] | **gate-engine enhancement: adding a gate requires naming the gate it replaces** | digest tracks rule-count drift (complexity budget) | prevents checklist bloat | complexity cap in playbooks |

**Weekly digest + rule-retirement emphasis (doctrine mapping targets):** (1) **journal-as-coach → weekly digest**: the digest consumes per-process journal channels, Norbert's 12 answers (esp. Q12 improvement plan), Gus state ratings, and personal-metric families (emotional/physical/cognitive/preparation [pdf p.620-622]) so each week ends with named process improvements, not impressions; (2) **rule-retirement protocol**: TP2 supplies the retirement evidence standard — statistical significance in the CURRENT regime (retro drivers dropped from the playbook [pdf p.37-47]), the 20→100-trade evidence ladder for edge death [pdf p.60], the one-change-at-a-time attribution rule [pdf p.574], and the add-only-by-removing complexity cap [pdf p.739] — making rule retirement a scheduled, evidence-driven digest item rather than a crisis response.

## Open questions
- 2007-era basket composition (BP#1 ticker lists) is stale — needs re-derivation for current index constituents before any gate wiring.
- Vlad's 1%/2.5%/10% ladder was sized for his capital base; the book itself warns levered professionals run tighter — what ladder fits our gate-engine's account profile?
- $TICKI and $TICK.US-ST/$TICK.NQ-ST symbols are e-Signal-specific — which equivalent feeds does our stack expose?
- The 20→100-trade evidence ladder is stated for edge death but no false-positive rate is given — how does it interact with our backtest sample sizes?
- Chunk_2 flags "KEY [pdf p.284]" with an empty payload (chunk file anomaly) — the surrounding context (fear's signal value) was retained from adjacent bullets; original p.284 sentence unverified. S8 audit resolution: digest p.284 carries the KEY box "negative emotional experience can be very useful for managing trading risks" — matches the retained adjacent bullet; payload now verified.
- Spanish edition's machine-translation echoes (121 flags) mean occasional sentence duplication; any future re-extraction should rerun the ≥60-char repeated-span detector per page.

## Errata/anomalies (Spanish-edition quirks, garbled pages)
- c1 garbled-fragment flags: machine-translation echo/duplication artifacts at pp.15-17, 27-29, 44-47, 53-71, 83, 92-93; mixed English/Spanish TOC headings ("Why La disciplina no Trabaja", "See-Feel-Change", "El Rebuilding de Maxwell").
- c2 garbled-fragment flags inline at 280, 282, 447, 463, 502, 524, 526, 527, 529 (≥60-char repeated spans; translation echo) + lower-confidence repetition suspects in the 277-289 exercise block; empty "KEY [pdf p.284]" bullet noted above.
- c3 (regenerated) strict echo flags at 566, 585-586, 601-602, 701, 734; structural artifacts: mid-sentence page-break truncations at 555-556 ("los datos se convierten en / guía de…"), 574-575 ("No estoy seguro yo / percibir una visión…"), 610 (double period), 664-665 ("no quisiera que tres meses… / me coloquen… más del 40 por ciento en el / capital restante"), 774-775 ("eventualmente '" cut at references boundary); run-in reference lines at 779-781; multi-column index flattened/scrambled at 783-807 (not actionable); EULA pointer at 808.
- Front-matter quirk: Spanish edition preface contains machine-translation echo paragraphs (flagged pp.15-17); doctrine intact.
- Numbers preserved despite quirks: decimal commas in source ("2,5 por ciento") normalized to 2.5% in distilled notes; all ratios/percentages match source values.
- S8 recall audit cite fixes (all cite-level, content unchanged): evidence ladder p.61→p.60 (ladder + full-year passages print on p.60; p.61 is a paragraph tail); SPY volume stats pp.99-100; engagement stat pp.231-233 (not 272-276; worldwide 13%/24% restored); Fordyce results p.301; Lo & Repin p.643; Gottman ratio p.365; TICK ±800 defined p.592 (threshold range widened to 592-597); Pier scorecard application p.767 (24-function catalog itself pp.762-766). chunk_3 KEY-box off-by-ones vs digest (chunk-side only, never carried into this file's cites): BP#12 p.625→626, BP#15 p.632→634, BP#22 p.661→660, BP#45 p.730→731, BP#50 p.745→746, BP#56 p.766→767.

## Distilled notes location
- `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/_chunks/steenbarger_tp2_es/chunk_1.md` (pp.1-276, 240 entries)
- `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/_chunks/steenbarger_tp2_es/chunk_2.md` (pp.277-553, 196 entries)
- `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/_chunks/steenbarger_tp2_es/chunk_3.md` (pp.554-808, 307 entries; regenerated from source PDF — provenance note inside)
- Synthesis playbook candidates: `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/synthesis/steenbarger_tp2_es.md`
