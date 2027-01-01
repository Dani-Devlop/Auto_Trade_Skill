# ⚠️🚧 WARNING — EXPERIMENTAL / TESTING ONLY 🚧⚠️

**THIS PROJECT IS IN DEMO/PAPER TESTING. IT IS NOT READY FOR REAL-MONEY TRADING.**

**HIGH RISK OF LOSING MONEY — DO NOT CONNECT REAL FUNDS. DO NOT USE FOR LIVE TRADING.**

- All results are backtest/paper/demo simulations; past or simulated performance does NOT guarantee future results.
- No validated live edge yet: first-confirm ABSENT; portfolio verdict REFUSE (p_ruin ≈ 0.9); rubric 77.0.
- LIVE trading is HARD-LOCKED (rc=7) and requires explicit owner authorization; demo orders capped at 0.01 lots.
- Nothing here is financial advice. Use at your own risk. See docs/SAFETY_WARNING.md.

## Honest status (refreshed 2027-01-01 06Z)

| item | status |
|---|---|
| Phase | TESTING (demo/paper only) |
| LIVE | rc=7 HARD-LOCKED — separate owner word required |
| Demo/paper | ACTIVE, tiny-size 0.01 lots max |
| Tests | 978 passed / 0 failed / 2 device-gated skips (980-test suite incl. v76+v79 pins; 415.6s full run at v79.2 cycle-1 close) |
| Rubric | 77.0 honest (no inflation) |
| First-confirm | ABSENT (time-bound campaign) |
| Portfolio verdict | REFUSE (p_ruin ≈ 0.9; CAPITAL locked) |

---

# chart-surgeon · Auto_Trade_Skill

A general-purpose, free, open-source (MIT) AI trading skill for Claude Code, Claude Desktop, and any skill-capable agent. No signup, no paid API by default. Python 3.12, standard library only, fully offline. **Paper trading by default — the skill never places a live order without your explicit typed approval.**

> **WARNING — EDUCATIONAL SOFTWARE, NOT FINANCIAL ADVICE.**
>
> Most day traders lose money. Do not trade with money you cannot afford to lose.
> Live mode is **OFF** by default and gated behind a promotion ladder (see [docs/promotion.md](docs/promotion.md)).
> Nothing in this repository is a recommendation to buy or sell any instrument. This skill is built
> to demonstrate disciplined process — analysis, gating, costing, sizing, journaling — not to promise profit.

---

## Core doctrine

- **Patience is a feature.** WAIT / NO-TRADE is a first-class output, never a failure state. Most bars deserve no trade.
- **Never trust external performance claims.** Every signal, rule, and strategy passes our own backtests before it can be traded. Claims are inputs, not evidence.
- **Costs everywhere.** Any trade whose expected profit after costs does not exceed 2x total costs is rejected (G5).
- **No-lose-entry.** Enter only with positive expected value after costs and a known invalidation level; cut losers fast; never average down; never move a stop against an open position.
- **Forex majors + XAUUSD first.** Crypto comes later, behind funding-rate gates.
- **Chart Surgery.** Multi-timeframe top-down analysis W1 → D1 → H4 → H1 → M15 → M5 → M1: bias, zones, triggers, invalidation.
- **Price action is the core.** ICT/SMC concepts are used as confluence evidence only, never as standalone triggers.
- **Log everything.** Every candidate, gate score, WAIT, and BLOCK is journaled — including the trades not taken.

## Architecture

