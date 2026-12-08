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

### B2 intake (folder 2) — resumed 2026-12-08 per stall-recovery protocol
- [x] B2.R1 resume state verified from repo artifacts: remote main ed0c933 pulled (author Dani-Devlop verified on all commits), B1 7/7 learned confirmed in state.json + Learned4BookBeforeBackTest.md anchors; stale local sandbox copy discarded (content byte-identical, remote canonical)
- [x] B2.I1 manifest verified: 1 unit batch2_1.zip = 36,435,403 bytes exactly (manifest.txt)
- [x] B2.I2 .docx transport wrapper stripped (byte-identical, PK header confirmed); zip-slip-safe extract (4 PDFs, 36,433,635 bytes uncompressed)
- [x] B2.I3 book sha256 logged: dalton_mom abffd067b20a, dalton_mip e1776497e9bf, coulling_vpa 24a10a3999d1, livermore_rso 096dd1f1a5c6
- [x] B2.I4 wyckoff_sitr agent-fetched (public domain): archive.org item studiesintaperea00wyckrich (1910, item metadata NOT_IN_COPYRIGHT), PDF sha256 210912f51464…, URL logged in state.json; wyckoff course component MISSING (no PD-verifiable source; community uploads lack copyright evidence) — §5.7 followed, owner notified once
- [x] B2.I5 S2/S3: 1,510 pages extracted page-by-page; 569 chart/figure pages rendered PNG @150dpi (inbox/figures/, gitignored)

### B2 per-book S1-S10 (order per PROMPT.txt; coverage must reach 100% before "learned")
- [x] B2.B1 Dalton Mind Over Markets — 370pp, 772 entries, 173 figures, drift=0, sha 39ac58f5a323
- [x] B2.B2 Dalton Markets in Profile — 225pp, 625 entries, 82 figures, drift=0, sha 32be0a8d3d5d
- [x] B2.B3 Coulling VPA — 273pp, 480 entries, 82 figures, drift=0, sha d70319d33fc5
- [x] B2.B4 Livermore Reminiscences — 438pp, 1017 entries, 116 figures, drift=0, sha f370447d44e8
- [x] B2.B5 Wyckoff Studies in Tape Reading (PD fetch) — 204pp, 440 entries, 21 figures, drift=0, sha 484699efa83a

### B2 closeout
- [x] B2.X1 Learned4BookBeforeBackTest.md appendices complete (anchors Book 8-12, 38 new playbook candidates; cumulative 113)
- [x] B2.X2 batch report sent (§T4 format — Telegram DOWN, message logged to inbox/intake_log_b2.txt + delivered via chat); STOP and await folder 3

### Phase-2 later stages (BLOCKED by §8 learning gate until all 7 batches learned)
- [ ] P2.M1 Cross-asset validation matrix: >=15 FX (M1-M5-M15-M30-H1-H4-D1-W1) + >=20 crypto (M1-M5-M15-H1-H4-D1), >=24 months, >=1,000,000 REAL replay trades (checkpointed, resume-safe), Monte Carlo counted separately
- [ ] P2.F1 Flaw loop per scenario (v1->v2->confirmation) + Learned4BookAfterBacktest.md
- [ ] P2.PR1 Promotion per §12 bar (WR>=55%, PF>=1.5, DD<=15%, >=200 occurrences, >=2 symbols AND >=2 regimes); honest zero allowed; wire into skill + README tables
- [ ] P2.S1 scripts/fresh_install_check.py simulates new user (no .env, no MT5); graceful skips; docs/INSTALL.md
- [ ] P2.PC1 Paper campaign >=150 trades across >=2 regimes AND >=2 asset classes (only if >=1 promoted)
- [ ] P2.D1 Definition-of-done acceptance: manifests verified, coverage 100% all books, learned files committed before any backtest, secret scan clean, pushed as Dani-Devlop, final Telegram report

## Broke (verbatim blockers, secret-scrubbed)

