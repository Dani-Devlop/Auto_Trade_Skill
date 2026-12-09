# Learned4BookBeforeBackTest.md — master learning ledger (Phase-2, §7/§8)

Purpose: per-book anchors for everything learned BEFORE backtesting. The §8
gate blocks any backtest until all 7 batches are learned and this file is
complete + committed. Each anchor links the full per-book artifacts.

Copyright: all content below is own-language distillation with page citations;
raw books are never committed.

---

## Book 1 — brooks_trends: Trading Price Action Trends (Al Brooks) — LEARNED 2026-12-07

- source pdf sha256 `787300b78dcc…` · 479 pdf pages · **coverage 100%** (1,363 distilled entries, 130 figure notes, 15 skipped front-matter/blank/index pages, 7 part-divider pages flagged needs_ocr — typesetting codes only, no body text)
- artifacts: [learned file](docs/research/learned/brooks_trends.md) · [synthesis S5/S7](docs/research/learned/synthesis/brooks_trends.md) · [recall audit S8](docs/research/learned/audits/brooks_trends.md) (26 summaries, drift=0 after 3 page-cite corrections) · [chunks](docs/research/learned/_chunks/brooks_trends/) · commit refs: f10b169, f766dd2 + chunk 5/6 commits
- book thesis: every market on every TF is always either trending or ranging; the always-in direction is readable from bar structure (bodies/tails/overlap/breakouts); ~90% of volume is institutional and algorithmic so bar patterns are an efficient-market fingerprint; edges are small, so profitability comes from the trader's equation (probability x reward vs risk) plus with-trend discipline and 40%-against-expectation planning; one 5-min chart + 20-bar EMA, signal-bar close entries, one-tick beyond mechanical stops.
- doctrine mapping highlights (full version in synthesis):
  - entry: with-trend only for beginners; above bull signal bars that are trend bars (p.68, p.117); reversal-bar minimums (close above open/midpoint, lower tail 1/3-1/2) (p.121-122)
  - exit: stop one tick beyond signal bar extreme; reward at least twice the risk; swing part at measured-move targets (book-wide)
  - sizing: risk <= 1-2% per trade implied; position size from stop distance (book-wide)
  - risk: trader's equation framing; 40% adverse planning; blow-account definition (p.15)
  - microstructure: institutions/HFT drive bars; every trade has a profitable counterparty (p.34, p.480)
  - psychology: treat trading as a business of probabilities, not being right (book-wide)
- playbook candidates (12, candidate status — require §10/§12 backtests before any promotion): BT-high2-ma-pullback, BT-wedge-flag-continuation, BT-breakout-pullback, BT-first-pullback-spike, BT-ma-gap-bar-test, BT-micro-line-failure, BT-climax-tcl-second-entry-reversal, BT-spike-and-channel-day, BT-trending-tr-day-breakout, BT-range-fail-fade, BT-gap-first-bar-breakout, BT-double-bottom-bull-flag
- open questions: parameter sensitivity of EMA(20) pullback depth; wedge-flag fail rates per TF/session; climax-reversal second-entry reliability without visual climax judgment; range-fade edges after spread/costs on FX; gap-day behavior on 24h FX (gaps are FX-rare)
- citation spot-checks: 5/5 by synthesis agent (logged in synthesis file) + supervisor re-verified p.68 (trending decision) and p.121 (Signal Bars: Reversal Bars chapter) directly against the source PDF.

---

## Book 2 — brooks_ranges: Trading Price Action: Trading Ranges (Al Brooks) — LEARNED 2026-12-07

- source pdf sha256 `fa0d635fd144…` · 617 pdf pages · **coverage 100%** (1,788 distilled entries, 160 figure notes, 8 part-divider/blank flagged pages, index 606-617 + front matter skipped with reasons)
- artifacts: [learned file](docs/research/learned/brooks_ranges.md) · [synthesis](docs/research/learned/synthesis/brooks_ranges.md) · [recall audit](docs/research/learned/audits/brooks_ranges.md) (28 summaries, drift=0 after 2 page-cite corrections) · [chunks](docs/research/learned/_chunks/brooks_ranges/)
- book thesis: the market always tries to break out AND always tries to make breakouts fail; ~80% of breakouts and reversals fail, so ranges dominate and every range is a pullback on a higher TF; ranges give high-probability extreme fades plus 60%-bias continuation on breakout; only take trades with a positive trader's equation; barbwire/tight ranges demand standing aside.
- doctrine mapping highlights:
  - entry: fade range extremes with limits, prefer second entries (p.24-25 area); breakout above range with follow-through, buy breakout pullbacks (mid-book); tight range = breakout mode, do not trade inside (p.380)
  - exit: measured moves into range targets; scale at magnets; two-tick stops acceptable only with >=6-tick reward and 30-40% odds math (p.541)
  - risk: trader's equation in low-probability/high-reward form; holiday ranges (p.541 area)
  - microstructure: 90%+ institutional volume; dueling lines (p.344)
  - psychology: patience in barbwire; doing nothing is a position (book-wide)
- playbook candidates (10, candidate status): BR-high2-ma-pullback, BR-spike-measured-move, BR-range-extreme-fade, BR-breakout-pullback, BR-20gapbar-ma-test, BR-final-flag-trendline-break, BR-barbwire-whipsaw-fade, BR-stoprun-midday-trap, BR-double-bottom-bull-flag, BR-tight-range-breakout-mode
- open questions: breakout follow-through probabilities per session on FX; fade-edge viability after spread; 20-gap-bar equivalence on 24h markets; barbwire detection thresholds for automation
- supervisor re-verified p.411 (tight trading range 51-55% odds) directly against source PDF; synthesis agent logged 5/5 spot checks.

---

## Book 3 — brooks_reversals: Trading Price Action: Reversals (Al Brooks) — LEARNED 2026-12-07

- source pdf sha256 `881f25611518…` · 578 pdf pages · **coverage 100%** (1,752 distilled entries, 180 figure notes, 10 part-divider/blank flagged pages, front matter/index skipped with reasons)
- artifacts: [learned file](docs/research/learned/brooks_reversals.md) · [synthesis](docs/research/learned/synthesis/brooks_reversals.md) · [recall audit](docs/research/learned/audits/brooks_reversals.md) (26 summaries, drift=0 after 2 corrections) · [chunks](docs/research/learned/_chunks/brooks_reversals/)
- book thesis: reversals offer the best R:R but ~80% fail; a reversal is a process (trend-line break → test of extreme → second reversal convincing the always-in flip), not a candle pattern; most reversals end in ranges; early entries ~40-50% WR with multi-R reward, confirmed flips 60%+; climaxes/trapped traders power turns; same minimal method (5-min, 20-EMA, one-tick stops, smaller size when stops widen).
- doctrine mapping highlights:
  - entry: trend-line break + test + second entry (LL major reversal long p.early-book; LH short); wedge/TCL overshoot three-push; failed-breakout stop-run entries
  - exit: reversals often become ranges — take quick profits; scalp out at 1x-2x when countertrend
  - risk: reversal sizing cut when stops must widen; early-entry WR assumptions must support trader's equation
  - microstructure: climax exhaustion; trapped-trader fuel; institutional vacuums at S/R
  - psychology: not trying to pick tops/bottoms blindly; flipping always-in only on confirmation
- playbook candidates (12, candidate status): BX-ll-reversal-long, BX-lh-reversal-short, BX-final-flag-reversal, BX-climax-reversal-fade, BX-wedge-tcl-reversal, BX-failed-breakout-stoprun, BX-micro-double-extreme, BX-opening-reversal-swing, BX-always-in-flip-pullback, BX-double-bottom-pullback-long, BX-capitulation-gap-long, BX-hs-fail-continuation
- open questions: trend-line-break detection thresholds; climax quantification without eyeballing; second-entry reliability per TF/session on FX; reversal-to-range classification automation
- synthesis agent logged 5/5 citation spot-checks; audit drift=0 after 2 page-cite corrections.

---

## Book 4 — volman_upa: Understanding Price Action (Bob Volman) — LEARNED 2026-12-07