```
                       ┌──────────────────────┐
                       │     onboarding       │  17 questions
                       └──────────┬───────────┘
                                  ▼
                        trader/config.json
                                  │
                                  ▼
                       ┌──────────────────────┐
                       │      scheduler       │  24/7 loop, AUTO session, calendar
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │    market-regime     │  trend / bias / range (EMA, ATR)
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │    chart-surgery     │  W1 → M1 top-down zones
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │   strategy-library   │  PA core, SMC/ICT evidence
                       └──────────┬───────────┘
                                  ▼
  external sources ──▶   ┌──────────────────────┐
  (Telegram/YouTube/     │     gate-engine      │  G1–G12 + hard blocks
   Instagram/X/web,      │  PASS / WAIT / BLOCK │
   candidates only)      └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │    risk-manager      │  limits, leverage cap, DD ladder
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │    money-manager     │  cost-adjusted EV ranking, layers
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │      execution       │  paper broker / MT5 bridge / crypto stub
                       └──────────┬───────────┘
                                  ▼
                       ┌──────────────────────┐
                       │       journal        │  every candidate, trade, review
                       └──────────┬───────────┘
                                  │
              ┌───────────────────┴───────────────────┐
              ▼                                       ▼
   ┌─────────────────────┐   extract → backtest   ┌───────────────────┐
   │   backtest-engine   │◀─── promote / retire ──│      learning     │
   │ walk-forward, MC,   │                        └─────────┬─────────┘
   │ anti-overfit        │                                  ▼
   └─────────────────────┘                       ┌───────────────────┐
                                                 │  alerts / reporter│  Telegram progress
                                                 └───────────────────┘  reports
```

- `signal-ingest` feeds **candidates only** into the gate engine — channel signals are never executed on trust (G12 applies).
- `backtest-engine` + `learning` close the loop: extract rule candidates → backtest each → promote or retire.
- `alerts/reporter` sends Telegram progress reports (build progress, decisions, weekly summaries).

## Modules

| Module | Purpose |
| --- | --- |
| `onboarding` | 17-question setup interview; writes `trader/config.json` |
| `market-regime` | Trend/bias/range classification per timeframe (EMA stack, ATR) |
| `chart-surgery` | Top-down W1 → M1 analysis: bias, zones, FVG/OB/liquidity, triggers, invalidation |
| `strategy-library` | Price-action core + ICT/SMC evidence; independent strategy votes and consensus |
| `gate-engine` | G1–G12 confirmation gates + non-overridable hard blocks; PASS/WAIT/BLOCK with reasons |
| `signal-ingest` | Telegram/YouTube/Instagram/X/web parsers; candidates only, dedupe, full gating incl. G12 |
| `backtest-engine` | Event-driven backtests with full cost model, walk-forward, Monte Carlo, anti-overfit battery |
| `risk-manager` | Per-trade risk cap, daily/weekly loss limits, consecutive-loss pause, cooldowns, effective-leverage cap, drawdown de-risk ladder, kill-switch |
| `money-manager` | Cost-adjusted EV ranking, layered bracket entries, fixed-fractional x half-Kelly sizing |
| `execution` | Paper broker (default; hedging + netting), MT5 bridge, crypto exchange adapter stub |
| `journal` | Logs every candidate including WAIT/BLOCK, trades with MFE/MAE, reviews, drift detection |
| `learning` | Rule-candidate extraction → backtest → promote/retire pipeline |
| `alerts` | Telegram reporter: progress, decisions, weekly summaries (secret-scrubbed) |
| `scheduler` | 24/7 loop, AUTO session selection, economic-calendar awareness, price/zone alerts |
| `docs` | This documentation set (gates, money, curriculum, promotion, decisions) + GitHub Pages |
| `tests` | Offline unittest suite, including known-answer tests for worked examples A–C |

Every module ships its own `SKILL.md` (agent instructions), Python tools, and unit tests.

## Install

### Option A — Claude Code / Claude Desktop skill

Copy the repository folder into your skills directory (for example `~/.claude/skills/Auto_Trade_Skill`) or add it as a plugin. The root `SKILL.md` routes the agent to each module's `SKILL.md` and enforces the pipeline order.

### Option B — Manual

```bash
git clone https://github.com/Dani-Devlop/Auto_Trade_Skill.git
cd Auto_Trade_Skill
python3 -m unittest discover -s tests   # no dependencies; stdlib only
python3 scripts/demo_run.py             # demo decision: PASS / WAIT / BLOCK with reasons
python3 onboarding/onboarding.py        # interactive /setup interview
```

No third-party dependencies exist; Python 3.12 standard library is sufficient. Note: the upstream repository uses the SHA-256 object format — clones adopt it automatically; brand-new local repositories should be initialized with `git init --object-format=sha256`.

