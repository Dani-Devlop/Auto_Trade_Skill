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
