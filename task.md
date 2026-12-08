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

- [x] R0.1 Extend task.md with R1–R11 (this section); record AD-013 correction in docs/decisions.md (build≠execution)
- [x] R0.2 Send §T-format Telegram report announcing research execution start
- [x] R1.1 Fetch + extract teachable RULES from BabyPips School, Quantpedia, CME Group Education, TradingwithRayner, SMB blog, TradingView public script descriptions (hypotheses only)
- [x] R1.2 YouTube transcripts of seed channels; on blocker record verbatim in task.md "Broke" and use channel written articles
- [x] R1.3 Books: published concepts with citations (Elder triple-screen + 2%/6%; Murphy MA/ADX filters; Brooks pullback/breakout; Douglas discipline; ICT sweep/FVG/OB) — no pirated text
- [x] R1.4 Output docs/research/curriculum_extractions.md (source URL, fetch date, extracted rule ids)
- [x] R2.1 learning/rules_registry.json — id, citation, hypothesis, parameters, universe, TF, status=candidate, card path, run ids
- [x] R3.1 Forex/XAU daily: Stooq CSV; intraday FX/XAU: Yahoo chart endpoints; histdata.com + Dukascopy attempts with verbatim failures; crypto: Binance public klines (phase-2 set)
- [x] R3.2 Raw data in gitignored data/raw/; commit data/manifest.json (source, range, symbol, sha256 per file)
- [x] R4.1 Per-candidate-rule event-driven backtests on real data, MetaQuotes-Demo costs, ≥200 occurrences, walk-forward + anti-overfit battery (§10)
- [x] R4.2 docs/research/cards/<id>.md + .json (win rate, PF, expectancy, max DD, Sharpe-like, cost sensitivity, sub-period stability, run id, artifacts); registry status updates with reasons
- [x] R5.1 Checkpointed resume-safe batches: replays across symbols/TFs/rules + Monte Carlo paths until total simulated trades ≥ 1,000,000
- [x] R5.2 docs/research/battery.md: totals, per-regime/per-symbol breakdown, cost sensitivity, overfit diagnostics, run ids + sha256 manifest
- [ ] R6.1 Promote ≥6 strategies passing the §10 bar; retire the rest with reasons; registry statuses cite run artifacts
- [x] R6.2 Wire strategy-library + gate-engine G9 consensus to PROMOTED set only; docs/research/consensus.md
- [x] R6.3 README "Validated strategies" table (id, source, win rate, PF, DD, sample size, card link)
- [ ] R7.1 Paper campaign ≥150 trades across ≥2 market regimes: promoted set + full gate engine + risk/money managers (replay-driven; live mode stays OFF)
- [x] R7.2 Commit journal exports + weekly digest + docs/research/paper_campaign.md (metrics vs §15 bar)
- [x] R8.1 G12 source-scoring harness unit tests on synthetic source histories
- [x] R9.1 §T reports: per R-phase, every 2h active work, on failures, final research report
- [x] R9.2 task.md checkboxes updated; per-phase commits with §G identity; push after secret-scan passes
- [x] R10.1 Honesty audit: every claimed number traces to a saved run artifact (path + run id + sha256); blockers verbatim (scrubbed) in task.md "Broke"
- [x] R11.1 Acceptance: docs/research/ complete (curriculum_extractions.md, cards/, battery.md, consensus.md, paper_campaign.md); registry consistent; README table; tests green; secret scan clean; pushed as Dani-Devlop; final Telegram report

## Phase 2 — deep learning from owner's books -> validation -> promotion (FINAL v5)

### F2 infrastructure
- [x] F2.0 .env persisted from owner CONFIG (chmod 600, gitignored); masked confirms only; MT5 creds read-only use
- [x] F2.1 .gitignore extended (inbox/raw/, inbox/unwrapped/, inbox/parts/, inbox/figures/, inbox/extracted/, inbox/distilled/, *.zip.docx wrappers); secret scanner + pre-commit reused
- [x] F2.2 §4 identity verified via API (login Dani-Devlop, id 214831379); local git user.name/email set; repo push permission confirmed

### B1 intake (folder 1)
- [x] B1.I1 manifest verified: 7 units, every byte size matches manifest (2).txt
- [x] B1.I2 .docx transport wrappers stripped (byte-identical copies); zip-slip-safe extraction
- [x] B1.I3 x0 -> Brooks Reversals reassembled from 2 parts (80,313,686 bytes = part.json total_bytes); x1 -> Brooks Trends reassembled from 2 parts (54,160,421 bytes)
- [x] B1.I4 7/7 book sha256 match book manifest.txt (Trends/Ranges/Reversals/Volman x2/YTC/Naked Forex)

### B1 per-book S1-S10 (order per PROMPT.txt; coverage must reach 100% before "learned")
- [x] B1.B1 Brooks Trends (Trading Price Action Trends) — 479pp, 1363 entries, drift=0, sha e2c14a9a4ca0
- [x] B1.B2 Brooks Ranges (Trading Price Action Trading Ranges) — 617pp, 1788 entries, drift=0, sha 3d0337c8513e
- [x] B1.B3 Brooks Reversals (Trading Price Action Reversals) — 578pp, 1752 entries, drift=0, sha 920b9dd7134c
- [x] B1.B4 Volman Understanding (Understanding Price Action, 5-min) — 438pp, 825 entries, drift=0, sha 89e191175b46
- [x] B1.B5 Volman Scalping (Forex Price Action Scalping) — 359pp, 776 entries, drift=0, sha 9381564af45d
- [x] B1.B6 Beggs YTC (YTC Price Action Trader, 6 volumes) — 624pp, 1185 entries, drift=0, sha 5dfebc88f9bd
- [x] B1.B7 Naked Forex (Nekritin & Peters) — 290pp, 473 entries, drift=0, sha aa04e19e8979