## Onboarding flow

`python3 onboarding/onboarding.py` asks 17 questions and writes `trader/config.json` (gitignored). `config.example.json` is the template.

| # | Question | Choices / Default |
| --- | --- | --- |
| 1 | Trading style | day / swing / scalp / **hybrid** (default) |
| 2 | Markets | **forex majors + XAUUSD** (default); crypto optional, phase 2 |
| 3 | Timeframe ladder | **AUTO**: W1/D1 → H4/H1 → M15/M5 → M1 |
| 4 | Session | **AUTO** |
| 5 | Risk per trade | **1%** |
| 6 | Daily/weekly losing-trade limits | **3 / 7**, plus optional % drawdown cap (default 15%) |
| 7 | Consecutive-loss pause | **after 3** |
| 8 | Max concurrent trades | **AI decides**, hard cap **4** |
| 9 | Personality | **balanced** |
| 10 | Goal | **growth + learning + validation** |
| 11 | Gate strictness | **standard**: self ≥ 8/11, external ≥ 9/11 + G12 |
| 12 | Max effective leverage | **10x** even if the broker offers 1:100 |
| 13 | Min strategy consensus | **2** |
| 14 | Turbo mode | **OFF** — warning: 1-min high-leverage crypto scalps can erase a week of profit in one minute |
| 15 | Cooldown policy | **auto** |
| 16 | External signal sources | **empty** by default; user may add 20–100, usable only after G12 own-backtest validation |
| 17 | Live mode | **OFF**, per-order approval **ON** |

## Gate engine summary

Every candidate passes through G1–G11 (self setups) plus G12 (external sources only). Full specification: [docs/gates.md](docs/gates.md).

| Gate | Question |
| --- | --- |
| G1 | Regime & trend alignment across the ladder |
| G2 | Setup quality & zone confluence |
| G3 | Multi-timeframe confluence (W1 → M1) |
| G4 | R:R ≥ user minimum (default 3:1) with a logical stop |
| G5 | Cost feasibility: EV > 2x all costs, broker min notional, margin within leverage cap, funding for crypto |
| G6 | News / event filter |
| G7 | Session & liquidity quality |
| G8 | Correlation & total exposure cap |
| G9 | Strategy consensus (default ≥ 2 strategies agree) |
| G10 | Money-management fit |
| G11 | Sentiment / positioning |
| G12 | Source validation (external signals only) |

**Pass rules.** Self setups must pass at least 8 of G1–G11 at standard strictness. External candidates must pass at least 9 of G1–G11 **and** G12. Hard blocks are non-overridable by the AI. Outputs are `PASS`, `WAIT` (hard blocks clean but passed gates below threshold), or `BLOCK`, always with per-gate reasons.

## Worked examples

The exact numbers below are asserted by offline tests.

### Example A — $5 account

Setup: risk 1% = **$0.05/trade**; broker min notional **$1.40**; effective leverage cap **10x**; round-trip cost model **0.4% of notional**.

| Symbol | Gate failures | Score (of 11) | Consensus | Verdict |
| --- | --- | --- | --- | --- |
| S1 | G7, G11 | 9 | 2 | PASS |
| S2 | G7, G11 | 9 | 2 | PASS |
| S3 | G2, G7, G11 | 8 | 2 | PASS |
| S4 | G5, G7, G11 | 8 | 2 | PASS* |

All four pass the self threshold (8). *S4's single entry would fall below the broker minimum notional — a **soft G5 fail** dropped later by the allocator, not a hard block.

Ranking by cost-adjusted EV per $ risked: **S1 2.07 > S2 1.73 > S3 1.50 > S4 (infeasible, dropped: notional $1.25 < $1.40)**.

S1 receives 3 layered entries — 40% / 35% / 25% of the $0.05 risk budget:

| Layer | Share | Risk | Stop distance | Notional | Zone hit prob | RR | EV after costs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 40% | $0.0200 | 0.5% | $4.00 | ~70% | 5:1 | $0.048 |
| 2 | 35% | $0.0175 | 0.6% | $2.92 | ~60% | 5:1 | $0.034 |
| 3 | 25% | $0.0125 | 0.7% | $1.79 | ~55% | 5:1 | $0.022 |