- source pdf sha256 `a566b445a611…` · 438 pdf pages · **coverage 100%** (825 distilled entries, 142 figure notes, front matter/index skipped with reasons)
- artifacts: [learned file](docs/research/learned/volman_upa.md) · [synthesis](docs/research/learned/synthesis/volman_upa.md) · [recall audit](docs/research/learned/audits/volman_upa.md) (24 summaries, drift=0 after 6 corrections incl. pip minimums, session windows, Ww/Mm entry details) · [chunks](docs/research/learned/_chunks/volman_upa/)
- book thesis: 5-min FX/index trading off structural patterns at concrete barriers; the pattern (sr-level, squeeze/box, combi powerbar+inside bar, 25-ema pullback reversal) defines a small action zone; entries wait for the pattern to BREAK then trade the immediate follow-through with tight initial stops (20/10 style baseline); risk capped ~2%; stand down around news; reduced-target interventions when follow-through is doubtful.
- doctrine mapping highlights:
  - entry: break of pattern line/box with powerbar confirmation (p.multiple); second-instance entries after a skipped break; 25ema pullback reversals
  - exit: pre-planned reduced targets at opposing structure; adverse-development exit ladder; scalps take quick profit at first barrier
  - risk: ~2% cap per trade; news stand-down windows; low-volatility markets need special handling
  - microstructure: broker/spread dependence for 5-min FX scalping; session liquidity (index futures at US open)
  - psychology: patience for the pattern; no forcing in stale boxes
- playbook candidates (12, candidate status): VU-squeeze-break, VU-combi-break, VU-pattern-break-pullback, VU-pullback-reversal-25ema, VU-trade-for-failure, VU-ww-mm-breakout, VU-bracket-20-10-base, VU-resistance-exit-scalp, VU-reversal-exit-manager, VU-news-flat-window, VU-lowvol-tick-scalp, VU-futures-open-scalp
- open questions: pattern-line detection automation; box/squeeze definitions in code; session windows CET vs UTC for FX majors; 20/10 bracket economics after spread on 5-digit FX quotes
- synthesis agent logged 5/5 citation spot-checks; audit drift=0 after 6 corrections (all recomputed from digest).

---

## Book 5 — volman_fpas: Forex Price Action Scalping (Bob Volman) — LEARNED 2026-12-07

- source pdf sha256 `907e8c89dc0f…` · 359 pdf pages · **coverage 100%** (776 distilled entries, 75 figure notes, 1 flagged page, front matter/index skipped with reasons)
- artifacts: [learned file](docs/research/learned/volman_fpas.md) · [synthesis](docs/research/learned/synthesis/volman_fpas.md) · [recall audit](docs/research/learned/audits/volman_fpas.md) (30 summaries, drift=0) · [chunks](docs/research/learned/_chunks/volman_fpas/)
- book thesis: professional 5-min FX scalping from a small toolkit of structural breaks (first/second break at 20-EMA, double doji, block break, range break with squeeze, advanced range breaks) executed with fixed-fractional sizing (units = capital x 2 x stop-factor, ~1% risk model), tight brackets, and strict session/condition selection; unfavorable conditions (news, stale boxes) are no-trade zones.
- doctrine mapping highlights:
  - entry: 2nd break of M/W at 20ema; block break with tension; range break on proper squeeze; missed-break retests
  - exit: fixed R targets + barrier-aware early exits; boomerang midrange re-entries
  - sizing: units = capital x 2 x (100/stop-pips) approximation, 1% model (p.324 formula verified)
  - risk: 1% per trade cap; trade volume scaling; words-of-caution checklist
  - microstructure: spread/broker costs dominate scalping economics; session selection
  - psychology: patience for tension; acceptance of missed trades
- playbook candidates (10, candidate status): VF-sb-mw-second-break, VF-fb-shock-pullback-first-break, VF-dd-20ema-double-doji, VF-bb-block-break-tension, VF-rb-squeeze-range-break, VF-irb-boomerang-midrange, VF-arb-pullback-barrier, VF-arb-cluster-rebreak, VF-countertrend-odd-event-break, VF-missed-break-retest
- open questions: 20-EMA break mechanics on M1/M5 FX data; squeeze quantification; EURUSD/GBPUSD-only universe vs skill's 15-pair matrix; cost feasibility of 10-15 pip scalps at typical retail spreads
- supervisor verified audit spot-check excerpt (p.324 sizing formula PASS); agent logged 5/5.

---

## Book 6 — beggs_ytc: YTC Price Action Trader, 6 volumes (Lance Beggs) — LEARNED 2026-12-07

- source pdf sha256 `3440af450939…` · 624 pdf pages · **coverage 100%** (1,185 distilled entries, 309 figure notes, 1 flagged page, front matter/index skipped with reasons)
- artifacts: [learned file](docs/research/learned/beggs_ytc.md) · [synthesis](docs/research/learned/synthesis/beggs_ytc.md) · [recall audit](docs/research/learned/audits/beggs_ytc.md) (28 summaries, drift=0) · [chunks](docs/research/learned/_chunks/beggs_ytc/)
- book thesis: top-down trade selection (H4/H1 context → H1/M15 setup → M15/M5 trigger) with a small setup family — TST of S/R, BOF (breakout failure), BPB (breakout pullback), weak pullbacks, complex pullbacks with undercut traps — all validated against trend/momentum/structure context; wholesale limit-entry protocol optional; risk 1% max per trade, daily timeout 2%, daily stop 3%.
- doctrine mapping highlights:
  - entry: TST/BOF/BPB trigger rules with entry-confirmation candles (M15/M5); limit "wholesale" protocol for patient entries
  - exit: initial stop beyond structure; partial scaling at 1R options; trailing on higher-TF swing structure
  - sizing: max 1% risk per trade (p.481 verified); graduated size during drawdown
  - risk: daily timeout at 2% drawdown from session highs; daily stop 3%; session-open read gates
  - psychology: journaling every candidate incl. skipped setups; patience at range boundaries
  - analysis: session-open strength/weakness read; trend/momentum/structure context trio
- playbook candidates (10, candidate status): BY-tst-sr-hold, BY-bof-trap, BY-bpb-continuation, BY-pb-weak-pullback, BY-cpb-undercut, BY-climax-fade, BY-news-exhaustion, BY-lwp-limit-protocol, BY-session-open-read, BY-range-boundary-set
- open questions: TST/BOF/BPF classification thresholds; session windows for FX majors vs the book's index/CFD focus; daily timeout mechanics in 24h markets; undercut-trap detection automation
- supervisor verified audit spot-check excerpt (p.481 1%/2%/3% risk ladder PASS); agent logged 5/5.

---

## Book 7 — naked_forex: Naked Forex (Nekritin & Peters) — LEARNED 2026-12-07

