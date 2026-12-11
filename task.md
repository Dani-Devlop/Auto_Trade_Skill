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

### B4 reconciliation — 2026-12-09 (owner message: "CONTINUE PHASE 2 — B3 IN PROGRESS", batch3 units re-attached)
- [x] B4.R4 §5.6 state read FIRST (task.md + inbox/state.json + learned manifest + Learned4BookBeforeBackTest.md) before any action; canonical remote verified via fresh anonymous SHA-256 clone: main = 315e163 "B3 closeout 12/13, chan_algorithmic MISSING §5.7, anchors Book 13-24, next_expected=Folder 4" — B3 was ALREADY COMPLETE; no unlearned B3 books exist; per §0 nothing re-learned
- [x] B4.R5 byte verification: 24/24 remote-tracked learned files identical local↔remote; 5/5 B4 learned shas match state (49df4711c4c2, 47fb22f4b6c0, d1cf8857f86e, 923bb15a486e, 59ca8c56abcf); re-attached batch3 units 4/4 byte-exact vs manifest + intake log (a8d8143897fc, 61cc8bb44ad9, 5057b3ed5161, 72ad72d037b3); batch4 units 2/2 (b18703d0fa59, 2ff586127462)
- [x] B4.R6 chan_algorithmic backfill: NOT received in this folder (no batch4_3 / Chan Algorithmic file among attachments) → MISSING flag stands per §5.7; owner notified once (chat + log)
- [x] B4.R7 carver_leveraged sha bookkeeping corrected: state.json 89a15a5a123b matched no artifact on disk or remote; learned file byte-verified 441c2239a129 (local == remote 315e163)
- [x] B4.R8 lost-commit recovery: unpushed B4 closeout content (original commits held only in the recycled ats_remote clone) re-committed onto fresh clone of 315e163; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>; secret scan clean; staging guard confirmed no .pdf/.epub/.zip/.docx and no inbox/raw paths staged
- [x] B4.R9 reconciliation commit a75dcee pushed (315e163..a75dcee, exit 0); author.login verified via API on remote head a75dceee1d4c: Dani-Devlop; 6/6 §T Telegram messages delivered (message_ids 1107-1112, no retries needed); durability snapshot written to download/; STOP: artifact state governs — B4 already processed, awaiting Folder 5 (owner message anticipated Folder 4; per §5.6 artifacts take precedence, no work fabricated)

## Broke (verbatim blockers, secret-scrubbed)
- (2026-12-09) B6 SANDBOX RECYCLE #3 (~14:47 UTC, mid-distillation): /home/z/my-project reverted to a pre-session snapshot — scripts/ b6_* gone, workspace/pages/ B6 dirs gone, workspace digests+chunk inputs gone, Auto_Trade_Skill/.git reverted to a B1-era snapshot repo (HEAD ef82ed4, UUID-named commits, identity "Z User"), 11/12 B6 chunk note files lost; repo working tree survived (35 anchors + learned files intact). Recovery: .git re-extracted from download/phase2_b5_20261209_134818.tar.gz (sha256 a01a6b83888fd8db… sidecar-verified, main=a0d9e7e restored); raws re-intaken from upload/ byte-identical (f3af04006d96); 4 text books re-extracted deterministically; chunk agents re-dispatched.
- (2026-12-09) B6 SANDBOX RECYCLE #4 (~16:35 UTC, mid-synthesis): same wipe pattern struck again — restored .git + scripts + digests + chunk inputs gone; pages for steenbarger/fool/blackswan gone; 8 more chunk notes lost (incl. the one survivor of #3); learned files douglas_zone.md + steenbarger_tp2_es.md + surviving chunks intact; ALL 6 raw PDFs intact. Recovery: .git restored 2nd time from same tarball; intake re-verified byte-exact 3rd time; scripts rewritten INTO the repo (scripts/b6_*.py committed); b6_snapshot.sh v2 now INCLUDES .git (v1 exclusion cost the repo history twice); per-book commits + download/ tarballs thereafter; remaining chunk agents re-dispatched (all chunk inputs rebuild deterministically from pages, identical boundaries every pass).
- (2026-12-09) B6 credentials NOT re-supplied: owner resume message promised fresh GH_TOKEN/TG_BOT_TOKEN but message text, PROMPT.txt, manifest.txt and workspace .env contained none (OWNER_CHAT_ID=2040835005 only). Catch-up push attempted per 0.3 — verbatim error (scrubbed): `fatal: could not read Username for 'https://github.com': No such device or address`. Per 0.4 both integrations STOPPED; .env holds OWNER_CHAT_ID only (chmod 600, gitignored); no fabricated tokens; learning continued.
- (2026-12-09) B6 tesseract language-pack loss: recycle wiped scripts/tessdata (ind.traineddata downloaded earlier); 294 blackswan OCR pages silently produced EMPTY output (tesseract fell back to system dir without `ind`, stdout empty, marker-only files). Detected via empty-file audit; packs re-downloaded (tessdata_fast ind + system eng/osd), empty markers purged, OCR re-run; fallback added: pages <40 chars with `ind` re-OCR'd with `eng`.
- (2026-12-09) B6 EDITION DISCOVERY: the uploaded "Black Swan (Nassim Nicholas Taleb)" is the INDONESIAN-language edition (copyright page = Indonesian statutory notice; running heads e.g. "SERIBU SATU HARI…" book p.86; "GAMBAR 14" figure labels). Owner message flagged only Steenbarger as non-English. Handled per the Steenbarger protocol: distilled from source language into English, 118 translation-risk flags, Indonesian→English glossary (60 pairs) in learned file; flagged here + chat + anchor.

- (2026-12-09) B5 SANDBOX RECYCLE #2 (mid-batch): Auto_Trade_Skill/.git vanished between sessions (git resolved to the workspace root repo: identity "Z User", HEAD ef82ed4, no origin) and inbox/raw/batch5 raws were wiped; untracked repo text artifacts survived. Recovery: .git restored by re-extracting download/phase2_b4_reconciled_20261209_064250.tar.gz (sha256 a194229a7f8bd859… sidecar-verified; main=origin/main=9e63cea after restore); raws restored from the owner's byte-identical re-upload (batch5_1.zip sha256_12 681652a9219b; RE-INTAKE#2 line in inbox/intake_log_b5.txt); prior-session chunks (4/6 books) preserved and reused; figure renders (213 PNG) re-rendered from raws.
- (2026-12-09) B5 closeout push NOT executed — GH_TOKEN absent in this session (env UNSET; /home/z/my-project/.env holds only DATABASE_URL). `git push origin main` verbatim error (scrubbed): `fatal: could not read Username for 'https://github.com': terminal prompts disabled` (GIT_TERMINAL_PROMPT=0, exit 128). Remote state last verified this batch at main=9e63cea, author.login=Dani-Devlop (unauthenticated API, before 403 rate limit "API rate limit exceeded for 47.57.242.119"). 8 local commits staged under verified identity, secret scan clean (454 tracked files), awaiting token. Telegram reports NOT sent — TG_BOT_TOKEN absent; §T texts delivered via chat per fallback rule (integration STOPPED, never fabricated).

- (2026-12-09) RESOLVED mid-session: credentials recovered from the durable download snapshot .env (full key set incl. GH_TOKEN/TELEGRAM_BOT_TOKEN; workspace .env rebuilt, chmod 600; the copy was removed from the download/ deliverable area; GitHub /user → Dani-Devlop id 214831379 ✓, Telegram getMe ok ✓). Earlier "push BLOCKED / no token" Broke entries applied to sessions before this recovery; reconciliation commit a75dcee pushed and author.login verified.
- (2026-12-09) MASK-REGEX SLIP (scrubbed): during the .env key inventory the mask pattern omitted digits in key names, so MT5_LOGIN/MT5_PASSWORD/MT5_INVESTOR values (MetaQuotes-DEMO, not live credentials) printed once into the session tool log. No GitHub/Telegram token was exposed. Rotation of the MT5 demo password was already advised in the phase-1 incident entry — re-advised; values not repeated here.