Each layer is an independent bracket order (own SL + TP), RR 5:1 (≥ 3:1 minimum), and each layer's EV after costs exceeds 2x that layer's costs (2x thresholds ≈ $0.032 / $0.023 / $0.014). S2 and S3 receive 1 entry each.

A separate candidate with a **$0.30 target** and **$0.70 total costs** is **REFUSED by G5** (EV after costs **−$0.52**, hard block).

### Example B — $3,000 MT5 demo

| Item | Value |
| --- | --- |
| Account | $3,000, Forex Hedged USD |
| Broker leverage | 1:100, but effective leverage capped at **10x** |
| Trade | EURUSD long, risk 1% = $30 |
| Stop | 0.5% → notional **$6,000** |
| Margin | **$600** at 10x (broker 1:100 would require only $60) |
| Round-trip costs | 0.08% = **$4.80** |
| EV | 70% hit prob, RR 3 → **+$49.20** > 2x costs ($9.60) → **G5 clean** |
| Accounting | Paper broker supports **both hedging and netting** |
| Limits | 3 losing trades/day, 7/week; pause + 24h cooldown after 3 consecutive losses |

### Example C — crypto turbo refusal (default)

| Item | Value |
| --- | --- |
| Setup | BTCUSDT 1-min scalp at 50x margin leverage — $1,500 notional on $30 margin (1.5x account-level effective leverage), RR 3, 70% hit prob |
| EV before costs | **+$21.60** (positive — looks profitable before costs) |
| Costs | fees $1.50 + funding $21.00 (extreme 1.4%/8h squeeze, one funding period) + spread $0.30 = **$22.80** |
| EV after costs | **−$1.20** → **G5 BLOCK** (hard) with reasons (also turbo mode disabled by default) |
| Turbo mode | Disabled by default (a normal-funding variant: costs $2.70, EV +$18.90 → passes only when the user explicitly enables turbo AND costs are feasible) |

## Money management summary

- PASS candidates are ranked by **cost-adjusted EV per $ risked**.
- The best symbol may take 2–3 **layered** entries; others take 1; minimum 2 layers when capital allows.
- Each layer is an independent bracket order with its own SL and TP.
- Sizing: fixed-fractional base (user risk %, default 1%) x half-Kelly scaler, capped by the user risk lock.
- Drawdown de-risk ladder: halve new size at 60% of the DD cap, pause new trades at the cap, resume at 50% size until equity recovers above 90% of the pre-drawdown peak.

Full specification: [docs/money.md](docs/money.md).

## Validated strategies (Phase-2B — evidence, updated 2026-12-11)

Outcome of Phase-2B full-scale validation (owner word `START VALIDATION`):
**no strategy is promoted. Honest zero, documented.**

Scale this round: 451 scenarios (409 enumerated playbook candidates across the
42 learned books + 20 curriculum cards + 22 agent_derived), 211 executable
specs across 37 primitives, universe of FX majors+crosses+metals (Yahoo
H1/D1/W1; metals via COMEX proxy) + crypto T1/T2/T3 (Binance M1..D1) with
sha256 manifest (204 files) and coverage table (260 rows; 56 broker-dependent
rows UNTESTED-MT5-ONLY until 2C). **4,272,580 real replay trades** executed
across 2,321 stage-1 screen cells with session-weighted assumed costs
(2C-C4 recalibration pending), full anti-overfit battery armed (DSR /
PBO-CSCV / MinBTL / trial disclosure / shock audit / ±20% perturbation /
4-quarter stability; expected-max factor 3.94 at N=2321 trials).

