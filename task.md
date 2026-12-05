# task.md — living build checklist (§T1)

Owner: Dani-Devlop · Repo: Dani-Devlop/Auto_Trade_Skill · Skill name: chart-surgeon
Every task of the build plan (§19). Checkboxes updated as work completes (§T6);
percent/bar for Telegram reports derive from this file (§T5).

## P0 — skeleton, secrets, reporting, config
- [x] P0.1 Repo layout (§2), .gitignore incl. .env/.env.*/trader/secrets*, local .env from CONFIG (chmod 600, never tracked)
- [x] P0.2 Secret scanner (scripts/secret_scan.py) + pre-commit hook + unit test asserting no secret patterns in tracked files
- [x] P0.3 task.md committed first + "build started" Telegram report (§T1/T3)
- [x] P0.4 alerts/reporter.py — §T2 direct Bot API sends, §T4/T5 exact format, S8 scrubbing, T8 retry-once
- [x] P0.5 config.example.json + trader/config.json defaults + onboarding questionnaire (§3, 17 items)

## P1 — analysis core
- [x] P1.1 market-regime module (trend/bias/range classification, ATR, EMA stack) + tests
- [x] P1.2 chart-surgery module (W1→M1 top-down: bias, zones, FVG/OB/liquidity, trigger, invalidation) + tests

## P2 — decision core
- [x] P2.1 strategy-library (PA core + SMC/ICT evidence, independent strategy votes, consensus) + tests
- [x] P2.2 gate-engine: G1–G11 + G12 (external), hard blocks non-overridable, PASS/WAIT/BLOCK with per-gate reasons + tests

## P3 — validation
- [x] P3.1 backtest-engine: event-driven, full cost model, walk-forward, Monte Carlo, anti-overfit battery, per-rule report card + synthetic known-answer test
- [x] P3.2 learning pipeline: rule candidate extraction → backtest → promote/retire; seed sources (books/YouTube/sites); free-data adapters + tests

## P4 — capital protection
- [x] P4.1 risk-manager: per-trade cap, daily 3 / weekly 7 limits, pause after 3 consecutive losses, cooldown policy, correlation/exposure caps, effective leverage cap, DD de-risk ladder, kill-switch + tests
- [x] P4.2 money-manager: cost-adjusted EV ranking, layered entries (best symbol 2–3 layers, min 2 when capital allows), half-Kelly × fixed-fractional sizing, tiny-account feasibility + tests

## P5 — execution & memory
- [x] P5.1 paper broker (default): bracket orders per layer, hedging + netting accounting, partial fills, rejections, margin checks + tests
- [x] P5.2 MT5 bridge (MetaTrader5 lib, mocked tests, hedging+netting, credentials from .env only) + crypto exchange adapter stub with funding gate + tests
- [x] P5.3 journal: every candidate incl. WAIT/BLOCK with gate scores, trades with MFE/MAE, weekly review, drift detection, rule retirement, monthly adherence + tests

## P6 — operations, docs, publish
- [x] P6.1 scheduler: 24/7 loop, AUTO session selection, economic-calendar awareness, price/zone alerts, graceful error pause + tests
- [x] P6.2 signal-ingest: Telegram/YouTube/Instagram/X/web parsers, 20–100 source registry, dedupe, candidates-only into gate engine incl. G12 + tests
- [x] P6.3 docs: gates.md, money.md, curriculum.md, promotion.md, decisions.md; README (examples A–C, architecture, disclaimers); LICENSE (MIT); deploy.yml (Pages)
- [x] P6.4 worked examples A ($5 account), B ($3000 MT5 demo), C (crypto turbo refusal) reproduce exactly in offline tests
- [x] P6.5 demo run emits PASS / WAIT / BLOCK decisions with full gate reasoning
- [x] P6.6 publish: repo under Dani-Devlop/Auto_Trade_Skill, commit author verified via API, Pages deployed via Actions
- [x] P6.7 final Telegram report: repo URL, author.login verification, Pages/workflow status, errors verbatim (scrubbed)

---

# ADDENDUM R — execute research & learning (R1–R11)

- [ ] R0.1 Extend task.md with R1–R11 (this section); record AD-013 correction in docs/decisions.md (build≠execution)
- [ ] R0.2 Send §T-format Telegram report announcing research execution start
- [ ] R1.1 Fetch + extract teachable RULES from BabyPips School, Quantpedia, CME Group Education, TradingwithRayner, SMB blog, TradingView public script descriptions (hypotheses only)
- [ ] R1.2 YouTube transcripts of seed channels; on blocker record verbatim in task.md "Broke" and use channel written articles
- [ ] R1.3 Books: published concepts with citations (Elder triple-screen + 2%/6%; Murphy MA/ADX filters; Brooks pullback/breakout; Douglas discipline; ICT sweep/FVG/OB) — no pirated text
- [ ] R1.4 Output docs/research/curriculum_extractions.md (source URL, fetch date, extracted rule ids)
- [ ] R2.1 learning/rules_registry.json — id, citation, hypothesis, parameters, universe, TF, status=candidate, card path, run ids
- [ ] R3.1 Forex/XAU daily: Stooq CSV; intraday FX/XAU: Yahoo chart endpoints; histdata.com + Dukascopy attempts with verbatim failures; crypto: Binance public klines (phase-2 set)
- [ ] R3.2 Raw data in gitignored data/raw/; commit data/manifest.json (source, range, symbol, sha256 per file)
- [ ] R4.1 Per-candidate-rule event-driven backtests on real data, MetaQuotes-Demo costs, ≥200 occurrences, walk-forward + anti-overfit battery (§10)
- [ ] R4.2 docs/research/cards/<id>.md + .json (win rate, PF, expectancy, max DD, Sharpe-like, cost sensitivity, sub-period stability, run id, artifacts); registry status updates with reasons
- [ ] R5.1 Checkpointed resume-safe batches: replays across symbols/TFs/rules + Monte Carlo paths until total simulated trades ≥ 1,000,000
- [ ] R5.2 docs/research/battery.md: totals, per-regime/per-symbol breakdown, cost sensitivity, overfit diagnostics, run ids + sha256 manifest
- [ ] R6.1 Promote ≥6 strategies passing the §10 bar; retire the rest with reasons; registry statuses cite run artifacts
- [ ] R6.2 Wire strategy-library + gate-engine G9 consensus to PROMOTED set only; docs/research/consensus.md
- [ ] R6.3 README "Validated strategies" table (id, source, win rate, PF, DD, sample size, card link)
- [ ] R7.1 Paper campaign ≥150 trades across ≥2 market regimes: promoted set + full gate engine + risk/money managers (replay-driven; live mode stays OFF)
- [ ] R7.2 Commit journal exports + weekly digest + docs/research/paper_campaign.md (metrics vs §15 bar)
- [ ] R8.1 G12 source-scoring harness unit tests on synthetic source histories
- [ ] R9.1 §T reports: per R-phase, every 2h active work, on failures, final research report
- [ ] R9.2 task.md checkboxes updated; per-phase commits with §G identity; push after secret-scan passes
- [ ] R10.1 Honesty audit: every claimed number traces to a saved run artifact (path + run id + sha256); blockers verbatim (scrubbed) in task.md "Broke"
- [ ] R11.1 Acceptance: docs/research/ complete (curriculum_extractions.md, cards/, battery.md, consensus.md, paper_campaign.md); registry consistent; README table; tests green; secret scan clean; pushed as Dani-Devlop; final Telegram report

## Broke (verbatim blockers, secret-scrubbed)

(append below)
