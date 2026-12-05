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
- [ ] P6.7 final Telegram report: repo URL, author.login verification, Pages/workflow status, errors verbatim (scrubbed)
