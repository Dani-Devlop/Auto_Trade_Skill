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

## Book 30 - harris_trading_exchanges: Trading and Exchanges: Market Microstructure for Practitioners (Larry Harris) - LEARNED 2026-12-10
- source sha256 f222769f84db... · pages 657 pdf (book ~ pdf-13) (590 actionable, skipped listed in learned file) · distilled entries 1366 · figure notes 96 · needs_ocr 12
- coverage 100% page accounting (chunks: 6); recall audit drift=0 over 30 summaries (3 corrections)
- artifacts: docs/research/learned/harris_trading_exchanges.md · _chunks/harris_trading_exchanges/ · audits/harris_trading_exchanges.md · synthesis/harris_trading_exchanges.md
- book thesis: trading is a search problem whose frictions set the cost line — dealer spreads = order-processing + inventory + adverse selection (toxicity floor A−B=2PE); order types are liquidity supply/demand choices (market walks the book, limits earn free-option risk); precedence + pricing rules + call-vs-continuous structure allocate surplus; comparative advantage is the only legitimate profit claim and skill-vs-luck tests are underpowered (2% skill needs 10y for 23% power); bubbles/crashes are liquidity events (portfolio insurance ≈10M shares per 1% drop, 1987); circuit breakers redistribute volatility.
- playbook candidates (16, candidate status): TE-spread-floor TE-adv-cap TE-urgency-class TE-impact-ladder TE-roundtrip-cost TE-vol-spread-gate TE-stop-disable-thin TE-iceberg-probe TE-tick-regime TE-book-walk-fills TE-auction-routing TE-stale-price-guard TE-toxicity-floor TE-roll-spread TE-tca-ledger TE-selection-benchmark

## Book 31 - lien_day_swing_currency: Day Trading and Swing Trading the Currency Market (Kathy Lien) - LEARNED 2026-12-10
- source sha256 ef81cef64b7e... · pages 292 pdf (book ~ pdf-14) (217 actionable, skipped listed in learned file) · distilled entries 466 · figure notes 42 · needs_ocr 8
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 24 summaries (2 corrections)
- artifacts: docs/research/learned/lien_day_swing_currency.md · _chunks/lien_day_swing_currency/ · audits/lien_day_swing_currency.md · synthesis/lien_day_swing_currency.md
- book thesis: FX profitability = structure + regime before signals — liquidity concentrates in London/8am-12pm EST overlap; macro models (BOP/PPP/IRP/monetary/real-rate) set bias; data moves are windowed and sized by release type (NFP 124/193 pips, 15-30min window); ADX/DBB/RR regime gates choose trend-join vs range-fade; every setup carries fixed pip arithmetic (DBB 65-pip stop +50/+195; double-zero fade 10-15 pips before figure; real deal GBPUSD 6-7 GMT; fader ADX<20 + 15-pip sweep); risk doctrine uniform: RR>=2:1, <=2% equity, breakeven at 1R, confluence stops never overridden.
- playbook candidates (16, candidate status): LK-DBB-TOPBOTTOM LK-DBB-NEWTREND LK-DBB-REGIME-FILTER LK-DZERO-FADE LK-REALDEAL LK-INSIDEDAY-BO LK-FADER LK-20DAY-BO LK-CHANNEL-BRK LK-PERFECT-ORDER LK-RR-CONTRA LK-VOL-REGIME LK-CARRY-REGIME LK-COMMODITY-LEAD LK-RATESPREAD-TREND LK-SESSION-RANGE

## Book 32 - laidi_intermarket: Currency Trading and Intermarket Analysis (Ashraf Laïdi) - LEARNED 2026-12-10
- source sha256 9ab2824c167c... · pages 305 pdf (book ~ pdf-24) (255 actionable, skipped listed in learned file) · distilled entries 523 · figure notes 95 · needs_ocr 11
- coverage 100% page accounting (chunks: 3); recall audit drift=0 over 24 summaries (1 correction)
- artifacts: docs/research/learned/laidi_intermarket.md · _chunks/laidi_intermarket/ · audits/laidi_intermarket.md · synthesis/laidi_intermarket.md
- book thesis: currencies price against gold (corr −0.84), oil, copper, equities and bonds; risk appetite gauges (VIX + junk spreads; 13 episodes, JPY/CHF up in 9, JPY amplified 16-20h EST) switch majors; the 10Y-2Y curve times the Fed (inversions lead recessions 12-18mo and USD weakness; spread peaks lead hikes 8-13mo and USDJPY bottoms 2-21mo); gold/oil −20-30% precedes recessions (ratio bottom = short-rate peak); carry earns the differential until one of five unwind triggers (leverage arithmetic: ±40% → −357%/+1837% on equity); dollar trends persist in multi-year runs (18/20 down-years in >=2-year runs); commodity supercycle 17-year clock.
- playbook candidates (14, candidate status): LA-gold-usdx-inverse LA-copper-aud LA-cad-oil LA-rank-rotation LA-fed-cuts-usd LA-vix-toggle LA-jpy-window LA-spread-confirm LA-carry-exit LA-curve-usd LA-goldoil-macro LA-metal-beta LA-oil-rank LA-gold-hedgebook

