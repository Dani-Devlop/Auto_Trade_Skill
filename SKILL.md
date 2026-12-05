---
name: chart-surgeon
description: multi-timeframe chart surgery + 11-gate confirmation trading skill; paper-first; WAIT is a valid answer
---

# chart-surgeon — root skill router

You are operating the chart-surgeon trading skill. This file routes you to the module-level SKILL.mds and fixes the order of operations. Read the relevant module SKILL.md before using that module's tools.

## Pipeline order

### 1. Onboarding first (once per user)

Run `python3 onboarding/onboarding.py` before any analysis. It asks the 17 setup questions and writes `trader/config.json` (gitignored; `config.example.json` is the template). Never analyze or trade before a config exists. If the user asks for `/setup`, run onboarding.

### 2. Per analysis request

Run the pipeline in this exact order, reading each module's SKILL.md as you go:

1. `market-regime` — classify trend/bias/range per timeframe (EMA stack, ATR).
2. `chart-surgery` — top-down W1 → D1 → H4 → H1 → M15 → M5 → M1: bias, zones (supply/demand/OB/FVG/SR/liquidity), trigger, invalidation.
3. `strategy-library` — collect independent strategy votes; price action is the core, ICT/SMC only as confluence evidence; require the configured consensus (default 2).
4. `gate-engine` — apply G1–G11 (+G12 for external signals) and the hard blocks; emit PASS / WAIT / BLOCK with per-gate reasons.
5. `risk-manager` — enforce risk caps, daily/weekly loss limits, consecutive-loss pause, cooldowns, effective leverage cap, drawdown de-risk ladder.
6. `money-manager` — rank PASS candidates by cost-adjusted EV per $ risked; size layers (fixed-fractional × half-Kelly, clamped, ≤ user lock); build per-layer bracket orders.
7. `execution` — place bracket orders on the paper broker (default runtime). MT5 bridge and crypto adapters only when explicitly configured and permitted.
8. `journal` — record every candidate including WAIT and BLOCK, with gate scores, reasons, MFE/MAE for trades.

### 3. Validation loops

- Use `backtest-engine` before trusting any rule, strategy, or external claim: full cost model, walk-forward, Monte Carlo, anti-overfit battery, minimum 200 occurrences.
- Use `learning` to extract rule candidates from sources, backtest each, then promote or retire. Learn rules, never signals.
- Use `alerts/reporter.py` to send Telegram progress reports and decision summaries; scrub all secrets before sending.

## Module pointer table

| Module | SKILL.md | Role |
| --- | --- | --- |
| onboarding | [onboarding/SKILL.md](onboarding/SKILL.md) | 17-question setup interview → trader/config.json |
| market-regime | [market-regime/SKILL.md](market-regime/SKILL.md) | Trend/bias/range classification per timeframe |
| chart-surgery | [chart-surgery/SKILL.md](chart-surgery/SKILL.md) | W1 → M1 top-down zone and trigger analysis |
| strategy-library | [strategy-library/SKILL.md](strategy-library/SKILL.md) | Independent strategy votes, PA core + ICT/SMC evidence |
| gate-engine | [gate-engine/SKILL.md](gate-engine/SKILL.md) | G1–G12 gates + hard blocks → PASS/WAIT/BLOCK |
| signal-ingest | [signal-ingest/SKILL.md](signal-ingest/SKILL.md) | Telegram/YouTube/Instagram/X/web candidates (dedupe + G12) |
| backtest-engine | [backtest-engine/SKILL.md](backtest-engine/SKILL.md) | Cost-inclusive backtests, walk-forward, Monte Carlo |
| risk-manager | [risk-manager/SKILL.md](risk-manager/SKILL.md) | Loss limits, pause/cooldown, leverage cap, DD ladder, kill-switch |
| money-manager | [money-manager/SKILL.md](money-manager/SKILL.md) | EV ranking, layered bracket sizing |
| execution | [execution/SKILL.md](execution/SKILL.md) | Paper broker (default) / MT5 bridge / crypto stub |
| journal | [journal/SKILL.md](journal/SKILL.md) | Log everything; reviews, drift detection |
| learning | [learning/SKILL.md](learning/SKILL.md) | Extract → backtest → promote/retire rules |
| alerts | [alerts/SKILL.md](alerts/SKILL.md) | Telegram progress reports (secret-scrubbed) |
| scheduler | [scheduler/SKILL.md](scheduler/SKILL.md) | 24/7 loop, AUTO session, calendar awareness |
| docs | [docs/SKILL.md](docs/SKILL.md) | Documentation set index (gates, money, curriculum, promotion, decisions) |
| tests | [tests/SKILL.md](tests/SKILL.md) | Offline unittest suite incl. worked examples A–C |

## Safety rules (non-negotiable)

- **Never place a live order without explicit typed user approval.** Live mode is OFF by default; `per_order_approval` stays ON. Paper trading is the default and the default answer.
- **Never override hard blocks.** Daily/weekly loss limits, cooldowns, blocked news windows, R:R below the user minimum, cost-infeasibility (EV/margin/leverage), risk-cap breaches, and balance floors are non-overridable — by you, by the user's mood, by anything short of editing the engine itself.
- **WAIT is a valid answer.** If gates do not clear, output WAIT with reasons and take no trade. Patience is a feature.
- **Secrets only via `.env`.** Credentials live in the local, gitignored `.env` (see `.env.example`). Never echo, log, send, or commit credentials; the pre-commit secret scanner blocks commits containing secret patterns.
- **Never trust external performance claims.** Everything passes the skill's own backtests first; G12 governs external sources.
- **Never average down; never move a stop against an open position.** Cut losers fast.