- source pdf sha256 `5039e34432a4…` · 290 pdf pages · **coverage 100%** (473 distilled entries, 134 figure notes, 3 full-page chart-image pages flagged needs_ocr, front matter/index skipped with reasons)
- artifacts: [learned file](docs/research/learned/naked_forex.md) · [synthesis](docs/research/learned/synthesis/naked_forex.md) · [recall audit](docs/research/learned/audits/naked_forex.md) (30 summaries, drift=0) · [chunks](docs/research/learned/_chunks/naked_forex/)
- book thesis: indicator-free forex trading off obvious support/resistance zones with a small setup zoo — big shadow, kangaroo tail, big belt (weekend gap), wammies/moolahs (double tests), last kiss, trendy kangaroo — sized with low-leverage (~10:1 effective max) and win-rate mindset; emotional discipline and routine beat prediction.
- doctrine mapping highlights:
  - entry: zone-rejection triggers (shadow/tail/belt closes), double-test second entries (wammie/moolah), last-kiss filtered breakouts
  - exit: fixed R or zone-target exits; mechanical variant (Molly's rules) for emotion removal
  - sizing: ~10:1 max effective leverage stance; consistent % risk
  - risk: zone-invalidation stops; correlated-exposure caution (yen-basket day overlay)
  - microstructure: broker/spread choice for swing FX; weekend gap mechanics
  - psychology: determination/routine in drawdowns; mechanical rules to bypass emotion
- playbook candidates (9, candidate status): NF-big-shadow, NF-kangaroo-tail, NF-big-belt, NF-wammie, NF-moolah, NF-last-kiss, NF-trendy-kangaroo, NF-mech-shadow, NF-yen-basket
- open questions: zone detection automation (round numbers/old S/R); kangaroo-tail rejection criteria; weekend-gap handling on 24h FX pairs; double-test double-bottom/top labeling rules
- supervisor verified audit spot-check excerpt (p.276 determination PASS); agent logged 5/5.

---
## Book 8 — dalton_mom: Mind Over Markets (Dalton, Jones, Dalton, Updated Ed.) — LEARNED 2026-12-08

- source pdf sha256 `abffd067b20a…` · 370 pdf pages · **coverage 100%** (772 distilled entries, 173 figure notes (inferred from captions), 1 needs_ocr page (p.93 TPO grid), 32 skipped pages with reasons)
- artifacts: [learned file](docs/research/learned/dalton_mom.md) · [synthesis](docs/research/learned/synthesis/dalton_mom.md) · [recall audit](docs/research/learned/audits/dalton_mom.md) (25 summaries, drift=0) · [chunks](docs/research/learned/_chunks/dalton_mom/)
- book thesis: Market Profile logic novice→expert — TPO structure, six day types, four open types, initiative vs responsive control, balance/imbalance, six special situations (3-I, Neutral-Extreme, VA Rule, Spikes, balance breakouts, gaps), performance equation.
- doctrine mapping highlights:
  - entry: open-type plays; VA Rule; balance-breakout acceptance; gap-with-initiative
  - exit: one-timeframing cessation; excess at extremes; POC migration; gap-erasure stops
  - risk: never fade trend days; no shorts at bracket lows before acceptance; breakout-failure scenarios pre-defined
  - microstructure: IB/range-extension/tail validation; HV-attract/LV-reject execution
  - psychology: results equation (self-understanding ≥75%); whole-brained prep
- playbook candidates (10, candidate status): MP-open-drive, MP-open-test-drive, MP-open-rejection-reverse, MP-open-auction-imbalance, MP-trend-day-ride, MP-ddt-reentry-fade, MP-value-area-rule, MP-spike-acceptance, MP-balance-breakout, MP-gap-go
- open questions: TPO/IB definition on 24h FX/crypto sessions; VA-rule filter thresholds; gap-fade odds on 24h sessions; p.93 needs visual pass
- supervisor verified audit spot-check excerpt (chunk_3 Value-Area Rule statistics 94%/97%) — PASS; agent logged 5/5.

## Book 9 — dalton_mip: Markets in Profile (Dalton with R.B. Dalton) — LEARNED 2026-12-08

- source pdf sha256 `e1776497e9bf…` · 225 pdf pages · **coverage 100%** (625 distilled entries, 82 figure notes (inferred), 0 needs_ocr, 25 skipped pages with reasons)
- artifacts: [learned file](docs/research/learned/dalton_mip.md) · [synthesis](docs/research/learned/synthesis/dalton_mip.md) · [recall audit](docs/research/learned/audits/dalton_mip.md) (25 summaries, drift=0) · [chunks](docs/research/learned/_chunks/dalton_mip/)
- book thesis: auction process across timeframes — brackets ~70-80% of time, balance-extreme trade location, excess vs acceptance, volume semantics (direction × volume), profile shapes, 70/30 diversified book capstone.
- doctrine mapping highlights:
  - entry: balance-extreme fades on low volume; breakouts on rising volume+acceptance; excess/spike reversals
  - exit: volume-divergence exits; poor lows/highs; structure-deterioration exits by own volition
  - sizing: 70/30 long/short book, 25%/35% rebalance bands (policy candidate)
  - risk: stop-raid vs true breakout; flat before major news; faster exits in counter-auctions
  - psychology: daily confidence checklist; act before proof is incontrovertible
- playbook candidates (7, candidate status): MIP-balance-extreme-fade, MIP-balance-breakout, MIP-excess-reversal, MIP-shape-continuation, MIP-volume-divergence-exit, MIP-anchor-mean-reversion, MIP-7030-diversification
- open questions: extreme-volume threshold parameterization; 3-5 test heuristic on FX/crypto; 2006-equity band policy regime transfer
- supervisor verified audit spot-check excerpt (chunk_2 p-shape/b-shape checklist) — PASS; agent logged 5/5.

## Book 10 — coulling_vpa: A Complete Guide to Volume Price Analysis (Coulling) — LEARNED 2026-12-08

- source pdf sha256 `24a10a3999d1…` · 273 pdf pages · **coverage 100%** (480 distilled entries, 82 figure notes (inferred), 0 needs_ocr, 13 skipped pages with reasons)
- artifacts: [learned file](docs/research/learned/coulling_vpa.md) · [synthesis](docs/research/learned/synthesis/coulling_vpa.md) · [recall audit](docs/research/learned/audits/coulling_vpa.md) (25 summaries, drift=0) · [chunks](docs/research/learned/_chunks/coulling_vpa/)
- book thesis: Wyckoff/VSA lineage — three laws (supply/demand, cause-effect, effort-result), validation-vs-anomaly bar discipline, accumulation/distribution campaigns, climaxes/tests, breakout clear-water, pivot-sequence trend following, three-timeframe method.
- doctrine mapping highlights:
  - entry: test-long; stopping-volume reversal; buying-climax reversal; clear-water breakouts; pivot-sequence follow
  - exit: pivot-failure congestion exits; momentum-warning reductions; 2-4-session climax transfers
  - sizing: 1% risk default; cause-and-effect scales targets
  - risk: WIN/WIN stops (inside congestion/opposite side); anomaly set as cancel triggers; NFP stop-hunt doji
  - microstructure: tick volume ≈90% FX proxy; same-feed relative volume; VAP density; delta
  - psychology: supertanker patience; VPA non-automatable warning
- playbook candidates (8, candidate status): VPA-test-long, VPA-upthrust-fade, VPA-no-supply-pullback, VPA-stopping-volume-reversal, VPA-buying-climax-reversal, VPA-breakout-clear-water, VPA-congestion-pivot-follow, VPA-momentum-warning
- open questions: tick-volume proxy validation per pair/session; inverted climax naming normalization; session relative-volume anchoring; Fig 4.13 caption erratum
- supervisor verified audit spot-check excerpt (chunk_2 test section low/high-volume branches) — PASS; agent logged 5/5.

## Book 11 — livermore_rso: Reminiscences of a Stock Operator (Lefèvre; annotated) — LEARNED 2026-12-08

- source pdf sha256 `096dd1f1a5c6…` · 438 pdf pages · **coverage 100%** (1,017 distilled entries, 116 figure notes (mostly archival plates, inferred), 0 needs_ocr, 48 skipped pages with reasons)
- artifacts: [learned file](docs/research/learned/livermore_rso.md) · [synthesis](docs/research/learned/synthesis/livermore_rso.md) · [recall audit](docs/research/learned/audits/livermore_rso.md) (30 summaries, drift=0) · [chunks](docs/research/learned/_chunks/livermore_rso/)
- book thesis: survival doctrine — sit tight with the primary trend, pyramid only what acts right (1/5 probes, trailing stops), never average losers, cut losses fast, confirm with real size, time element over price, tips are poison, liquidity governs exits, hope/fear inversion.
- doctrine mapping highlights:
  - entry: round-number/range-limit breakouts; confirm-then-scale real-size tests; leaders-fail rotation
  - exit: sell to sleeping point; 1-point trailing behind pyramid adds; reaction-based selling; liquidity partials
  - sizing: one-fifth probes; big bets on winners; capital segregation (annuities/trusts)
  - risk: no averaging down; no tips/inside info; never peril secured capital
  - microstructure: tape-lag/slippage realism; real-size market response reads
  - psychology: hope/fear inversion; judgment over gratitude; sitting tight as the core skill
- playbook candidates (6, candidate status): RSO-round-number-breakout, RSO-pyramid-trailing, RSO-confirm-then-scale, RSO-leaders-fail-rotate, RSO-news-lag-fade, RSO-liquidity-exit
- open questions: breakout distance/confirmation parameters; ATR-normalized trailing-stop equivalent; commentary pages paraphrase-only (copyright)
- supervisor verified audit spot-check excerpt (chunk_5 sitting-tight sections p.423-427) — PASS; agent logged 5/5.

## Book 12 — wyckoff_sitr: Studies in Tape Reading (Wyckoff 1910, public domain) — LEARNED 2026-12-08

- source pdf sha256 `210912f51464…` · 204 pdf pages · **coverage 100%** (440 distilled entries, 21 figure notes (text-referenced charts/tables), 1 needs_ocr page (p.196 compounding table), 19 skipped pages with reasons) · agent-fetched: archive.org item studiesintaperea00wyckrich (NOT_IN_COPYRIGHT evidence in state.json); wyckoff course component MISSING (no PD-verifiable source — notified once)
- artifacts: [learned file](docs/research/learned/wyckoff_sitr.md) · [synthesis](docs/research/learned/synthesis/wyckoff_sitr.md) · [recall audit](docs/research/learned/audits/wyckoff_sitr.md) (30 summaries, drift=0) · [chunks](docs/research/learned/_chunks/wyckoff_sitr/)
- book thesis: tape reading = immediate-trend science — resistance-anchored ratcheted stops, cost-derived 2-5pt profit minimums, volume tests of leaders, line of least resistance, dull-market accumulation breakouts, composite-trend discipline, hourly swing cadence, Nimble-Eighth compounding business plan.
- doctrine mapping highlights:
  - entry: dull-market breakout buys; least-resistance breaks; leader volume-test turns
  - exit: culmination-of-trend exits (spectacular bid = bait); four close reasons; flat at the gong
  - sizing: 10-share/$1,000 units; Nimble-Eighth compounding cap 1,200 shares; separate long-swing lots
  - risk: ~2pt max gross loss; never widen stops; averaging forbidden; no trades against composite trend
  - microstructure: pair-of-scales volume weighing; leader absorption 25-50k shares; break-to-advance ratios
  - psychology: seclusion/equanimity; overtrading→fear; clean slate daily
- playbook candidates (7, candidate status): SITR-dull-market-breakout, SITR-resistance-stop, SITR-volume-test-leader, SITR-least-resistance-break, SITR-composite-trend-filter, SITR-leader-rotation, SITR-hourly-swing-catch
- open questions: relative-volume translation of 1910 share-lot thresholds; session-close analogue on 24h markets; p.196 visual pass
- supervisor verified audit spot-check excerpt (chunk_2 dull-markets section) — PASS; agent logged 5/5.

---


# - Batch 3 anchors (appended 2026-12-09) -

## Book 13 - chan_quantitative: Quantitative Trading: How to Build Your Own Algorithmic Trading Business (Ernest P. Chan) - LEARNED 2026-12-09
- source sha256 2aa64ee2d1bb... · pages 256 (202 actionable, skipped listed in learned file) · distilled entries 335 · figure notes 8 · needs_ocr 9
- coverage 100% page accounting (chunks: 2); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/chan_quantitative.md · docs/research/learned/_chunks/chan_quantitative/ · docs/research/learned/audits/chan_quantitative.md · docs/research/learned/synthesis/chan_quantitative.md
- playbook candidates (6, candidate status): CQ-PAIR-GLDGDX, CQ-REV-1D-OPEN, CQ-BOUL-ES-5M, CQ-CPO-REGIME, CQ-KELLY-HALF, CQ-SEASON-RB-NG

## Book 14 - bailey_dsr: The Deflated Sharpe Ratio (Bailey & Lopez de Prado) - LEARNED 2026-12-09
- source sha256 cbf526b38edf... · pages 14 (13 actionable, skipped listed in learned file) · distilled entries 54 · figure notes 8 · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/bailey_dsr.md · docs/research/learned/_chunks/bailey_dsr/ · docs/research/learned/audits/bailey_dsr.md · docs/research/learned/synthesis/bailey_dsr.md
- playbook candidates (3, candidate status): BD-DSR-GATE, BD-TRIAL-LOG, BD-N-EST

## Book 15 - moskowitz_tsmom: Time Series Momentum (Moskowitz, Ooi & Pedersen) - LEARNED 2026-12-09
- source sha256 6adf47b2f117... · pages 23 (23 actionable, skipped listed in learned file) · distilled entries 115 · figure notes 7 · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/moskowitz_tsmom.md · docs/research/learned/_chunks/moskowitz_tsmom/ · docs/research/learned/audits/moskowitz_tsmom.md · docs/research/learned/synthesis/moskowitz_tsmom.md
- playbook candidates (2, candidate status): MT-TSMOM-12-1, MT-HORIZON-CAP

## Book 16 - moreira_vol: Volatility-Managed Portfolios (Moreira & Muir) - LEARNED 2026-12-09
- source sha256 32da206c7ac1... · pages 55 (50 actionable, skipped listed in learned file) · distilled entries 96 · figure notes 14 · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/moreira_vol.md · docs/research/learned/_chunks/moreira_vol/ · docs/research/learned/audits/moreira_vol.md · docs/research/learned/synthesis/moreira_vol.md
- playbook candidates (3, candidate status): MV-VOLTGT-22, MV-CAP-1.5, MV-ITM-CALLS

## Book 17 - chan_machine: Machine Trading: Deploying Computer Algorithms to Conquer the Markets (Ernest P. Chan) - LEARNED 2026-12-09
- source: PDF · 267 pp (220 actionable) · distilled entries 407 · figure notes 43 · needs_ocr 11
- coverage 100% accounting (chunks: 2); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/chan_machine.md · _chunks/chan_machine/ · audits/chan_machine.md · synthesis/chan_machine.md
- playbook candidates (5, candidate status): CM-KALMAN-PAIRS, CM-PCA-FACTORS, CM-GARCH-SHORTVOL, CM-BTC-MR, CM-OFLOW-THRESH

## Book 18 - carver_leveraged: Leveraged Trading (Robert Carver) - LEARNED 2026-12-09
- source: EPUB · epub lines 1-6273 (46 actionable blocks) · distilled entries 256 · figure notes 18 · needs_ocr 0
- coverage 100% accounting (chunks: 3); recall audit drift=0 over 30 summaries
- artifacts: docs/research/learned/carver_leveraged.md · _chunks/carver_leveraged/ · audits/carver_leveraged.md · synthesis/carver_leveraged.md
- playbook candidates (5, candidate status): CL-MAC-16-64, CL-STOP-TRAIL-0.5, CL-IDM-DIVERSIFY, CL-FORECAST-SCALE, CL-BROKER-CHECK

## Book 19 - bailey_pbo_main: The Probability of Backtest Overfitting (Bailey, Borwein, Lopez de Prado & Zhu) - LEARNED 2026-12-09
- source: PDF · 34 pp (32 actionable) · distilled entries 95 · figure notes 13 · needs_ocr 0
- coverage 100% accounting (chunks: 1); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/bailey_pbo_main.md · _chunks/bailey_pbo_main/ · audits/bailey_pbo_main.md · synthesis/bailey_pbo_main.md
- playbook candidates (3, candidate status): BP-CSCV-S16, BP-TRIAL-DISCLOSURE, BP-DEGRADATION

## Book 20 - bailey_pbo_appx: Mathematical Appendices to The Probability of Backtest Overfitting (Bailey, Borwein, Lopez de Prado & Zhu) - LEARNED 2026-12-09
- source: PDF · 8 pp (8 actionable) · distilled entries 24 · figure notes 3 · needs_ocr 0
- coverage 100% accounting (chunks: 1); recall audit drift=0 over 10 summaries
- artifacts: docs/research/learned/bailey_pbo_appx.md · _chunks/bailey_pbo_appx/ · audits/bailey_pbo_appx.md · synthesis/bailey_pbo_appx.md
- playbook candidates (1, candidate status): BPA-PBO-SENSITIVITY

## Book 21 - carver_systematic: Systematic Trading (Robert Carver) - LEARNED 2026-12-09
- source sha256 20c5fd7c711b... · pages 326 (270 actionable, skipped listed in learned file) · distilled entries 340 · figure notes 24 · needs_ocr 21
- coverage 100% page accounting (chunks: 2); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/carver_systematic.md · _chunks/carver_systematic/ · audits/carver_systematic.md · synthesis/carver_systematic.md
- playbook candidates (6, candidate status): CS-FCAP-BUFFER, CS-HALFKELLY-VOLTGT, CS-EWMAC-SET, CS-IDM-CORR, CS-COST-SPEEDLIMIT, CS-BOOTSTRAP-WEIGHTS

## Book 22 - ldp_afml: Advances in Financial Machine Learning (Marcos Lopez de Prado (ORIGINAL)) - LEARNED 2026-12-09
- source sha256 c6d8a2ac700b... · pages 393 (300 actionable, skipped listed in learned file) · distilled entries 569 · figure notes 153 · needs_ocr 27
- coverage 100% page accounting (chunks: 2); recall audit drift=0 over 20 summaries
- artifacts: docs/research/learned/ldp_afml.md · _chunks/ldp_afml/ · audits/ldp_afml.md · synthesis/ldp_afml.md
- playbook candidates (7, candidate status): LDP-TRIPLE-BARRIER, LDP-META-LABEL, LDP-PURGED-CV, LDP-FFD, LDP-OTR, LDP-HRP, LDP-BETSIZE-PROB

## Book 23 - aronson_ebta: Evidence-Based Technical Analysis (David R. Aronson) - LEARNED 2026-12-09
- source sha256 d7b14d3d06d3... · pages 528 (465 actionable, skipped listed in learned file) · distilled entries 709 · figure notes 179 · needs_ocr 0
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 30 summaries
- artifacts: docs/research/learned/aronson_ebta.md · _chunks/aronson_ebta/ · audits/aronson_ebta.md · synthesis/aronson_ebta.md
- playbook candidates (4, candidate status): AE-PERM-TEST, AE-MINING-NULL, AE-WALKFORWARD-3, AE-DETREND-BENCH

## Book 24 - kaufman_systems: New Trading Systems and Methods (Perry J. Kaufman) - LEARNED 2026-12-09
- source sha256 e02fa87c6ebf... · pages 1208 (1117 actionable, skipped listed in learned file) · distilled entries 1756 · figure notes 327 · needs_ocr 58
- coverage 100% page accounting (chunks: 8); recall audit drift=0 over 80 summaries
- artifacts: docs/research/learned/kaufman_systems.md · _chunks/kaufman_systems/ · audits/kaufman_systems.md · synthesis/kaufman_systems.md
- playbook candidates (8, candidate status): KS-DONCHIAN-ADAPT, KS-OSC-FADE, KS-DIVERGENCE, KS-KAMA-ER, KS-TRIPLE-SCREEN, KS-KURTOSIS-SKEW, KS-SHOCK-AUDIT, KS-GASP-ALLOC

## Book 25 - tharp_trade_your_way: Trade Your Way to Financial Freedom (Van K. Tharp) - LEARNED 2026-12-09
- source sha256 6ee3290e0548... · pages 181 pdf (2-up scan -> ~343 book pages; BOOK-page cites via calibrated LEFT=2*pdf-20/RIGHT=2*pdf-19) (176 actionable, skipped listed in learned file) · distilled entries 661 · figure notes 38 · needs_ocr 10
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 45 summaries (6 corrections)
- artifacts: docs/research/learned/tharp_trade_your_way.md · _chunks/tharp_trade_your_way/ · audits/tharp_trade_your_way.md · synthesis/tharp_trade_your_way.md
- book thesis: a trading system is a business of expectancy x opportunity x position sizing — Holy Grail is inside (R-multiple thinking); entries are the least important component; expectancy (mean R) with enough opportunity beats win-rate worship; sizing models decide ruin or survival; discipline over prediction.
- playbook candidates (14, candidate status): TY-01 TY-02 TY-03 TY-04 TY-05 TY-06 TY-07 TY-08 TY-09 TY-10 TY-11 TY-12 TY-13 TY-14 (named in synthesis: expectancy checklist gate, 55% entry-reliability test, NR setup, volatility breakout, noise-estimate stop, scaling-out-is-reverse-sizing warning, Models 1-4 sizing, etc.)

## Book 26 - tharp_position_sizing: Van Tharp's Definitive Guide to Position Sizing (Van K. Tharp) - LEARNED 2026-12-09
- source sha256 6264df4a1bb1... · pages 399 pdf (book ~ pdf-19; scanned, full OCR) (352 actionable, skipped listed in learned file) · distilled entries 821 · figure notes 59 · needs_ocr 70 (appendix screenshots + garbled table pages, (ocr?) flags)
- coverage 100% page accounting (chunks: 4); recall audit drift=0 over 40 summaries (7 corrections)
- artifacts: docs/research/learned/tharp_position_sizing.md · _chunks/tharp_position_sizing/ · audits/tharp_position_sizing.md · synthesis/tharp_position_sizing.md
- book thesis: objectives drive sizing method; R-multiples + expectancy/SD = SQN system quality; percent-risk sizing via CPR with portfolio-heat governance; SQN and ruin tables set safe risk ceilings; martingale-family models (incl. naive Kelly/optimal-f use) belong on the avoid-list.
- playbook candidates (15, candidate status): TPS-AVOID-LIST TPS-CPR TPS-FRPS-MAXDD TPS-HEAT-GOVERNANCE TPS-MC-VALIDATION TPS-MM-SPLIT TPS-PCTRISK-CAPS TPS-R-BOOK TPS-RDD-SIZING TPS-REBALANCE-SQN TPS-REGIME-SQN TPS-SCALE-OUT-MONITOR TPS-SQN-GATE TPS-TWOTIER TPS-VOL-EXPOSURE

## Book 27 - vince_portfolio_math: The Handbook of Portfolio Mathematics (Ralph Vince) - LEARNED 2026-12-09
- source sha256 c1af6f615f19... · pages 445 pdf (book ~ pdf-23) (414 actionable, skipped listed in learned file) · distilled entries 1036 · figure notes 83 · needs_ocr 7
- coverage 100% page accounting (chunks: 4); recall audit drift=0 over 64 summaries (8 corrections)
- artifacts: docs/research/learned/vince_portfolio_math.md · _chunks/vince_portfolio_math/ · audits/vince_portfolio_math.md · synthesis/vince_portfolio_math.md
- book thesis: reinvestment turns arithmetic into geometric growth; optimal f maximizes TWR but its historical DD >= f property makes raw optimal f untradeable; portfolios are solved jointly in leverage space; the drawdown-constrained new model (maximize growth s.t. RD(b) <= tolerance) is the practical allocator.
- playbook candidates (13, candidate status): VP-CORR-GUARD VP-DC-ALLOC VP-DD-BUDGET VP-DEPENDENCY-DEFAULT VP-F-SIZING VP-GRADIENT-SWITCH VP-HORIZON-T VP-LIQUIDITY-DEFAULT VP-MARGIN-CAP VP-ME-GATE VP-SCENARIO-GATE VP-SPLIT-EQUITY VP-WEIGHT

## Book 28 - thorp_kelly: The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market (Edward O. Thorp) - LEARNED 2026-12-09
- source sha256 785fc9b66be3... · pages 44 pdf (book pp.385-428) (42 actionable, title/TOC + references skipped) · distilled entries 139 · figure notes 14 · needs_ocr 0 · uploaded 2.4MB file VERIFIED as this paper (no fetch needed)
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 24 summaries (5 corrections)
- artifacts: docs/research/learned/thorp_kelly.md · _chunks/thorp_kelly/ · audits/thorp_kelly.md · synthesis/thorp_kelly.md
- book thesis: maximize expected log growth; discrete Kelly f* = edge-over-odds (bp-q)/b, continuous f* = (m-r)/s^2; full Kelly carries x^(2/c-1) drawdown law (half-capital prob 1/2) so practitioners trade fractional Kelly 0.5f* <= f < f* (growth loss <= ~25%, ruin prob collapses x^3 at half Kelly); estimation error and joint-distribution requirements are hard constraints.
- playbook candidates (10, candidate status): TK-half-kelly-band TK-dd-exponent-check TK-edge-shade TK-overbet-ban TK-goal-time-min TK-joint-dist-req TK-waiting-bet-dilution TK-significance-time TK-input-sensitivity TK-no-deploy-extreme

## Book 29 - elder_new_trading: The New Trading for a Living (Alexander Elder) - LEARNED 2026-12-09
- source sha256 4737b541cff6... · pages 312 pdf (book ~ pdf-18) (257 actionable, skipped listed in learned file) · distilled entries 698 · figure notes 71 · needs_ocr 6
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 43 summaries (4 corrections)
- artifacts: docs/research/learned/elder_new_trading.md · _chunks/elder_new_trading/ · audits/elder_new_trading.md · synthesis/elder_new_trading.md
- book thesis: trading = mind + method + money; triple-screen orchestrates timeframes (factor-of-5 pairs; weekly trend + daily timing; same-direction = stand aside); Impulse color rules censor counter-trend entries; the 2% rule caps per-trade risk incl. costs, the 6% rule caps monthly loss+open-risk, Iron Triangle A/B converts both into exact position size.
- playbook candidates (15, candidate status): EL-2pct-6pct-gates EL-atr-trailing-stop EL-cuffing-breakeven EL-divergence-zero-cross EL-false-breakout-divergence EL-impulse-pullback EL-iron-triangle-sizing EL-kangaroo-tail EL-nhnl-spike-bounce EL-nic-second-extreme-stop EL-safezone-stop EL-stairstep-3atr-exits EL-trade-apgar EL-triple-screen-WS-fade EL-value-zone-entry

---

## Book 30 - harris_te: Trading and Exchanges: Market Microstructure for Practitioners (Larry Harris) - LEARNED 2026-12-09

- source pdf sha256 `f222769f84db…` · 657 pdf pages (590 actionable; skipped: front matter pp.1-15, part dividers/blank pp.44/233/289+290/431/495+496/613/631, bibliography pp.614-630, index pp.632-656) · distilled entries 2,376 · figure notes 69 · figure-page renders 75 PNG @150dpi (gitignored; prior-session renders lost to recycle, re-rendered from raws 2026-12-09) · needs_ocr 12 (dividers/blank/index - no body text); 15 chunk-flagged garbled-text pages carried with (?) flags
- coverage 100% page accounting (chunks: 7); recall audit drift=0 over 30 summaries (8 corrections)
- artifacts: docs/research/learned/harris_te.md · _chunks/harris_te/ · audits/harris_te.md · synthesis/harris_te.md
- book thesis: liquidity provision vs adverse selection is the central tension: spreads decompose into a reversible transaction-cost component and a permanent adverse-selection component (Glosten-Milgrom 2*P*E), limit orders are free options with non-fill/chase/timing-option risk, and equilibrium spreads adjust until the marginal trader is indifferent; markets are tools for utilitarian flow, costs are the viability gate (most active managers underperform by trading too much, not by being wrong), and structure choices (dealer/order-driven/brokered/hybrid, tick size, halts, fragmentation) redistribute liquidity and informativeness rather than creating free quality upgrades.
- playbook candidates (15, candidate status): HAR-spread-regime HAR-spread-decomp-check HAR-depth-min HAR-adverse-sel-markers HAR-mkt-vs-limit HAR-limit-payoff HAR-impact-cap HAR-exec-cost-budget HAR-cost-iceberg HAR-block-discipline HAR-crossing-use HAR-session-venue HAR-stop-guard HAR-info-event-window HAR-uninformed-gate

## Book 31 - lien_dts: Day Trading and Swing Trading the Currency Market (Kathy Lien) - LEARNED 2026-12-09

- source pdf sha256 `ef81cef64b7e…` · 292 pdf pages (236 actionable; skipped: front matter + image-only chart pages (OCR empty by nature) + references) · distilled entries 800 · figure notes 97 · figure-page renders 64 PNG @150dpi (gitignored) · needs_ocr 9 · 19 printed errata/anomalies logged (e.g. p.158 P/L 425/645 vs computed 325/745; p.97 ADX >20/>25 conflict) - recorded, never corrected
- coverage 100% page accounting (chunks: 5); recall audit drift=0 over 28 summaries (3 corrections, synthesis files)
- artifacts: docs/research/learned/lien_dts.md · _chunks/lien_dts/ · audits/lien_dts.md · synthesis/lien_dts.md
- book thesis: FX built on what is observable (price, sessions, implied vol, risk reversals, macro data); the durable edge is a fusion - fundamentals pick direction and pair, technicals pick entry, sessions pick the moment; London/NY overlap holds ~70% of European-hours and ~80% of US-hours average range; every setup sits downstream of a regime call (ADX thresholds, 1m vs 3m implied vols, risk reversals) selecting between parametrized breakout/fade playbooks; rate differentials are the top fundamental driver (carry checklists, 10y spreads, CB reaction functions); losses come from psychology and fixed 1:2 R:R with 2% equity caps, not indicator choice.
- playbook candidates (15, candidate status): LIE-20d-breakout LIE-channel-break LIE-double-bb-fade LIE-double-bb-trend LIE-double-zero LIE-fader LIE-inside-days LIE-mt-breakout LIE-mt-range LIE-mt-trend LIE-overview-sheet LIE-perfect-order LIE-range-2of3 LIE-real-deal LIE-trend-3rules

## Book 32 - laidi_cti: Currency Trading and Intermarket Analysis (Ashraf Laidi) - LEARNED 2026-12-09

- source pdf sha256 `9ab2824c167c…` · 305 pdf pages (249 actionable; skipped: covers pp.2/4, part dividers pp.9/10/20/22/24/48/74/184/276/304, chart-only pages per chunks) · distilled entries 838 · figure notes 142 · figure-page renders 5 PNG @150dpi (gitignored) · needs_ocr 12 · stat-line erratas preserved+flagged: chunk_1b1 actionable 52-recorded vs 24-verified; chunk_1b2 entries 72-vs-80; figure stat flags 18/23, 59/57, 41/32; per-entry grep 838 audit-verified
- coverage 100% page accounting (chunks: 5); recall audit drift=0 over 26 summaries (6 corrections)
- artifacts: docs/research/learned/laidi_cti.md · _chunks/laidi_cti/ · audits/laidi_cti.md · synthesis/laidi_cti.md
- book thesis: currencies behave as cross-asset derivatives of rate differentials, oil/gold/metals/food and equity flows; every headline correlation is regime-dependent (gold-USD -0.84 in 1999-2008 flipping to +0.66 in 2005; decade rotations of the dollar's strongest commodity link); risk appetite (equities, VIX, IMM positioning, junk spreads) is the dominant FX dynamic since the late 1990s via JPY/CHF funding; central banks drive through divergence, path and credibility rather than rate levels; the yield curve (inversions preceded 6 of 8 recessions; spread peaks front-ran all four tightening cycles) is the forecasting instrument; US twin deficits financed on reserve-currency privilege form the secular canvas.
- playbook candidates (15, candidate status): LAI-boldest-cutter-regime LAI-carry-unwind-yen-chf LAI-commodity-basket-split LAI-contrarian-carry-top LAI-copper-aud-gate LAI-curve-inversion-usd LAI-eurusd-spread-gate LAI-gold-breadth-usd LAI-gold-mcu-rank LAI-goldoil-recession-gate LAI-junk-spread-lag LAI-oil-break-dollar LAI-partisan-secretary-filter LAI-spread-peak-hike LAI-vix-equity-confirm

## Book 33 - menkhoff_cm: Currency Momentum Strategies (Menkhoff, Sarno, Schmeling, Schrimpf - BIS WP 366) - LEARNED 2026-12-09

- source pdf sha256 `dc204925f1ec…` · 89 pdf pages (80 actionable; skipped: cover pp.1-2, references pp.46-51, appendix divider p.72) · distilled entries 167 · figure notes 13 · figure-page renders 41 PNG @150dpi (gitignored) · needs_ocr 1 · committed PDF verified as BIS Working Paper No 366 (Dec 2011, incl. Andreas Schrimpf; SSRN 1971680) - working-paper version of the JFE article; documented as Errata #1; Table 3 (1,50)-vs-(5,20) and Table A.2 subperiod flags preserved; rule 20 units corrected to annualized per caption
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 24 summaries (1 correction)
- artifacts: docs/research/learned/menkhoff_cm.md · _chunks/menkhoff_cm/ · audits/menkhoff_cm.md · synthesis/menkhoff_cm.md
- book thesis: FX cross-sectional momentum (1-12m lookback, 1-12m hold, up to 48 USD-quoted currencies, 1976-2010) earns up to ~9.46% p.a. [t 5.31, SR 0.95 vs carry 0.82], unexplained by conventional factors and surviving halved transaction costs; momentum lives in the ranking (portfolio 9.46%/0.95 vs per-currency trend rules 4.86%/0.45-0.76); profits are spot-driven, essentially carry-uncorrelated (rho <= 0.07; +0.80% vs -0.05% p.m. in the 2007-09 crisis) and positively skewed (+0.06 vs carry -0.69); fundamental anchoring caps the horizon (post-formation drift peaks 8-12 months then reverses; f=h=12 earns 1.89%); survivors concentrate where limits to arbitrage bind (IVOL ~8% vs ~4%, country risk both ends, minor-currency costs, >70% monthly turnover).
- playbook candidates (12, candidate status): CM-xs-1-1 CM-xs-12-1-spot-control CM-xs-sextile-6-1 CM-universe-N40-EM CM-horizon-cap-12m CM-ivol-tilt CM-countryrisk-both-ends CM-cost-scenario-set CM-turnover-cost-budget CM-filter-battery CM-carry-combo CM-momentum2-overlay

## Book 34 - menkhoff_op: The Obstinate Passion of Foreign Exchange Professionals: Technical Analysis (Lukas Menkhoff & Mark P. Taylor) - LEARNED 2026-12-09

- source pdf sha256 `f66fc2c189f5…` · 37 pdf pages (33 actionable; skipped: references pp.34-37 (begin mid-p.33; p.33 kept actionable for concluding paragraphs)) · distilled entries 128 · figure notes 11 · figure-page renders 5 PNG @150dpi (gitignored) · needs_ocr 0 · Fig 4 (p.29) values verified against page render (solid 84.2-84.9/32.1/4.2; edges 83.6-86.7/24.1-40.3/1.8-6.9) - approximate flag lifted; p.4 filter-rule formula garbled in source text layer, preserved in own words
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 24 summaries (3 corrections, audit-file only)
- artifacts: docs/research/learned/menkhoff_op.md · _chunks/menkhoff_op/ · audits/menkhoff_op.md · synthesis/menkhoff_op.md
- book thesis: nearly all FX professionals use TA (~90%+ in every survey), almost always blended with fundamentals (exclusive reliance <=10%), weighted most at short horizons; TA excess returns were real and mostly survive risk adjustment, but shrink as capital crowds signals (1990s MA profits; >$1tn hedge-fund AUM) and an industry-good IR of 0.5 needs ~11 years of live data for 5% significance - the honest bottleneck is validation length; the surviving explanation is that TA rationally processes nonfundamental determinants (bandwagon sentiment, overreaction, speculative flows) that dealers rate ~85% of intraday rate determination vs ~4% at long horizons, grounded in order clustering at big figures and half figures.
- playbook candidates (12, candidate status): OP-horizon-weight OP-intraday-sentiment-scope OP-round-figure-exits OP-ma-band-510-150 OP-filter-rule-xpct OP-rsi-7030-reversal OP-breakout-momentum OP-news-underreaction-window OP-intervention-session-gate OP-vol-regime-activation OP-complement-pair OP-ir-validation-horizon

## Book 35 - gao_mim: Market Intraday Momentum (Gao, Han, Li, Zhou) - LEARNED 2026-12-09

- source pdf sha256 `c4dfaef5c274…` · 57 pdf pages (50 actionable; skipped: cover/title pp.1-2, references pp.34-38) · distilled entries 115 · figure notes 19 · figure-page renders 23 PNG @150dpi (gitignored) · needs_ocr 0 · Figures 1-3 descriptions verified against page renders pp.39-41 (Fig 1 r1 dip ~-0.5 1998, r12 trough ~-2.5 2001, jump ~13.5 late-2008; Fig 2 trough 4.8e6 slot 7, high-vol slot-1 ~1.7e7; Fig 3 max ~38-39bp 2001, crisis ~10.5bp, end ~0.5-1bp); Table 2 crisis-start date discrepancy (Dec 3 vs Dec 2, 2007) logged in Open questions
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 24 summaries (0 corrections)
- artifacts: docs/research/learned/gao_mim.md · _chunks/gao_mim/ · audits/gao_mim.md · synthesis/gao_mim.md
- book thesis: the market's first half-hour return (overnight-news dominated) predicts the last half-hour return the same day with predictive R2 1.6% (2.6% adding the second-to-last half hour); out-of-sample R2_OS 1.4-2.0%; a sign timer pays 6.67%/yr (Sharpe 1.08 vs 0.29 buy-and-hold; CER +6.02-6.18%/yr at risk aversion 5); predictability concentrates where institutions trade - high-vol/high-volume days (R2 3.1-3.3%), recessions (6.6%), macro-news days (FOMC minutes 11.0%); mechanisms: infrequent portfolio rebalancing + late-informed traders chasing morning news into the liquid close; replicates across ten ETFs, strongest in the least-liquid (CER to 17.71%/yr, FXI); mirror image: last-half-hour negatively predicts next morning (beta -9.12 SPY).
- playbook candidates (12, candidate status): MIM-session-momentum-r1 MIM-sign-agreement-flat MIM-overnight-signal MIM-vol-tercile-filter MIM-volume-tercile-filter MIM-news-day-boost MIM-up-morning-only MIM-illiquid-etf-set MIM-spread-cost-gate MIM-monthend-skip MIM-r12-regime-gate MIM-recession-gate

---

# - Batch 6 anchors (appended 2026-12-09) -

## Book 36 - douglas_zone: Trading in the Zone (Mark Douglas) - LEARNED 2026-12-09
- source sha256 c3df07c75289... · pages 121 pdf (2-up scan; book-page cites from running heads; actionable/skipped accounting in learned file) · distilled entries 495 · figure notes 0 · needs_ocr 0
- coverage 100% page accounting (chunks: 2); recall audit drift=0 over 34 summaries (5 corrections)
- artifacts: docs/research/learned/douglas_zone.md · _chunks/douglas_zone/ · audits/douglas_zone.md · synthesis/douglas_zone.md
- book thesis: consistency is a mindset product, not an analysis product — the market is a probabilistic stream of unique moments ("anything can happen"); pain-avoidance + need-to-be-right distort perception, so the cure is the five fundamental truths + four fundamentals installed through a mechanical 20-trade exercise (predefined risk you truly accept, scaling out to risk-free opportunity, taking every signal); rigid rules with flexible expectations.
- doctrine targets: probabilistic mindset + accept-risk-before-entry → pre-trade checklist items (gate-engine); no-prediction discipline + expectancy-based reporting → journal/risk-manager; mechanical-stage exercise → onboarding.
- playbook candidates (14, candidate status): ZN-1..14 (five-truths gate, accept-risk precommitment, 20-trade sample discipline, scaling-out to risk-free, rigid-rules/flexible-expectations, thinking-in-probabilities reporting, no-prediction journal rule, self-discipline-as-redirect, consistency-mindset equity expectations, market-anything-can-happen axiom, edge-definition lock, pain-avoidance audit, need-to-be-right veto, identity-formation practice)

## Book 37 - steenbarger_tp2_es: Trading Psychology 2.0 (Brett Steenbarger) - LEARNED 2026-12-09
- source sha256 290321079e70... · pages 808 pdf (SPANISH EDITION — distilled to English; cite pdf pages; translation-risk flags 121) · distilled entries 743 · figure notes 0 · needs_ocr 0
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 33 summaries (8 corrections)
- artifacts: docs/research/learned/steenbarger_tp2_es.md · _chunks/steenbarger_tp2_es/ · audits/steenbarger_tp2_es.md · synthesis/steenbarger_tp2_es.md
- book thesis: discipline is a floor not a ceiling — even automated systems lose with mediocre process; treat the trader as an entrepreneur running an edge-factory (edges are perishable under regime change): audit your best trades → coordinate best practices into checklisted processes across seven activities → feed the loop with deliberate practice + objective metrics + well-being budget; emotions are information; rule retirement breaks ego-attachment to the "old owner's menu".
- doctrine targets: deliberate practice + feedback loops + journal-as-coach → weekly digest + rule-retirement protocol enhancements (journal); process checklists → gate-engine/onboarding.
- playbook candidates (15, candidate status): TP2-1..15 (best-practice audit, seven-activity process map, edge-perishability monitor, deliberate-practice loop, metrics-driven review, emotion-as-information journaling, well-being budget, rule-retirement protocol, adaptation-debt tracker, identity-flexibility practice, checklist process build, flowchartable routines, performance-management cadence, idea-generation factory, research-to-execution pipeline)

## Book 38 - bellafiore_ogt: One Good Trade (Mike Bellafiore) - LEARNED 2026-12-09
- source sha256 709fde666fdd... · pages 370 pdf (Wiley 2010; cite pdf pages) · distilled entries 423 · figure notes 8 (Figs 2.1, 4.1-4.7 verified vs renders) · needs_ocr 0
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 27 summaries (12 corrections)
- artifacts: docs/research/learned/bellafiore_ogt.md · _chunks/bellafiore_ogt/ · audits/bellafiore_ogt.md · synthesis/bellafiore_ogt.md
- book thesis: every trade judged by soundness start-to-finish (prepared/planned/patient/disciplined/communicated/replayed — seven fundamentals), never by P&L; edge = Stocks In Play selection + tape-reading-before-charts + disciplined risk; prop-firm culture of review cadence builds the trader.
- doctrine targets: pre-trade checklist + review cadence → G2 setup-quality scoring inputs + pre-trade discipline gate (gate-engine); reporting rules → journal.
- playbook candidates (14, candidate status): OGT-seven-fundamentals-check OGT-sip-selection-gate OGT-two-second-plan-test OGT-tape-confirm-entry OGT-1x5-setup-gate OGT-fade-competence-gate OGT-if-then-approval OGT-max-intraday-loss OGT-tier-ladder OGT-time-of-day-sizing OGT-no-double-down OGT-stopped-out-slump-protocol OGT-prebell-ideas-sheet OGT-review-cadence-journal

## Book 39 - bellafiore_playbook: The PlayBook (Mike Bellafiore) - LEARNED 2026-12-09
- source sha256 33e6c9894ad1... · pages 484 pdf (printed ≈ pdf) · distilled entries 757 · figure notes 20 (chart/slide pages rendered @150dpi) · needs_ocr 0
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 26 summaries (26 page re-anchors; unverified recalls flagged, not invented; no formal A/B/C rubric in book — actual: A+ setups → 30% intraday-stop sizing, 1-10 level scores, Radar ≥6)
- artifacts: docs/research/learned/bellafiore_playbook.md · _chunks/bellafiore_playbook/ · audits/bellafiore_playbook.md · synthesis/bellafiore_playbook.md
- book thesis: discretionary edge is built like athletic skill — archive, template (Big Picture/Intraday Fundamentals/TA/Tape/Intuition/Strategy/Management/Review), coach-edit nightly, review relentlessly until plays become instinct; process graded, not P&L.
- doctrine targets: G2 setup-quality scoring (PB-setup-grading-ABC) + pre-trade discipline gate + review cadence (daily/weekly/monthly) → gate-engine/journal.
- playbook candidates (15, candidate status): PB-playbook-archive-loop PB-five-checks-confluence PB-setup-grading-ABC PB-stock-in-play-catalysts PB-level-score-7of10 PB-fomo-veto PB-30pct-rule-sizing PB-tier-ladder-profit-gated PB-giveback-rule PB-reasons2sell-exit-list PB-daily-review-rubric PB-review-cadence-dwm PB-pippen-path-graduation PB-facts-not-vilification-journal PB-setup-ladder-no-made-up-plays

## Book 40 - taleb_fooled: Fooled by Randomness (Nassim Nicholas Taleb) - LEARNED 2026-12-09
- source sha256 fcbd09f0d062... · pages 111 pdf (2-up scan, full OCR; book-page cites from running heads) · distilled entries 283 · figure notes 0 · needs_ocr 111 (scan)
- coverage 100% page accounting (chunks: 2); recall audit drift=0 over 30 summaries (2 corrections)
- artifacts: docs/research/learned/taleb_fooled.md · _chunks/taleb_fooled/ · audits/taleb_fooled.md · synthesis/taleb_fooled.md
- book thesis: every track record is one visible sample path among invisible alternative histories — judge decisions by the cost of the alternative, never outcomes; survivorship + data-snooping manufacture fake skill; skewness (not frequency) is the risk lens; stop judging managers, start judging decision processes; tail events dominate.
- doctrine targets: anti-overfit doctrine reinforcement (survivorship/narrative/ludic fallacies) + tail guards (premium-tail kill-switch, calm-waters guard, ruin cap) + sizing caps (never full Kelly) → gate-engine/risk-manager/journal.
- playbook candidates (13, candidate status): FB-cohort-track-record-screen FB-max-distribution-debias FB-snoop-variant-log FB-refute-never-confirm FB-adverse-selection-screen FB-ludic-regime-check FB-skewness-expectation-rule FB-calm-waters-guard FB-ruin-cap-supremacy FB-premium-tail-kill-switch FB-pascal-wager-stops FB-noise-signal-reporting FB-alternative-histories-log

## Book 41 - taleb_blackswan: The Black Swan (Nassim Nicholas Taleb) - LEARNED 2026-12-09
- source sha256 deb0e9c26662... · pages 614 pdf (INDONESIAN EDITION — distilled to English; book ≈ pdf − 38; translation-risk flags 118; full OCR) · distilled entries 727 · figure notes 6 + 1 plate (Fig 1 turkey b.53-54, Figs 11-12 b.348-349, Fig 14 S&P-500-minus-top-10 b.367 VERIFIED vs render, Figs 15-16 power-law tails b.528) · needs_ocr 614 (scan)
- coverage 100% page accounting (chunks: 4); recall audit drift=0 over 31 summaries (1 correction); edition quirk: 9-chapter Postscript essay present, no glossary/index in range
- artifacts: docs/research/learned/taleb_blackswan.md · _chunks/taleb_blackswan/ · audits/taleb_blackswan.md · synthesis/taleb_blackswan.md
- book thesis: Mediocristan vs Extremistan — where one observation dominates, Gaussian tools fail and Black Swans (rare, extreme, retrospectively-explained) concentrate; human toolkit is wrong (round-trip fallacy, narrative fallacy, silent evidence, ludic fallacy, induction/turkey problem); answer = skepticism + robustness/barbell structure + tail guards, not prediction.
- doctrine targets: anti-overfit doctrine reinforcement + tail guards (casino circuit-breaker, bleed DD-ladder, vol-decline alarm, gap/news breakers) + sizing caps (never full Kelly; barbell structure) → gate-engine/risk-manager/journal.
- playbook candidates (15, candidate status): BS-regime-classify BS-error-band-forecast BS-tetlock-record BS-narrative-flag BS-silent-evidence-screen BS-falsify-log BS-ludic-probability-gate BS-casino-circuit-breaker BS-bleed-dd-ladder BS-never-full-kelly BS-barbell-structure BS-vol-decline-alarm BS-ten-duplication-test BS-tail-metric-blacklist BS-record-length-screen

# - Batch 7 anchors (appended 2026-12-10) -

## Book 42 - bailey_pseudo_math: Pseudo-Mathematics and Financial Charlatanism (Bailey, Borwein, Lopez de Prado & Zhu; SSRN author version 7 Oct 2013) - LEARNED 2026-12-10
- source sha256 77d6ceade397... · pages 32 pdf (agent-fetched: portfolioconstructionforum.edu.au mirror of the author PDF; ssrn abstract 2308659; ams.org canonical 403'd, davidhbailey.com lists HTML only) · distilled entries 79 · figure notes 8 (Fig 3 p.25 VERIFIED vs render) · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 22 summaries (0 corrections); skipped: pp.31-32 references only
- artifacts: docs/research/learned/bailey_pseudo_math.md · _chunks/bailey_pseudo_math/ · audits/bailey_pseudo_math.md · synthesis/bailey_pseudo_math.md
- book thesis: a backtest is the winner of an unreported tournament — selecting best-of-N on IS data guarantees expected-max Sharpe inflation (Prop 1, γ≈0.5772; N=10 ⇒ 1.57), MinBTL sets the length floor (Theorem 1; 45 configs need ≥5y at SR 1), and when returns have memory IS optimization actively maximizes OOS loss (re-centering + AR(1) proofs); not reporting trials is fraud by random screening.
- doctrine targets: anti-overfit gates (trial-count disclosure, MinBTL screen, expected-max floor) + seasonal rules suspect-by-default + full-disclosure reporting → gate-engine/backtest-engine/risk-manager/journal/onboarding.
- playbook candidates (9, candidate status): BPM-TRIAL-LOG BPM-EVALMAX-FLOOR BPM-MINBTL BPM-SEASONAL-FLAG BPM-MEMORY-OOS BPM-FILTER-BUDGET BPM-DISCLOSURE BPM-CHARLATAN-LEXICON BPM-PSR-INSUFFICIENT

## Batch 7 verification records (fetch-only batch; duplicates NOT re-learned per contract §0)
- VERIFIED already-learned 2026-12-10 (learned-file sha256_12 byte-matched vs state.json): wyckoff_sitr = Book 12 (484699efa83a, 204pp, archive.org PD) · bailey_pbo_main = Book 19 (46ef5542e844, 34pp, davidhbailey.com/dhbpapers/backtest-prob.pdf, source still live HTTP 206) · thorp_kelly = Book 28 (923bb15a486e, 44pp, Handbook of A&LM ch.9 owner-verified in B4; edwardothorp.com unreachable this session)
- MISSING 2026-12-10 (never counted as learned; verbatim errors in task.md Broke + inbox/fetch_ledger_b7.json): grimes_aasta (owner unit was a 321B README stub; free PDF unobtainable — adamgrimes.com dead, adamhgrimes.com has no free-book offer, wayback/archive.org 429/000; pirate mirrors refused) · ICT mentorship transcripts (2016/2017/2022 playlists enumerated on official channel @InnerCircleTrader; YouTube blocks datacenter IP — IpBlocked/RequestBlocked/bot-check; transcript mirrors Cloudflare-walled) · Wyckoff course (no public-domain source — carry-over from B2; SMI course is copyrighted; wyckoffanalytics.com Cloudflare)
- owner notes (batch7_2.zip): not uploaded (optional unit absent)

# Learned4BookBeforeBackTest.md COMPLETE — 7 batches, 42 anchors.
- B1 7 · B2 5 · B3 12 · B4 5 · B5 6 · B6 6 · B7 1 new + 3 verified duplicates + 3 MISSING (documented above; MISSING never counted as learned)
- cumulative distilled entries ~16,000+; playbook candidates 398 cumulative (389 through B6 + 9 in B7)
- backtest gate status: per owner B7 message, Phase 2B (validation) awaits owner confirmation; per contract §6 the three MISSING items remain uncovered until re-supplied or waived by owner