**Zero survivors at the stage-1 screen** (prune: pooled cost-adjusted
expectancy_R>0 AND n>=100 AND >=3/4 quarters positive). The stage-2 matrix,
perturbation battery and Monte-Carlo paths therefore ran on zero scenarios —
nothing reached the §B6 promotion bar (WR>=55%, PF>=1.5, DD<=15% costs incl,
>=200 occ, >=2 symbols AND >=2 regimes), and nothing was lowered to
manufacture a promotion. The pre-repair generation of this phase (truncated
crypto series; 4 screen survivors SITR-dull-market-breakout / TY-04 /
LIE-channel-break / OP-breakout-momentum) is preserved VERBATIM under
`data/battery/quarantine_mixed_20261211/` — on the repaired full 24-month
series all four fail the same screen (pooled cost-adjusted expectancy <= 0),
an overfit-to-truncated-data artifact, retired at the screen stage.

Evidence: `data/battery/battery_report.json`, `data/battery/cells1.jsonl`
(2,321 committed cell records with per-cell trades sha256_12),
`data/battery/survivors.json`, `docs/reports/phase2b_*.md`,
`Learned4BookAfterBackTest.md`. The prior R6 round (below) remains retired
with its own evidence. `tests/test_validated.py` enforces that only promoted
rules ever vote or execute — the promoted set is currently EMPTY.

### Prior round — R6 (2026-12-06)

Outcome of the R1–R5 research execution: **no strategy is promoted yet.**
All 20 candidate rules extracted from the curriculum sources were backtested
on real historical data (89,732 committed rows: ECB FX daily 2004–2026,
Binance BTC/ETH daily+1h, PAXG gold-proxy daily) with MetaQuotes-Demo-typical
costs, walk-forward, ±20% perturbation and sub-period stability. None passed
the §10 bar; all are retired with verbatim reasons and committed evidence:

| rule | source | n | WR | PF | decision | evidence |
|---|---|---|---|---|---|---|
| RY-MA-CROSS-50-200 | Rayner (MA cross) | 317 | 21.1% | 0.507 | retired | cards/RY-MA-CROSS-50-200.md |
| TV-SUPERTREND-10-3 | TradingView (SuperTrend) | 2712 | 30.6% | 0.658 | retired | cards/TV-SUPERTREND-10-3.md |
| ICT-SWEEP-RECLAIM | ICT concepts | 2415 | 38.3% | 0.655 | retired | cards/ICT-SWEEP-RECLAIM.md |
| SMB-RANGEBREAK | SMB range-break PDF | 1715 | 41.6% | 0.808 | retired | cards/SMB-RANGEBREAK.md |
| MURPHY-ADX25 | Murphy (ADX gate) | 2348 | 34.3% | 0.891 | retired | cards/MURPHY-ADX25.md |
| QP-FX-MOM-12M | Quantpedia (FX momentum) | 267 mo | 43.8% | 0.85 | retired | cards/QP-FX-MOM-12M.md |
| ... (13 more) | — | — | — | — | retired | cards/ |

Full table: `learning/rules_registry.json` (single source of truth).
The 1,000,000+ trade battery: `docs/research/battery.md` (5,511,822 simulated
trades = 27,422 real replays + Monte Carlo resampling of committed evidence).
This is the expected, honest outcome: retail-published rules do not survive
honest costs and anti-overfit testing (doctrine §1.2). The pipeline will
promote rules the moment one passes — `tests/test_validated.py` enforces that
only promoted rules ever vote or execute.

## Promotion ladder

1. **Research / backtest** — every rule must survive the backtest battery with full costs.
2. **Paper** — ≥ 150 trades across ≥ 2 regimes; win rate ≥ 55%, PF ≥ 1.5, DD ≤ 15% (costs included).
3. **Live at 25% normal risk** for 2 weeks.
4. **Gradual scale-up** only if metrics hold.

Each step is gated. Full specification: [docs/promotion.md](docs/promotion.md).

## Learning

Pipeline: source → extract rule candidates → backtest each → promote / retire.

Seed sources: books (*Trading in the Zone*, *The New Trading for a Living*, *Technical Analysis of the Financial Markets*, *Market Wizards*, Al Brooks price action series, ICT/SMC core material); YouTube (Rayner Teo, SMB Capital, TradingView, Humbled Trader, ICT-related); sites (BabyPips, Quantpedia, CME education, broker education); free data (MT5 built-in history, Yahoo Finance, Stooq, Binance public data).