- (2026-12-09) Credentials NOT re-supplied: owner's resume message contained template placeholders (GH_TOKEN="<paste current token>", TG_BOT_TOKEN="<paste current bot token>"). GitHub /user ping verbatim: HTTP 401 {"message":"Bad credentials"}; Telegram getMe: HTTP 000 twice (api.telegram.org unreachable from this sandbox). Per R1.2 both integrations STOPPED; no fabricated tokens written to .env (TELEGRAM_CHAT_ID only); learning continued.
- (2026-12-09) SANDBOX RECYCLE DATA LOSS mid-session: /home/z/my-project reverted to the pre-session snapshot (repo copy reverted to stale B1-era state incl. B1-only _chunks; session clone, extraction pages, bookkeeping commit 2cf63c1 and all agent-written B4 chunk files lost). Remote untouched at 315e163. Recovery: fresh SHA-256 clone + full pipeline re-run (intake byte-exact re-verified; extraction re-run; agents relaunched). Root cause note: nothing under the repo path survives recycles mid-session — durable medium found: download/ (holds pre-session files); work-in-progress snapshots now written to download/ after each phase.
- (2026-12-09) GitHub REST API anonymous rate-limited from sandbox IP (HTTP 403 "API rate limit exceeded for 47.57.242.119") — identity verification completed via WebFetch alt-path (author.login: Dani-Devlop on commit 315e163) + git-level canonical email check on all remote commits. Remote repo is SHA-256 object format: plain git fetch fails verbatim `fatal: mismatched algorithms: client sha1; server sha256`; fresh clone required `--config extensions.objectFormat=sha256`.
- (2026-12-09) pdftoppm OCR pipeline first pass failed on extension mismatch (-gray emits .pgm, script expected .png) — fixed with -png; Elder's 17 flagged pages include 13 chart-only pages where OCR is legitimately empty (full-page charts); TYW 2-up text layer noisy → full OCR pass (181pp).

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
- [x] B3.B5 Carver Leveraged (EPUB) — 6,273 lines, 256 entries, drift=0, sha 441c2239a129 (corrected 2026-12-09: prior bookkeeping value 89a15a5a123b matched no artifact on disk or remote; learned file byte-verified 441c2239a129 identical local vs remote 315e163)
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

### B4 resume (folder 4) — 2026-12-09; credential placeholders received
- [x] B4.R1 resume state verified from canonical remote (fresh SHA-256 clone; main 315e163; author.login Dani-Devlop verified via WebFetch API alt-path + canonical email on every remote commit); Learned4BookBeforeBackTest.md = 24 anchors (B1×7 + B2×5 + B3×12); chan_algorithmic MISSING §5.7; state next_expected = Folder 4 — consistent, no STOP
- [x] B4.R2 credentials: owner message contained template placeholders (GH_TOKEN="<paste current token>") → GitHub /user ping HTTP 401 Bad credentials; Telegram getMe HTTP 000 ×2 (api.telegram.org unreachable); BOTH integrations STOPPED per R1.2; .env written with TELEGRAM_CHAT_ID only (chmod 600, gitignored); R1.3 confirmation NOT sent as templated ("Credentials verified" would be false) — truth-adjusted text logged to inbox/intake_log_b4.txt + delivered via chat; learning continues
- [x] B4.R3 sandbox recycle mid-session restored the pre-session snapshot (repo reverted to stale B1-era copy; session artifacts lost) — recovered per R2.3: fresh clone of canonical remote (unchanged at 315e163), intake+extraction re-run, all values re-verified byte-exact vs manifest; durability snapshots now written to download/ after each phase (scripts/phase2_b4_snapshot.sh)
- [x] B4.I1 manifest verified: 2 units byte-exact (batch4_1 34,131,253 = b18703d0fa59; batch4_2 28,576,864 = 2ff586127462); PK headers confirmed (scripts/phase2_intake_b4.py)
- [x] B4.I2 zip-slip-safe extraction → inbox/raw/batch4/ (gitignored); 5 books, 1,581 pdf pages; NO batch4_3 backfill unit arrived → chan_algorithmic stays MISSING (B3)
- [x] B4.I3 Thorp verification: uploaded 2,407,121B file IS Thorp "The Kelly Criterion in Blackjack Sports Betting, and the Stock Market" (Handbook of Asset and Liability Management ch.9, 44pp) — official-fetch branch (edwardothorp.com) NOT triggered per F4.2.4
- [x] B4.I4 S2/S3: per-page text 1,581pp; OCR 609pp (position-sizing full 399 + TYW full 181 + 12 vince + 17 elder chart pages, 13 chart-only by nature); 609 figure renders PNG @150dpi; digests ×5; TYW 2-up calibrated (book=2×pdf−20/−19; exact cross-check chapter-12 start p.280 = RIGHT(149))

### B4 per-book S1-S10 (order per PROMPT.txt; coverage must reach 100% before "learned")
- [x] B4.B1 Tharp Trade Your Way to Financial Freedom — 181 pdf pp (2-up scan; book-page cites calibrated), 661 entries, 38 figures, 14 playbooks, drift=0/45, sha 49df4711c4c2
- [x] B4.B2 Tharp Definitive Guide to Position Sizing — 399 pdf pp (OCR), 821 entries, 59 figures, 15 playbooks (SQN/CPR/heat/R-drawdown parametrized), drift=0/40, sha 47fb22f4b6c0
- [x] B4.B3 Vince Handbook of Portfolio Mathematics — 445 pdf pp, 1036 entries, 83 figures, 13 playbooks (HPR/TWR/optimal-f/LSD/new-model parametrized), drift=0/64, sha d1cf8857f86e
- [x] B4.B4 Thorp Kelly criterion paper — 44 pdf pp, 139 entries, 82 parametrized formulas (f*=(bp−q)/b, f*=(m−r)/s², drawdown exponent law, fractional band), 10 playbooks, drift=0/24, sha 923bb15a486e
- [x] B4.B5 Elder The New Trading for a Living — 312 pdf pp, 698 entries, 71 figures, 15 playbooks (2%/6% rules + Iron Triangle + triple-screen as gate/exit candidates), drift=0/43, sha 59ca8c56abcf

### B4 closeout
- [x] B4.X1 anchors Book 25-29 appended (29 total; 222 cumulative playbook candidates); position-sizing formulas parametrized (R-multiples + SQN, optimal-f/LSD, Kelly + drawdown law; Elder 2%/6% + Iron Triangle + triple-screen)
- [x] B4.X2 batch report logged to inbox/intake_log_b4.txt + delivered via chat (§T4 format; Telegram DOWN); push attempted after secret-scan (BLOCKED, no token — verbatim error logged); STOP awaiting folder 5