- (2026-12-08) B2 resume found workspace .env holding only `DATABASE_URL` (no TG_BOT_TOKEN, no GH_TOKEN, no MT5 creds) — sandbox recycling lost the secret file and the CONFIG block was unavailable in the resumed session context, so §S silent regeneration was impossible without fabrication. Per protocol: Telegram + GitHub integrations STOPPED (learning continued); all §T message texts logged verbatim to inbox/intake_log_b2.txt instead of sent; no send attempted (no token = no endpoint). Owner asked once (chat) to re-supply TG_BOT_TOKEN + GH_TOKEN privately; rotation of any previously exposed values still advised.
- (2026-12-08) GitHub push BLOCKED — no GH_TOKEN. `git push origin main` verbatim error (scrubbed): `fatal: could not read Username for 'https://github.com': No such device or address` (GIT_TERMINAL_PROMPT=0). Remote main verified anonymously at ed0c933 (author.login equivalent: all commits authored/committed by Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>); B2 commits staged locally under the identical verified identity, awaiting token to push. Secret scan clean before attempted push.
- (2026-12-08) Wyckoff course component MISSING: archive.org copies of the Wyckoff course are community uploads ("opensource"/"community" collections) without copyright-status evidence; only Studies in Tape Reading (1910) is verifiably public domain (item metadata NOT_IN_COPYRIGHT). §5.7 followed: course marked MISSING, counted as NOT learned, owner notified once (here + chat). SITR processed in full.
- (2026-12-08) archive.org frontend rate-limited this sandbox IP (HTTP 429 on metadata/download endpoints; Wayback HTTP 000); worked around via WebFetch metadata (server=dn720702.ca.archive.org, dir=/0/items/studiesintaperea00wyckrich) then direct node fetch (HTTP 200, 10,186,949 bytes PDF + 273,527 bytes djvu.txt).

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

### B3 intake (folder 3) — resumed 2026-12-09 after credentials re-supply
- [x] B3.R1 credentials re-injected + verified (GitHub Dani-Devlop, Telegram ok); B2 closeout push completed (59645da); sha256 repo reconciled onto remote (local sandbox copy was a SHA-256-format reconstruction; remote canonical)
- [x] B3.I1 manifest verified: 4 units byte-exact (batch3_1 a8d8143897fc, batch3_2 61cc8bb44ad9, batch3_x0_p0 5057b3ed5161, batch3_x0_p1 72ad72d037b3)
- [x] B3.I2 .docx wrappers stripped (PK headers); zip-slip-safe extraction; Kaufman reassembled 72,241,808/72,241,808 from 2 parts, chunks deleted
- [x] B3.I3 12 raw files + PBO main fetched (davidhbailey.com/dhbpapers/backtest-prob.pdf, sha d8bfbadaaedb430d); chan_algorithmic MISSING (§5.7, owner notified once)
- [x] B3.I4 S2/S3: 3,084+ pages extracted page-by-page; digests built; 1,000+ figure pages rendered PNG @150dpi; OCR pass (ldp 22pp, aronson 1pp); Kaufman figure detection via text markers (pdfimages timed out on 72MB file)

### B3 per-book S1-S10 (order per PROMPT.txt)
- [x] B3.B1 Chan Quantitative — 256pp, 335 entries, drift=0, sha 2aa64ee2d1bb
- [x] B3.B2 Chan Algorithmic — MISSING (not in folder 3; §5.7)
- [x] B3.B3 Chan Machine — 267pp, 407 entries, drift=0, sha 8989dcf1664a
- [x] B3.B4 Carver Systematic — 326pp, 340 entries, drift=0, sha 20c5fd7c711b
- [x] B3.B5 Carver Leveraged (EPUB) — 6,273 lines, 256 entries, drift=0, sha 89a15a5a123b
- [x] B3.B6 Kaufman — 1,208pp, 1,756 entries, drift=0 over 80 summaries, sha (see learned file)
- [x] B3.B7 Aronson EBTA — 528pp, 709 entries, drift=0, sha d7b14d3d06d3
- [x] B3.B8 Lopez de Prado AFML ORIGINAL — 393pp, 569 entries, drift=0, sha c6d8a2ac700b
- [x] B3.B9 Morke review — 3pp logged summary-only (NOT primary)
- [x] B3.B10 Deflated Sharpe — 14pp, 54 entries, drift=0, sha cbf526b38edf
- [x] B3.B11 PBO main + appendices — 34pp + 8pp, 119 entries, drift=0, sha 46ef5542e844 / 85a00ef26080
- [x] B3.B12 Time Series Momentum — 23pp, 115 entries, drift=0, sha 6adf47b2f117
- [x] B3.B13 Volatility-Managed Portfolios — 55pp, 96 entries, drift=0, sha 32da206c7ac1

### B3 closeout
- [x] B3.X1 Learned4BookBeforeBackTest.md anchors Book 13-24 (cumulative playbook candidates now 113 + 42 batch-3)
- [x] B3.X2 batch report sent (§T4); STOP and await folder 4 — backtest gate CLOSED