The skill learns **RULES** — never copies signals or claimed results. Full curriculum: [docs/curriculum.md](docs/curriculum.md).

## Signal ingestion

Telegram / YouTube / Instagram / X / web parsers feed a 20–100 source registry. Channel output is treated as **candidates only**: deduplicated, then passed through the full gate engine including G12 (own-backtest source validation). A channel signal is never executed on trust.

## Roadmap

- **v1** — forex majors + XAUUSD (paper + MT5 demo).
- **v1.1** — MT5 live behind the promotion ladder.
- **v2** — crypto adapters (Binance/Bybit) with funding-rate gates.
- Turbo mode stays **OFF by default**, with the warning that 1-minute high-leverage crypto scalps can erase a week of profit in one minute.

## Safety & secrets

- Credentials are provided **only** via a local, gitignored `.env` (see [.env.example](.env.example)). Never commit secrets.
- A pre-commit secret scanner (`scripts/secret_scan.py`) blocks commits containing secret-like patterns.
- `paper` is the default runtime mode; `live_mode` is false and `per_order_approval` is true in the shipped config.
- Kill-switch command halts all new orders and can flatten exposure (see risk-manager).
- Not-financial-advice: this is educational software. Most day traders lose money; do not trade with money you cannot afford to lose.

## License

MIT. Author: Dani-Devlop.

## 8. Intel + prediction feeds (Phase 2D-INTEL+, v9 F1)
`intel/` is stdlib-first (no third-party deps) and offline-testable:
```bash
python3 intel/intelprobe.py               # live probe all feeds -> probe_report_*.json
python3 -m pytest tests/test_intel.py -q  # offline parser/gating tests (fixtures)
python3 -c "import bootstrap; import evidence; print(evidence.evidence_bundle(['EURUSD']))"
```
- Registry `intel/feeds.json`: 33 feeds, tiers `live` / `key_off` / `blocked`
  with verbatim probe evidence for every blocked route. Dead feed => WAIT or
  cached+staleness-flag; nothing is ever fabricated.
- Live-tested (2026-12-11 probe, 200 OK): ForexFactory weekly calendar,
  CFTC TFF + disaggregated COT zips, Binance funding-rate history (measured
  8h funding), Cointelegraph RSS, Binance announcements, DeFiLlama (protocols +
  chain TVL), Etherscan keyless stats, Polymarket Gamma + CLOB, Kalshi public
  markets, Metaculus, Manifold, Deribit ticker. Blocked verbatim: MyFXBook 403,
  OANDA/SWFX DNS, CoinDesk/TheBlock/CryptoPanic 403, CoinGecko 401, mempool
  unreachable, Blockchair 430, PredictIt/CME-FedWatch/DVOL 403, premiumIndex 418
  (WAF; fallback = funding-history last record).
- Gate wiring (F4): `evidence.to_gate_extra()` feeds G6 (`news_blocked` from the
  REAL calendar; stale calendar never claims a clean window) and G11
  (positioning: FX = TFF leveraged-money weekly z / metals = disagg
  money-manager z / crypto = measured funding percentile). Per-gate reasons
  carry provenance. Hard blocks unchanged; WAIT/NO-TRADE stays first-class.
- Paid intel keys (FRED/CryptoPanic/WhaleAlert/Etherscan-watchlist) default OFF
  behind `config.intel.paid_keys_enabled`; absent key => honest WAIT.

## 9. 2B-EXT battery (v9 F5) — intel-gated re-run
```bash
python3 scripts/p2bext_battery.py --build-registry   # 422 intel-gated r2 variants
python3 scripts/p2bext_battery.py --stage 1          # screen w/ intel gates ACTIVE
python3 scripts/p2bext_battery.py --stage 2 --survivors data/battery/survivors_ext.json
```
r2 variants (`<id>__FGATE` crypto funding gate, `<id>__CGATE` FX/metals COT
gate) carry origin `agent_derived_intel` and cite the parent scenario + intel
artifacts. Crypto trades are cost-adjusted with MEASURED funding history
(positive-funding-only, conservative). Promotion bar UNCHANGED; honest zero
allowed; Monte Carlo counted separately, never summed with real replays.