### B1 closeout
- [x] B1.X1 Learned4BookBeforeBackTest.md per-book appendices complete + committed (7 anchors, 75 playbook candidates total)
- [x] B1.X2 batch report sent (§T4); STOP and await folder 2 — batch-1 Telegram report delivered (200 OK), all work pushed under Dani-Devlop

### Phase-2 later stages (BLOCKED by §8 learning gate until all 7 batches learned)
- [ ] P2.M1 Cross-asset validation matrix: >=15 FX (M1-M5-M15-M30-H1-H4-D1-W1) + >=20 crypto (M1-M5-M15-H1-H4-D1), >=24 months, >=1,000,000 REAL replay trades (checkpointed, resume-safe), Monte Carlo counted separately
- [ ] P2.F1 Flaw loop per scenario (v1->v2->confirmation) + Learned4BookAfterBacktest.md
- [ ] P2.PR1 Promotion per §12 bar (WR>=55%, PF>=1.5, DD<=15%, >=200 occurrences, >=2 symbols AND >=2 regimes); honest zero allowed; wire into skill + README tables
- [ ] P2.S1 scripts/fresh_install_check.py simulates new user (no .env, no MT5); graceful skips; docs/INSTALL.md
- [ ] P2.PC1 Paper campaign >=150 trades across >=2 regimes AND >=2 asset classes (only if >=1 promoted)
- [ ] P2.D1 Definition-of-done acceptance: manifests verified, coverage 100% all books, learned files committed before any backtest, secret scan clean, pushed as Dani-Devlop, final Telegram report

## Broke (verbatim blockers, secret-scrubbed)

- (2026-12-07) Phase-1 secret incident found during Phase-2 intake: tests/test_mt5_bridge.py hardcoded the owner's MT5 demo password/investor password (values scrubbed here) as test fixtures in the public repo since phase-1 build; MT5 login number also present unmasked. Fixed in commit 44663af: fake fixtures, masking assertion aligned to fixture, scripts/secret_scan.py now scans literal TOKEN/PASSWORD/SECRET/KEY/INVESTOR values from .env so this class of leak fails pre-commit. Rotation of MT5 demo password advised at phase end per §2. Environment note: sandbox wiped workspace twice (extracted pages, distilled chunks, repo clone lost); recovery from upload/ + GitHub pushes; distillation restart honest in state.json.

- (2026-12-06) Yahoo Finance chart endpoints: `HTTP 429 Too Many Requests` on every call from this environment after the first successful probe (both query1 and query2 hosts; backoffs 15s/30s/45s/90s per call all 429). FX intraday (1h/15m) and FX daily OHLC unobtainable. Verbatim log: data/fetch_log.json. Fallback used: ECB reference closes (frankfurter.dev) for FX daily; Binance OHLC for crypto + PAXG gold proxy.
- (2026-12-06) stooq.com daily CSV: `HTTP 000` (connection failed, no response, 30s timeout) on eurusd/gbpusd/xauusd.
- (2026-12-06) datafeed.dukascopy.com tick .bi5: `HTTP 000` (connection failed) on EURUSD/GBPUSD 2024-06-03.
- (2026-12-06) histdata.com M1 download: page `HTTP 200` but form contains no `tk` token (flow requires JS/session) — verbatim: "page 200 but no tk token in form (flow requires JS/session)".
- (2026-12-06) YouTube transcript tooling: `GET youtube.com/api/timedtext?lang=en&v=ggnIGZiDoFY&fmt=vtt` -> HTTP 200, 0 bytes; watch page HTML (1,392,057 bytes) contains no `captionTracks`. Fallback per R1: channel written articles (Rayner/SMB) used instead.
- (2026-12-06) tradingview.com individual SMC script descriptions: hashed slugs unresolvable (listing pages/404 for /scripts/ictconcepts/, /scripts/ict-concepts/, /scripts/smart-money-concepts-8LCnFNKD/). SuperTrend description extracted successfully; ICT mechanics sourced from published ICT concepts with citations.
- (2026-12-06) cmegroup.com lesson pages: `HTTP 403` via direct fetch; course overview readable but contains no concrete rules (recorded; no candidate invented from it).
- (2026-12-06) R6 promotion quota NOT met: 0 of >=6 strategies promoted — every candidate failed the documented §10 bar on real data with honest fills (see AD-015 + docs/research/cards/). Recorded here per R10; not a tooling failure but a research finding.
- (2026-12-06) R7 §15 bar NOT met: dry-run campaign on the strongest retired rule produced 124 trades (gated; 316 ungated diagnostic), WR 37.1%, PF 0.78, DD 16.19% vs required >=150/55%/1.5/15%. No promoted set exists, so no promoted campaign was possible.