## Book 33 - menkhoff_currency_momentum: Currency Momentum Strategies (Menkhoff, Sarno, Schmeling & Schrimpf) - LEARNED 2026-12-10
- source sha256 dc204925f1ec... · pages 89 pdf (BIS WP 366, Dec 2011; printed ~ pdf-3) (81 actionable, references/divider skipped) · distilled entries 208 · figure notes 113 · needs_ocr 1
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 14 summaries (14 corrections)
- artifacts: docs/research/learned/menkhoff_currency_momentum.md · _chunks/menkhoff_currency_momentum/ · audits/menkhoff_currency_momentum.md · synthesis/menkhoff_currency_momentum.md
- book thesis: FX momentum is real, short-horizon and spot-driven — MOM(1,1) sextile 9.46% p.a. gross [t 5.31, SR 0.95], only h=1 survives, orthogonal to carry (combo quadrant 10.52%; crisis window +0.80%/mo vs carry −0.05%; skew +0.06 vs −0.69); unexplained by macro, FF3+UMD (alphas 8.73/8.02/5.16%) or MA-rule controls; costs absorb ~50% at full quoted spreads (3.92% net, >70%/mo turnover) but post-1992 net 7.27%; profits concentrate in high-IVOL (8.09 vs 3.97) and high-country-risk (8.72) halves and EM universes (developed-only net ≈0.79%) — limits to arbitrage explain persistence.
- playbook candidates (9, candidate status): CM-FX-MOM-1M CM-FX-MOM-6M CM-FX-MOM-12M CM-FX-MOM2 CM-FX-MOM-CARRY-COMBO CM-FX-IVOL-FILTER CM-FX-CRISK-FILTER CM-FX-AVOID-PEG-CLUSTERS CM-FX-UNIVERSE-SCOPE

## Book 34 - gao_intraday_momentum: Market Intraday Momentum (Gao, Han, Li & Zhou) - LEARNED 2026-12-10
- source sha256 c4dfaef5c274... · pages 57 pdf (journal 1:1) (51 actionable, title/references skipped) · distilled entries 149 · figure notes 43 · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 14 summaries (0 corrections)
- artifacts: docs/research/learned/gao_intraday_momentum.md · _chunks/gao_intraday_momentum/ · audits/gao_intraday_momentum.md · synthesis/gao_intraday_momentum.md
- book thesis: the first half-hour return predicts the last (SPY β 6.94 t 4.08, joint R² 2.6% with r12, ROS 1.4-2.0%); sign timing earns 6.67%/yr SR 1.08 vs 0.29 buy-and-hold; agreement filter lifts success to 77.05%; conditioning concentrates the edge (vol tercile R² 3.3 vs 0.6; FOMC-minutes R² 11.0%, 20.04%/yr; recessions 6.6; up mornings 4.5 vs 0.9); costs survivable (post-2005 breakeven IS 0.80-1.64%/yr); mechanism = rebalancing near the liquid close + late-informed traders; overnight close→open leg carries the signal; prior-day last half hour reverses — never chase the close.
- playbook candidates (12, candidate status): IM-close-trend IM-agree-filter IM-vol-gate IM-volume-gate IM-fomc-day IM-news-overlay IM-recession-tilt IM-overnight-leg IM-etf-basket IM-no-lag13 IM-down-morning-caution IM-cost-check

## Book 35 - menkhoff_taylor_obstinate: The Obstinate Passion of Foreign Exchange Professionals: Technical Analysis (Menkhoff & Taylor) - LEARNED 2026-12-10
- source sha256 f66fc2c189f5... · pages 37 pdf (JEL XLV Dec 2007, pp.936-972; pdf p.1 = journal p.936) (32 actionable, references skipped) · distilled entries 122 · figure notes 20 · needs_ocr 0
- coverage 100% page accounting (chunks: 1); recall audit drift=0 over 12 summaries (4 corrections)
- artifacts: docs/research/learned/menhoff_taylor_obstinate.md · _chunks/menhoff_taylor_obstinate/ · audits/menhoff_taylor_obstinate.md · synthesis/menhoff_taylor_obstinate.md
- book thesis: TA is the FX market's operating norm — ~90%+ of professionals use it, blended with fundamentals (exclusivity <=10%; TA weight 30-53% rising intraday); profitability survives realistic costs, carry and White reality-check snooping (Qi-Wu 1% on 7 USD rates; LeBaron >5%/yr concentrated near intervention) but is unstable over time (1970s MA profits vanished in the 1990s); best explanation is TA informing on nonfundamental influences — order clustering at big figures (Osler ~10k orders), psychology, self-fulfilling loops — strongest exactly where fundamentals are weakest (intraday); sober tail: IR 0.5 needs ~11 years for 5% significance.
- playbook candidates (8, candidate status): OP-horizon-weight OP-blend OP-cost-realism OP-vol-screen OP-patience-test OP-instability-watch OP-round-levels OP-intervention-regime

---