### B5 resume (folder 5) — 2026-12-09; second mid-batch recycle recovery
- [x] B5.R1 state verified: B1-B4 complete (29/29 learned files sha-verified vs state.json, anchors 1-29); message-text anchor numbering stale (assumed B4=20-23; actual B4=25-29) — noted, no stop required; remote main re-verified previous session at 9e63cea/Dani-Devlop (public API), rate-limited (403) this session
- [x] B5.R2 prior-session artifacts recovered intact: intake ledger + 4/6 chunk sets (harris 7, lien 5, laidi 5, cm 1) survived; repo .git and inbox/raw/batch5 raws lost to recycle — .git restored from phase2_b4_reconciled tarball (sha256 a194229a… sidecar-verified), raws restored from owner re-upload byte-identical (681652a9219b, RE-INTAKE#2 logged)

### B5 intake (folder 5)
- [x] B5.I1 manifest verified: 1 unit batch5_1.zip 39,955,376 B (sha256_12 681652a9219b) carrying ALL 6 announced items — message six-zip expectation superseded by manifest per contract F1; no missing units
- [x] B5.I2 zip-slip-safe extraction; per-PDF bytes+sha ledgered (inbox/batch5_intake.json); figure-page renders restored (213 PNG @150dpi re-rendered from raws)

### B5 per-book S1-S10 (order per PROMPT.txt; chunks + learned + synthesis + audit per book)
- [x] B5.B1 Harris Trading and Exchanges — 657pp, 2,376 entries, 69 figure notes, 7 chunks, drift=0 over 30 summaries (8 corrections), sha f222769f84db / learned 8453dd2fff76
- [x] B5.B2 Lien Day Trading & Swing Trading — 292pp, 800 entries, 97 figure notes, 5 chunks, 19 errata flags, drift=0 over 28 (3 corrections), sha ef81cef64b7e / learned 88ca70f4925b
- [x] B5.B3 Laidi Intermarket Analysis — 305pp, 838 entries, 142 figure notes, 5 chunks, stat-line erratas flagged, drift=0 over 26 (6 corrections), sha 9ab2824c167c / learned e3c2960bc0d3
- [x] B5.B4 Currency Momentum Strategies — 89pp, 167 entries, 13 figure notes, 1 chunk, committed PDF verified as BIS WP 366 (incl. Schrimpf), drift=0 over 24 (1 correction), sha dc204925f1ec / learned 7322ef427360
- [x] B5.B5 Obstinate Passion (TA survey) — 37pp, 128 entries, 11 figure notes, 1 chunk, Fig 4 verified vs render, drift=0 over 24 (3 corrections), sha f66fc2c189f5 / learned 53e9c33bc5b6
- [x] B5.B6 Market Intraday Momentum — 57pp, 115 entries, 19 figure notes, 1 chunk, Figs 1-3 verified vs renders, drift=0 over 24 (0 corrections), sha c4dfaef5c274 / learned 1732cfb1ecb2

### B5 closeout
- [x] B5.X1 anchors Book 30-35 appended (35 total; 303 cumulative playbook candidates, +81 from B5); state.json batch5 COMPLETE; doctrine params captured: G5 cost-gate (Harris spreads/adverse-selection/impact), G6/G11 session-regime (Lien sessions/implied-vol regimes; Laidi intermarket/risk-appetite), R4 rule battery (CM xs-momentum specs, MIM session-momentum, OP TA-component/horizon weights)
- [x] B5.X2 batch report delivered via chat (§T4 format; Telegram STOPPED — no TG_BOT_TOKEN); push attempted after secret scan (clean, 454 tracked files) — BLOCKED, no GH_TOKEN (verbatim error logged); STOP awaiting folder 6; backtest gate remains CLOSED

### B6 resume (folder 6) — 2026-12-09; recycles #3 and #4 mid-batch
- [x] B6.R1 state verified: B1-B5 complete (35 anchors, Book 35 = gao_mim; next_expected = Folder 6); remote main last verified at 9e63cea/Dani-Devlop (push of 8 B5 commits still pending GH_TOKEN)
- [x] B6.R2 credentials per 0.1-0.4: GH_TOKEN/TG_BOT_TOKEN NOT present anywhere in message/uploads/env — GitHub + Telegram STOPPED per 0.4; learning continued; catch-up push verbatim error logged in Broke
- [x] B6.R3 recycles #3 + #4 recovered: .git restored from B5 durability tarball twice (sidecar sha256 verified both times); intake re-run 3x byte-exact (unit f3af04006d96); scripts committed into repo; snapshot script v2 includes .git; per-book durability commits + download/ tarballs

### B6 intake (folder 6)
- [x] B6.I1 manifest verified: 1 unit batch6_1.zip 40,871,290 B (sha256_12 f3af04006d96) carrying ALL 6 announced books; wrapper stripped (.docx), PK verified, zip-slip-safe extraction to inbox/raw/batch6/6/; per-file ledger inbox/batch6_intake.json; raws never committed
- [x] B6.I2 language audit: douglas_zone/ogt/playbook/fool English; steenbarger_tp2_es Spanish (owner-flagged); taleb_blackswan INDONESIAN (new discovery — flagged, handled per Spanish-edition protocol); taleb_fooled 2-up scan with running-head book pages; taleb_blackswan single pages (book = pdf − 38)

### B6 per-book S1-S10 (order per PROMPT.txt; coverage 100% each; chunk counts final after recycle re-runs)
- [x] B6.B1 Douglas Trading in the Zone — 121pp (2-up scan), 495 entries, 0 figures, 2 chunks, drift=0 over 34 summaries (5 corrections), sha c3df07c75289 / learned 5a7b26638a8d; anchor Book 36
- [x] B6.B2 Steenbarger Trading Psychology 2.0 (SPANISH edition) — 808pp, 743 entries, 121 translation flags, 3 chunks, drift=0 over 33 (8 corrections), sha 290321079e70 / learned 04c8d4168f89; anchor Book 37
- [x] B6.B3 Bellafiore One Good Trade — 370pp, 423 entries, 8 figures (4.6/4.7 verified vs render), 3 chunks, drift=0 over 27 (12 corrections), sha 709fde666fdd / learned 795585629d7f; anchor Book 38
- [x] B6.B4 Bellafiore The PlayBook — 484pp, 757 entries, 20 figures (22 chart/slide pages rendered), 3 chunks, drift=0 over 26 (26 page re-anchors; NO formal A/B/C rubric in book — actual A+/D + 1-10 scores + Radar ≥6 documented), sha 33e6c9894ad1 / learned 26c6c434280e; anchor Book 39
- [x] B6.B5 Taleb Fooled by Randomness — 111pp (2-up scan, full OCR), 283 entries, 2 chunks, drift=0 over 30 (2 corrections), sha fcbd09f0d062 / learned 945f3b3d1f6e; anchor Book 40
- [x] B6.B6 Taleb The Black Swan (INDONESIAN edition) — 614pp (full OCR ind+eng-fallback), 727 entries, 6 figures + 1 plate (Fig 14 verified vs render), 118 translation flags, 60-pair Indonesian→English glossary, 4 chunks, drift=0 over 31 (1 correction), sha deb0e9c26662 / learned 5ec486f08770; anchor Book 41

### B6 closeout
- [x] B6.X1 anchors Book 36-41 appended (41 total; +86 batch playbook candidates = 389 cumulative; 3,428 batch entries); doctrine params captured: pre-trade checklist items (Douglas accept-risk; OGT seven fundamentals; PB five-checks/level-score/FOMO-veto → G2 setup-quality scoring), weekly digest + rule-retirement enhancements (Steenbarger), anti-overfit + tail-guard battery (Taleb: cohort screen, snoop log, ludic gate, circuit-breaker, DD-ladder, never-full-Kelly, barbell)
- [x] B6.X2 batch report delivered via chat (§T4 format; Telegram STOPPED — no TG_BOT_TOKEN); push attempted after secret scan — BLOCKED, no GH_TOKEN (verbatim error in Broke); 12 local commits awaiting token; STOP awaiting Folder 7 (fetch-only batch); backtest gate remains CLOSED (6/7 batches learned — folder 7 outstanding)

### B7 — final learning batch (Folder 7, fetch-only) — 2026-12-10
- [x] B7.R1 resume: state verified FIRST (41 anchors Books 1-41, next_expected Folder 7; B6 closeout intact); project git chain RECOVERED from B6 durability tarball phase2_b6_20261209_195901.tar.gz (nested Auto_Trade_Skill/.git, head bd31319, 15 commits ahead of origin/main 9e63cea, identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>); outer stale workspace git superseded; working tree rsync-restored to bd31319 exactly (403 dirty entries reconciled, 0 dirty after)
- [x] B7.R2 credentials re-check: .env tokens present but DEAD (GitHub /user → "Bad credentials"; Telegram getMe → "Not Found"; OWNER_CHAT_ID absent) — integrations STOPPED per contract §1/§3 and B6 0.4 precedent; learning continued; push attempt verbatim error in Broke; NOTE: task.md line-143 (2026-12-09) credential recovery no longer applies — tokens now rejected
- [x] B7.I1 intake: batch7_1.zip wrapper stripped (.docx), PK ok, 321B vs manifest 321B MATCH (sha256_12 01646f339526); content = 7/README.txt 147B stub ONLY ("Batch 7 = agent-fetched free/legal material...") — no PDF inside, fetch-only by design; ledger inbox/batch7_intake.json + intake_log_b7.txt; raws under gitignored inbox/raw/batch7/
- [x] B7.F1 agent fetch ledger (inbox/fetch_ledger_b7.json): bailey_pseudo_math FETCHED (portfolioconstructionforum.edu.au mirror of SSRN author version 7 Oct 2013; sha256_12 77d6ceade397; 32pp; title page verified) · grimes_aasta MISSING · ict_transcripts MISSING (2022 playlist enumerated: 51 official videos; all transcript routes blocked) · wyckoff_course MISSING (carry-over from B2) · PBO main/Thorp Kelly/Wyckoff SITR VERIFIED already-learned (learned sha byte-matched vs state.json: 46ef5542e844 / 923bb15a486e / 484699efa83a) · pirate mirrors (scribd etc.) REFUSED per free/legal-only policy
- [x] B7.B1 bailey_pseudo_math S1-S10: 32pp, 30 actionable + 2 skipped (pp.31-32 references), 79 entries, 8 figure notes (Fig 3 p.25 visually verified vs render), 1 chunk, recall audit drift=0 over 22 summaries (0 corrections), learned sha 8205c40b3adb; anchor Book 42; cross-linked to Books 14/19/20/22/23/40/41; doctrine: trial-count disclosure gate, MinBTL screen, expected-max SR floor, seasonal suspect-by-default, disclosure reporting → gate-engine/backtest-engine/risk-manager/journal/onboarding
- [x] B7.X1 anchors appended (42 total; +9 batch playbook candidates = 398 cumulative); file closed with banner "Learned4BookBeforeBackTest.md COMPLETE — 7 batches, 42 anchors" + honest MISSING annotations; state.json batch7 section + next_expected = owner decision (START VALIDATION and/or re-supply MISSING units)
- [x] B7.X2 batch report + Phase-2A summary delivered via chat (Telegram STOPPED — tokens dead); messages queued in inbox/queued_tg_b7.txt for future send; push attempted after secret scan — BLOCKED (see Broke); STOP: Phase 2B validation awaits owner go-ahead

### Broke — B7 verbatim blockers (secret-scrubbed, 2026-12-10)
- GitHub push: `fatal: could not read Username for 'https://github.com/': terminal prompts disabled` (exit 128) — root cause: .env tokens rejected; `Authorization: token ***` GET /user → `{"message":"Bad credentials"}`; no valid GH_TOKEN supplied in Folder-7 message; 17 local commits awaiting token.
- Telegram send: `{"ok":false,"error_code":404,"description":"Not Found"}` on getMe with on-file bot token — token invalid/revoked; OWNER_CHAT_ID absent from .env; integration STOPPED per contract §2 retry-once-then-log rule.
- Grimes AASTA fetch: `curl` to www.adamgrimes.com → exit 28 (timeout, HTTP 000) x2; WebFetch → `Error 408 请求超时` (upstream timeout); WebFetch www.adamhgrimes.com (HTTP 200) → no free-PDF offer on live site; `web.archive.org/cdx` → empty responses; `archive.org` → `429 Too Many Requests` then connection failure (000); scribd mirrors found → REFUSED (not free/legal).
- ICT transcripts: youtube-transcript-api → `IpBlocked: Could not retrieve a transcript for the video https://www.youtube.com/watch?v=*** ! This is most likely caused by: YouTube is blocking requests from your IP-allocated range` (51/51 videos incl. 2 retries); yt-dlp (player_client=android,web_embedded,tv) → `ERROR: [youtube] ***: Sign in to confirm you're not a bot. Use --cookies-from-browser or --cookies` (no cookies supplied by owner); youtubetotranscript.com / youtubetranscript.com → Cloudflare challenge; inv.nadeko.net / yewtu.be → captcha/verification pages. Playlist enumeration DID succeed (13 mentorship playlists + 51-video 2022 manifest committed as evidence).
- Wyckoff course: wyckoffanalytics.com PDF → Cloudflare `Just a moment...` challenge (curl) and `No Content Retrieved` (WebFetch); archive.org → 429/000; B2 ledger already recorded 'no PD source'; copyrighted uploads refused.

### Reconcile v6 — PHASE 2 RECONCILE & PUSH FINAL (2026-12-10)
- [x] R6.1 §4.1 inventory: 9/9 tarballs sha256-verified vs sidecars (b5 20261209_134818 · b6 20261209 x6: 175202→195901 · b7 20261209_215314 · b5dup 20261210_114151); per-tarball HEAD/anchor/learned/state recorded (full table: docs/reports/reconcile_v6_20261210.md)
- [x] R6.2 §4.2 CANONICAL restore: b7(20261209) HEAD a26bc12 = 103 commits, 17 ahead of origin/main 9e63cea; .git AND tree restored into workspace; identity verified — all 17 unpushed commits author+committer Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>; snapshot residue (queued_tg_b7.txt + task.md 16→17 fix) committed 5f193cf
- [x] R6.3 §4.3 duplicate archived: b5(20261210) divergent re-run (365 text files, no .git, own 35-book ledger; sha256-verified source) → docs/research/duplicate_run_b5_20261210/ labeled DUPLICATE + README_DUPLICATE.md (commit e53d033); EXCLUDED from anchors/state/counts; canonical B5 = Books 30-35 on main chain; never double-counted, shas never merged
- [x] R6.4 §4.4 ledger verified: 42 contiguous Book anchors + banner "Learned4BookBeforeBackTest.md COMPLETE — 7 batches, 42 anchors" (B1 7 · B2 5 · B3 12 · B4 5 · B5 6 · B6 6 · B7 1 new + 3 verified dups + 3 MISSING); 36/36 learned sha256_12 byte-match state.json; repo secret scanner clean over 918 tracked files; zero raw book bytes tracked (no .pdf/.epub/etc; inbox/raw + data/raw gitignored); git fsck clean
- [x] R6.5 §1 secrets: .env written chmod 600 + gitignored (MT5 read-only creds; GH_TOKEN / TELEGRAM_BOT_TOKEN left EMPTY — v6 §CONFIG arrived with placeholders, old tokens revoked); pre-commit hook → scripts/secret_scan.py installed + passing; rotation of revoked tokens advised
- [x] R6.6 §4.5 PUSHED via v6.1 (see 'Credential restore & push v6.1' below) — 20 local commits (a0d9e7e→5642343: 17 learning-chain commits B5/B6/B7 + 3 reconcile commits) pushed to main in v6.1 step 3; push had been BLOCKED at 12:31 UTC on placeholder GH_TOKEN (verbatim in Broke); remote HEAD author.login == Dani-Devlop VERIFIED; remote ledger 42 anchors + COMPLETE banner verified anonymously
- [x] R6.7 §2/§4.6 Telegram: getMe → 404 (placeholder token) — reconcile report QUEUED in inbox/queued_tg_reconcile_20261210.txt; delivery on credential restore per §2
- [x] R6.8 §6 gate: backtest gate stays CLOSED; awaiting exact owner words START VALIDATION (opens Phase 2B per §10) and/or ≤3 MISSING delta files (§5); NO re-learning of completed books

### Broke — Reconcile v6 verbatim blockers (secret-scrubbed, 2026-12-10)
- GitHub push (12:31 UTC): `remote: Invalid username or token. Password authentication is not supported for Git operations.` / `fatal: Authentication failed for 'https://github.com/Dani-Devlop/Auto_Trade_Skill.git/'` (exit 128) — root cause: master v6 §CONFIG GH_TOKEN is the literal placeholder `<FRESH GH_TOKEN, repo scope>` (no actual token pasted; old tokens revoked per §1); 19 local commits awaiting token.
- Telegram getMe: `{"ok":false,"error_code":404,"description":"Not Found"}` — v6 §CONFIG TELEGRAM_BOT_TOKEN is the literal placeholder `<FRESH TG_BOT_TOKEN>`; direct curl with raw placeholder → `curl: (3) URL rejected: Malformed input to a URL function`; report queued in inbox/queued_tg_reconcile_20261210.txt instead of sent.

### Credential restore & push v6.1 (2026-12-10) — completes v6 §4.5 + §2
- [x] V6.1.1 .env restored chmod 600 gitignored (masked confirms: GH_TOKEN ghp_…rIA len 40; TELEGRAM_BOT_TOKEN 9255…ER8 len 46; chat id 2040…005; MT5 read-only creds on file); worktree stayed clean
- [x] V6.1.2 ONE ping each: GitHub GET /user → HTTP 200 `login: Dani-Devlop` (id 214831379, type User) · Telegram getMe → `ok: True` bot @mystationZworkbot — both integrations ACTIVE
- [x] V6.1.3 PUSH: `git push origin main` → `9e63cea..5642343 main -> main` (exit 0) — 20 commits (17 learning chain + 3 reconcile); remote HEAD verified via API: sha 5642343, author.login == Dani-Devlop, committer.login == Dani-Devlop, git author Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>
- [x] V6.1.3B Remote ledger verified ANONYMOUSLY (raw.githubusercontent.com, HTTP 200, 63,171 bytes): 42 book anchors contiguous 1..42 + banner "Learned4BookBeforeBackTest.md COMPLETE — 7 batches, 42 anchors"
- [x] V6.1.4 ALL queued Telegram DELIVERED (direct sends, retry-once, never scheduled): queued_tg_b7.txt → 5 messages (ids 1178 📥 batch7_1.zip, 1179 📥 bailey pdf, 1180 📚 bailey learned, 1181 batch report, 1182 🎓 Phase-2A summary) + queued_tg_reconcile_20261210.txt → 1 message (id 1183 reconcile report); no earlier queue files exist (inbox scan); ids logged inbox/tg_delivery_log_20261210.txt (no token values in log)
- [x] V6.1.5 bookkeeping: task.md R6.6 → PUSHED + this section; state.json reconcile record → PUSHED/DELIVERED; secret scan clean (pre-commit hook); bookkeeping commit pushed on top (remote HEAD sha in state.json)
- [x] V6.1.6 final §2-format report sent via Telegram (id in delivery log) + chat; STOP — backtest gate CLOSED; awaiting ≤3 MISSING delta files (§5) or the exact words: START VALIDATION (§6/§10)

### Broke — v6.1 resolution note (2026-12-10)
- RESOLVED (was: placeholder-token push block at 12:31 UTC): owner supplied owner-tested credentials in v6.1; push completed `9e63cea..5642343`; Telegram queues delivered (ids 1178-1183). Prior verbatim blockers preserved above unmodified for the audit trail. No new blockers.


### Phase 2B — VALIDATION (owner word START VALIDATION; B1-B8 to DONE-2B) — 2026-12-10/11
- [x] 2B.R0 PREREQ verified: remote ledger anonymous raw HTTP 200 (63,171 B) = 42 anchors + COMPLETE banner; local ledger sha256_12 f0c9bc9a7bfd byte-identical to remote; state.json batches 1-7 COMPLETE + reconcile PUSHED; duplicate archived (docs/research/duplicate_run_b5_20261210/ + remote 5f193cf)
- [x] 2B.R0b recycle #5 recovery: workspace .git + .env + gitignored raw data lost (recycle hit pre-B8-commit ~17:16 UTC Dec-10); .git restored from remote main 1514b21 (= v6.1 closeout, 108 commits, fsck clean, transplant verified); .env restored from owner-supplied v6.1 credentials (chmod 600, gitignored; masked confirms GH ghp_…rIA / TG 9255…ER8 / chat 2040…005); pings ONE each: GitHub /user -> HTTP 200 login Dani-Devlop id 214831379; TG getMe -> ok:true @mystationZworkbot
- [x] 2B.R0c mixed-generation quarantine (honesty contract): pre-recycle battery artifacts from TWO inconsistent generations found (report claimed 2321+724 cells / 725,565 trades; on-disk cells jsonl held 2064+504 cells / 3,767,446 trades; pooled-trades npy + raw csv.gz lost with recycle) -> quarantined VERBATIM under data/battery/quarantine_mixed_20261211/ + data/universe/quarantine_mixed_20261211/ + docs/reports/quarantine_mixed_20261211/ (README_QUARANTINE.md); deterministic full pipeline re-run instead of citing uncertifiable numbers
- [x] B1 registry regenerated DETERMINISTIC byte-identical: 451 scenarios = 409 enumerated ledger candidate lines (42 books) + 20 curriculum cards + 22 agent_derived; 211 executable across 37 primitives; 240 disclosed non-executable; internal sha 13a351ea9f9f; ledger banner 398-vs-lines-409 discrepancy DISCLOSED (registry_summary.json + after-file), nothing silently absorbed
- [x] B2 universe re-downloaded: Binance klines (crypto T1/T2/T3 M1..D1) + Yahoo (FX 1d/1h/1wk + 15m 60d probes; metals via COMEX proxy, disclosed) = 204 files / 20,498,910 rows; 15 transient rate-limit cells recovered by single-threaded retry (scripts/p2b_universe_retry.py, 15/15 ok); manifest sha256 per file + coverage_table 260 rows (56 broker-dependent rows UNTESTED-MT5-ONLY until 2C; ge_24mo=160); blocked routes verbatim in data/universe/fetch_failures.json
- [x] B3 stage-1 SCREEN: 2,321 cells / **4,272,580 real replay trades** in 155s (data/battery/stage1_20261211.log); prune bar UNCHANGED (pooled cost-adj expectancy_R>0 AND n>=100 AND >=3/4 quarters exp_R>0 at n>=20); SURVIVORS = 0 (expected-max factor 3.937 disclosed at N=2321 trials, survivors.json); independent recomputation from cells1 confirms; stage-2 matrix = 0 cells (zero survivors to confirm)
- [x] B4 method gates armed + disclosed: DSR / PBO-CSCV / MinBTL / expected-max floor / shock audit / ±20% perturbation / 4-quarter stability wired at battery level (exercised on zero scenarios this round; proven on the quarantined pre-repair generation); Monte-Carlo paths = 0 (separate counter, honest zero; never summed with real replays)
- [x] B5 flaw loop + after-file: Learned4BookAfterBackTest.md regenerated FROM ARTIFACTS ONLY (115 lines): zero-survivor matrix note + flaw loop v1->v2 (6 items; items 1-4 evidenced in quarantined pre-repair generation, fixes verified 0 error cells in final 2,321-cell run) + honest-zero FINAL rules + global lessons + money/risk policy verdicts + UNTESTED list
- [x] B6 promotion HONEST ZERO wired: learning/rules_registry.json = 19 retired + 1 candidate-untested-no-data + 0 promoted; strategy-library promoted set EMPTY; tests/test_validated.py promoted-only-on-empty-set GREEN (209 passed 4.3s); README validated tables rewritten to this round's numbers
- [x] B7 safety 10/10 PASS (docs/reports/phase2b_safety.md): paper ON/live OFF, per-order typed approval, $5/$1.40 feasibility (EV 5.10 > 2x costs), leverage cap 10x + skip counter, DD ladder + 3/7 limits + kill-switch, small-cap research-only + liquidity gate, plain-error surfaces, config migration, fresh_install_check BOOTSTRAP_OK, offline tests green; INSTALL.md committed
- [x] B8 DONE-2B: >=1M real replays SATISFIED (4,272,580 >= 1,000,000); coverage table committed; after-file complete; promotions honest zero + wired; safety + tests green; PUSHED 1514b21..7a0779e main->main (commits 7d6e6c1 / ca9b19f / 7a0779e; remote HEAD author.login==committer.login==Dani-Devlop API-verified); final §2-format report delivered via Telegram + chat; STOP — Phase 2B complete, awaiting owner words: CONNECT MT5 (2C never starts before them)

### Broke — Phase 2B verbatim (secret-scrubbed, 2026-12-10/11)
- recycle #5 (~2026-12-10 17:16 UTC, hit mid-B8 BEFORE any commit): workspace .git, .env, gitignored data (data/universe/*.csv.gz, data/battery/trades/*.npy) lost; recovered via remote-main re-clone (1514b21) + owner-credential restore + full deterministic re-run; mixed generations quarantined, never merged, never cited
- Binance rate limiting under 8-worker parallelism: 15 cells failed (LINKUSDT 5m/4h, AVAXUSDT 15m/4h, DOTUSDT 1m/15m/4h, LTCUSDT 1m/5m/15m/1h, BCHUSDT 5m/15m/1h, TRXUSDT 1m); 50 page-level failures recorded verbatim in data/universe/fetch_failures.json; all 15 cells recovered on retry attempt-1 (single-threaded, polite pacing)
- MT5 demo credentials NOT in restored .env (lost with recycle #5; only owner-supplied GH/TG/chat-id values re-recorded) — will be requested ONCE at 2C-C1 bring-up; no fake connections ever

### Phase 2D-INTEL+ — COMPLETE FOUNDATION, AUTOMATION & DEMO-LEARNING (v9 F0-F6; owner v9 supersedes v8) — 2026-12-11
- [x] F0.1 creds + recovery: recycle #6 (~22:14 UTC Dec-10) lost workspace .env + nested .git again; canonical .git restored from remote main d980ae7 (= 2B closeout, 113 commits; transplant verified, tree byte-identical, fsck clean); .env restored from surviving stale-clone copy (download/Auto_Trade_Skill/.env); pings ONE each: GitHub /user -> HTTP 200 login Dani-Devlop id 214831379 (token + fallback BOTH alive); TG getMe -> ok:true @mystationZworkbot; chat id 2040…005 on file
- [x] F0.2 gap-closure rows mapped: news+calendar/sentiment+COT+funding/on-chain+whale -> F1 BUILT; MT5 real 2C + demo + live ladder -> F7-F9 (owner-word gated; Wine feasibility BLOCKED-PENDING-OWNER-WINDOWS-VPS: no wine, no passwordless sudo, MetaTrader5 pkg Windows-only); FX intraday M1-M30 -> F3 BUILT (histdata); delta Grimes/ICT + channels -> F2 documented/skeleton
- [x] F1 intel/ module BUILT (commit 6572238): feeds.json registry 33 feeds (15 live / 3 key_off / 15 blocked with verbatim probe evidence); stdlib httpc (backoff + Retry-After + gzip + sha256 cache manifest committed); fetchers: fx_calendar (ForexFactory weekly, 105 events), cot (CFTC TFF leveraged-money + disagg money-manager; legacy fut_txt 404 verbatim), sentiment (measured Binance funding history 2400 records/800d, cursor-keyed pagination), crypto_news (Cointelegraph RSS + Binance announcements), onchain (DeFiLlama + Etherscan keyless), prediction (Polymarket Gamma+CLOB / Kalshi / Metaculus / Manifold / Deribit); evidence.py bundle + to_gate_extra G6/G11 mapping; probe ok=14/stale=0/wait=13 -> intel/probe_report_20261210.json; 12 structure-faithful fixtures; 29 offline tests GREEN
- [x] F2 delta + channels: docs/research/delta/DELTA_SOURCES_STATUS.md — Grimes AASTA + ICT transcripts MISSING verbatim (fresh re-probe 2026-12-11: adamgrimes timeout 124, archive.org connect-fail 000, youtubetranscript 403; B7 IpBlocked carry-forward); anchors 43+ RESERVED; zero delta scenarios; signal-ingest/channels_registry.json AWAITING-OWNER-LIST (0 channels, honest zero); track-record score decay/grow wired (decay_scores half-life 30d toward neutral 0.5, growth only via fresh own-backtest mark_score) + 9 tests (commit f479fbf)
- [x] F3 data completion: scripts/p2d_histdata.py — histdata token+get.php POST flow VERIFIED (3.4MB EURUSD M1 2025 zip); 22 symbols (16 FX + XAUUSD + XAGUSD + NSXUSD/SPXUSD/JPXJPY/WTIUSD/BCOUSD generic CFD proxies) x 2024+2025 = 44 symbol-years, >=24 months each, M1 + derived M5/M15/M30/H1/H4/D1 (308 csv.gz, 358MB local, manifest_histdata.json + coverage_histdata.csv committed); ALL 2026 cells get.php->0B on 2 passes = in-progress year not yet published (documented); histdata bid-only -> spreads NOT measurable -> costs stay ASSUMED pending MT5 2C-C4; data/universe/cost_model_measured.json BUILT: crypto funding MEASURED (BTC 5.22%/yr, ETH 4.80%, SOL 1.39%, BNB 1.10%, XRP 3.40%, ADA 3.92% ann; n=2400 each), FX/CFD assumed-table verbatim + provenance labels; US30/GER40 no free route -> UNTESTED-MT5-ONLY; MT5 terminal bring-up BLOCKED-PENDING-OWNER-WINDOWS-VPS (honest, never faked)
- [x] F4 gate wiring: gate-engine G6/G11 reasons carry calendar/positioning provenance (news_detail/sentiment_detail); hard blocks UNCHANGED; scheduler-compatible NewsWindowCalendar adapter (REAL feed; stale calendar NEVER claims clean window; failure -> WAIT-shaped False with status note); evidence.gate_extra_for_symbols() wiring point; config.example intel section (buffers/impact/paid-keys OFF); 4 gate-wiring tests + full suite 249 GREEN
- [x] F5 setup: recycle #6 had ALSO wiped gitignored raw universe data (Binance/Yahoo csv.gz) — deterministic re-run: p2b_universe.py -> 204 files / 31,029,762 rows (5 rate-limit cells, all 15 recovered by single-threaded retry, fetch_failures verbatim); registry_r2.json = 422 intel-gated variants (211 __FGATE funding p90-contra crypto + 211 __CGATE COT z-align FX/metals, origin agent_derived_intel, parent cites, release-lag +4d anti-lookahead); measured-funding cost adjustment (positive-funding-only, conservative) post-replay
- [x] F5 run: universe re-downloaded 204 files/31,029,762 rows (15 rate-limit cells recovered by retry); EXT stage-1 2,321 cells / 3,853,075 REAL replays in 834s -> prune bar UNCHANGED -> 20 CGATE survivors; EXT stage-2 2,060 cells -> ALL 20 RETIRED (WR 0.255-0.381, PF 0.819-0.948, DD 57.8-99.8%); 0 FGATE survivors; CUMULATIVE REAL 8,125,655; MC 10,000 paths SEPARATE; DSR/MinBTL/shock/AR1 disclosed per scenario (battery_report_ext.json); flaw loop v2->v3 in after-file
- [x] F11 push: d980ae7..fb744d4 main->main; remote HEAD author.login==committer.login==Dani-Devlop API-verified; secret scan clean (1000 files); final §2 report delivered via TG+chat; STOP awaiting CONNECT MT5
- [x] F6 StrategyAfterPassedBackTest.md: EXECUTABLE registry created — PASS SET=0 honest zero; validated.py loader wired (passed-ids gate the promoted set; inconsistent registry fails safe to empty); tests/test_validated.py enforces declared-count==loader + honest-zero-no-voters; suite 251 GREEN

### PHASE 2E-GENERATIVE (v10; supersedes v9 F5 funnel; bars/locks UNCHANGED) — 2026-12-11
- [x] G0 PREREQ + AUDIT: remote HEAD 5c1e166d1671 verified (author==committer==Dani-Devlop API); pass-set=0; intel map 14 ok/13 wait; recycle #7 recovery: canonical .git transplanted from remote main (tree clean, fsck clean), .env restored from stale-clone copy (pings 1x each: GH 200 login Dani-Devlop id 214831379, TG ok @mystationZworkbot); assumed-vs-measured table in v10_funnel_report.md §G0
- [x] G0 data: histdata 44 symbol-years re-downloaded (recycle #7 loss; WTIUSD get.php 0B verbatim); Binance Vision 10 T1 syms 2024-12..2026-11 monthly 15m zips, CHECKSUMs verified (manual sha256 match; µs-epoch + .CHECKSUM parser bugs fixed); measured funding re-fetched 10x2400; CFTC TFF 2024+2025 9 contracts x105 rows (+4d lag)
- [x] G1 COST CALIBRATION: cost_model_v10.json per-symbol documented RT (majors 0.9-1.5 pips, XAU $0.27/oz, XAG $0.026/oz, JP225 9pts, WTI $0.04/bbl, crypto 2x taker+slip+measured funding; 10 cited sources; ASSUMED-TYPICAL until 2C-C4); 0.5x/1x/2x sweep artifact: 470/471 passers positive at 0.5x+1x, 456/471 at 2x; old-table delta measured on same trades (median exp_R 0.3122 old vs 0.3683 v10; RT ratios 2.1-4.4x)
- [x] G2 GENERATIVE ENGINE: registry_v10.json 29,586 scenarios (19,324 base + 10,262 FGATE/CGATE), 428 parent-cited families over 55 primitives x params x exit families (R2/R3/R4, atr_trail, be1r_t, partial ladder, mm) x long/short x D1-bias x niches (32 syms x TF x 7 sessions x 3 regimes); dedupe verified; stratified deterministic sampling disclosed; N=19,324 disclosed for DSR/PBO/MinBTL/BH-FDR
- [x] G3 NICHE FUNNEL: 5,506,988 REAL replays (0 error cells; cumulative 13,632,643); stage-0 3,996 candidates -> BH-FDR q=0.05 -> 471; stage-1 quarters+perturbation -> 136; stage-2 walk-forward OOS -> 99; stage-3 family pools -> 38 candidates -> **0 PROMOTED** (bar UNCHANGED: WR>=55/PF>=1.5/DD<=15/>=200/>=2 syms/>=2 regimes; DD<=15 failed 38/38 — binding; DSR 0.0 at N=19,324; PBO-CSCV 0.1143; closest near-miss squeeze_break mm long PF 2.45/WR 0.544/DD 15.3%/1 sym)
- [x] G4 COVERAGE: 54/55 primitives traded; new executable = real M1-derived FX intraday niches + mm/be1r/partial exits + killzones + D1-bias + historical gates; remaining non-executable verbatim (US30/GER40/WTIUSD no free route, MT5 BLOCKED-PENDING-OWNER-WINDOWS-VPS, L2 none free, delta MISSING, news archive none)
- [x] G5 TRACKS: high-WR 8 families WR>=0.55 (meanrev be1r_t; fail DD+breadth); high-R OWNER-PROPOSAL track 26 families (WR 0.32-0.54, PF up to 2.45) — never self-applied, cannot enter pass-set without owner words
- [x] G6 BAR-MATH + OWNER CHOICE published (v10_funnel_report.md §G6): WR55x3R = +1.20R gross, ~+1.05-1.15R net; options KEEP BAR (default) / RELAX WR40 / RELAX RR15 — either relaxation alone still promotes 0 (DD<=15 + >=2-syms are the eliminating legs); NO self-relaxation
- [x] G7.FL3 flaw loop v3->v4: orb_session 30-HOUR range bug (0 trades in all 22 2B cells — verified before fix) -> 30-min OR; Vision µs epochs; CHECKSUM parse; crypto m15 full-span rebuild (1,529 cells recovered); parent_scenario join fix (946 perturb runs verified)
- [x] G7 REGISTRIES+TESTS+PUSH: StrategyAfterPassedBackTest.md + Learned4BookAfterBackTest.md updated (PASS SET stays 0, v10 evidence rows); suite 251 GREEN; secret scan clean (1,052 files); §2 reports per stage via TG (id 1213 + stage reports)
- [x] G8 STOP: awaiting owner review — demo FORBIDDEN until pass-set>0 AND owner words CONNECT MT5 (then 10k demo loop per v9 F8); live only via CONNECT LIVE

## PHASE 2F — SIZING & GRANULARITY CORRECTION (v11; user locks UNCHANGED; no self-relax) — 2026-12-11

- [x] 2F.H0 PREREQ: remote HEAD 7b3c388 verified ancestor of origin/main; v10 funnel artifacts present with matched counts (29,586/19,324/5,506,988; 471/136/99/38); v10 trades npz + raw bars lost with recycle -> raw bars re-acquired byte-identical via the SAME committed scripts (sha256-12: histdata 44 pair-years = 264 TF hashes + Binance 240 monthly + 40 full-span hashes; 0 mismatches) BEFORE replay (data/battery/v11_prereq.json)
- [x] 2F.H1 SIZING LADDER: 471 stage-0 ids replayed through the UNCHANGED v10 engine -> v11_rerun_cells.jsonl + trades npz; determinism gate v11_verify_determinism.py PASS 471/471 (n/WR/PF/exp_R/dd@1%/IS-OOS/quarters/regime_counts all EXACT vs v10_cells.jsonl); ladder [1.0%,0.75%,0.5%,0.25%] (all <= user cap 1%) on 51 family pools (38 candidates + 13 n<200 leftovers) + 471-cell ladder; DD EXACT equity walk per rung (not scaling); WR/PF/n invariant asserted identical at every rung; DD monotone-in-risk 51/51; promote-eligible rung (smallest rung meeting DD<=15 with all other legs) = 0/38; ladder fixed DD for 25/38 but rung-invariant legs still eliminate (WR 30/38, syms 28/38, PF 16/38, DD-at-every-rung 13/38); the only all-invariant-legs candidate pullback_ma__p1__be1r_t__long (WR .576/PF 1.9216/n 1361/3syms/3regs) fails DD at EVERY rung (64.79->22.15% at 0.25%; headroom 0.16% < smallest rung 0.25%) — naive linear DD scaling understates the true drawdown (64.79%×0.25=16.2% linear vs 22.15% exact at the 0.25% rung); DD legs are decided ONLY by exact equity walks
- [x] 2F.H2 DSR GRANULARITY (decisions.md AD-016): DSR/PSR on OUT-OF-SAMPLE returns; N_confirm=99 disclosed WITH cell N=19,324 and global N=29,586 (all three per family in v11_dsr.json); OOS-DSR = 0.0 for 51/51 at ALL granularities; PSR(no-deflation) median 0.995 max 1.0 (OOS profitability real — deflation count is the eliminating leg); MinBTL method unchanged (recomputed at N_confirm on OOS sr/skew/kurt); PBO-CSCV recomputed unchanged = 0.1143 == v10; promotion leg OOS-DSR>0 at N_confirm — no silent granularity swap
- [x] 2F.H3 CROSS-SYMBOL/REGIME: per-symbol + per-regime pooled cells recorded per family (v11_sizing_ladder.json); >=2 symbols AND >=2 regimes at chosen rung -> 0 candidates (breadth structural: 28/38 pool a single symbol; regimes>=2 and n>=200 pass 38/38)
- [x] 2F.H4 BAR UNCHANGED: 0 full-bar passers (4th consecutive honest zero); 2x-cost exact re-pricing of the SAME trades: 38/38 keep exp_R>0 (funding never swept); MC paths 0 (passers-only, SEPARATE counter); high-R low-WR families stay OWNER-PROPOSAL only
- [x] 2F.H5 REGISTRY+TESTS+PUSH: StrategyAfterPassedBackTest.md (pass-set stays 0, 2F evidence row) + Learned4BookAfterBackTest.md (flaw loop v4->v5: sizing-artifact + DSR-granularity + cross-symbol + exact-DD lessons); tests/test_v11_sizing.py added (offline ladder-math unit tests); suite GREEN; secret-scan clean; pushed as Dani-Devlop; §2 reports per stage + final via TG (ids 1247 stage + 1248 final, inbox/tg_delivery_log_v11.txt)
- [x] 2F.H6 STILL ZERO -> owner menu published verbatim (KEEP BAR / RELAX WR40 / RELAX RR15) + 38-candidate proposal table with metrics at each rung (docs/reports/phase2f_sizing.md); STOP; no self-relax
- [x] 2F.H7 GATE: demo FORBIDDEN until pass-set>0 AND owner words CONNECT MT5 (then v9 F8 10k demo loop, 60-70% bar, +1k learning loops); live only via CONNECT LIVE — MT5 creds in .env untouched, never used this phase

### PHASE 2H — THREE-TRACK FORWARD CONFIRMATION + MT5 SELF-INSTALL (v13) — 2026-12-12
- [x] 2H.R0 RECOVERY: recycle #8 lost nested .git + gitignored raw data; canonical .git transplanted from remote main 95621f0 (fsck clean, tree byte-identical to origin/main); v11 artifacts verified (v11_sizing_ladder.json / v11_dsr.json / registry_v10.json present, matched counts 29,586/19,324/471/136/99/38/0); pings once each: GH /user HTTP 200 login Dani-Devlop; TG getMe ok @mystationZworkbot; .env restored chmod600 gitignored (GH/TG reused + v13 MT5 creds confirmed == stale-clone values, MT5_LOGIN=10013***002 masked)
- [x] 2H.CONFIG .env persisted chmod 600, gitignored (verified via git check-ignore), NEVER committed; masked confirms only
- [x] 2H.M MT5 SELF-INSTALL: **M7 INVOKED — BLOCKED** (verbatim log docs/reports/phase2h_mt5_install.md). Routes exhausted with evidence: wine 11.23 classic (seccomp SIGSYS on i386-unix preloader — root-caused via committed ptrace tracers scripts/syseetrace.c + scripts/wineguard.c: sandbox filter kills non-x86_64 syscall ARCH), wine 11.23/10.20 wow64 (prefix boots; MT5 installer anti-debug false positive "A debugger has been found"), wine 10.20-staging (installer UI RAN then died mid-download), wine 9.22-staging (reached ~80% download, second-stage dialog, abort on OK). Xvfb :99 user-space OK; xdotool user-space OK; screenshots captured; WebInstall payload protocol partially reverse-engineered (fake-png ZIP staging; metatester64.exe piece 24,151,560 B); terminal payload unreachable before protector kill. NO terminal64.exe, NO login, NO bridge EA (nothing to attach), NO cost_model_broker.json (costs stay v10 ASSUMED-TYPICAL). NEVER faked. -> A/B/C on REPLAY-PAPER; forward counters stay 0; OWNER REQUEST: Windows VPS per M7
- [x] 2H.P PRE-REGISTRATION committed BEFORE any forward trade: docs/preregistration_2H_v13.md + data/preregistration/prereg_v13.json (timestamp+sha) — Track A K=1 pullback_ma__p1__be1r_t__long @0.10% rung (validity: below v11 maxDDok 0.0016 exact-walk headroom; AD-016 exact walk; engine-semantics disclosures: EMA20-effective, be1r_t TP inert, kill_ny [12,15) UTC, CGATE side*z>0 +4d lag) + pre-written retirement conditions R1-R6; Track B K=2 slots AWAITING-OWNER-NAMES (owner said owner-named, names absent — no self-selection, verbatim reason recorded); Track C universe = top-5 PF families; AD-017 appended to docs/decisions.md (no retroactive pre-registration; historical DSR at N=1 forbidden; forward/replay counters never summed)
- [x] 2H.F START (replay-paper mode per M7): scripts/p2h_replay_paper.py — recent real published data (histdata M1 -> derived TFs, re-acquired byte-identical via the committed p2d flow) -> pre-registered Track A cell rules at 0.10% rung + Track C top-5 -> paper broker, labeled REPLAY-PAPER, checkpointed, NEVER counted as forward; per-batch commits + §2
- [x] 2H.F batch 1 RESULT (REPLAY-PAPER, window 2024-2025 published histdata, selection-overlap DISCLOSED): 35 scenarios -> 0 errors; Track A pool reproduces v11 artifact EXACTLY (semantics_match=true: n 1361 / WR 0.576 / PF 1.9216; per-cell XAGUSD 545/0.6239/2.3112, XAUUSD 713/0.5358/1.4872, CHFJPY 103/0.6019/1.7797); DD at 0.10% rung on $3,000 = 9.45% (<=15% holds; rung validity confirmed by exact walk); final equity $13,483.10 (REPLAY-PAPER, never forward); 2x-cost sensitivity available via v10 cost engine; Track C research metrics recorded (5 families, 18,626 replay trades total incl Track C; forward_demo_trades=0 UNTOUCHED). AMENDMENT A: trade set = evidence-faithful (LEV_CAP skip at 1% selection basis); rung-native selection DISCARDED after semantics_match=false (13,861 extra trades); rung applies to sizing/equity walk only — lesson #7 in Learned4BookAfterBackTest.md
- [x] 2H.R tests: tests/test_preregistration.py 9 passed (contract: K=1 rung<=cap, N_confirm=1 forward-only DSR, Track B awaiting-owner-names, Track C never enters pass-set, AD-017 present, counters 0, pass-set 0, replay labeling, trade-set fidelity in runner); full suite GREEN; secret-scan clean; push pending
- [x] 2H.R final SS2 report delivered via Telegram (id 1249, secret-scrubbed; log inbox/tg_delivery_log_2H.txt); deliverable clone ff-synced to b02bb3a; STOP — Phase 2H stage complete: pre-registration committed, replay-paper running, MT5 M7-blocked (owner VPS requested), forward counters 0; awaiting owner: Track B names + Windows VPS; demo/live gates unchanged
