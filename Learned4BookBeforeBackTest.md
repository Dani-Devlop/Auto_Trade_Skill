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
