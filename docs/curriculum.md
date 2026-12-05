# Learning Curriculum

The skill learns **RULES, never signals and never claimed results**. Every rule candidate must survive the skill's own backtests with full costs before it can influence a decision. External performance claims are treated as marketing until reproduced locally.

## Pipeline

```
source → extract rule candidates → backtest each → promote / retire
```

1. **Source ingestion.** Content is collected from the seed sources below.
2. **Rule candidate extraction.** The learning module converts narratives into machine-checkable rule candidates in the rule format below.
3. **Backtest each candidate.** The backtest-engine evaluates every candidate with the full cost model (spread, commission, swap, slippage, funding), walk-forward splits, Monte Carlo perturbation, and the anti-overfit battery. A candidate needs a **minimum of 200 occurrences** in history before its statistics are considered meaningful.
4. **Promote / retire.** Candidates whose metrics hold across regimes are promoted into the strategy library as evidence or voting strategies; the rest are retired with their report card kept in the journal.

Minimum 200 occurrences per rule, per backtest, is a hard requirement — no rule is promoted on a handful of historical examples.

## Inputs

| Input type | How it enters the pipeline |
| --- | --- |
| YouTube transcripts | Transcript pipeline downloads/parses captions of educational videos (setup walkthroughs, risk lectures); described setups become rule candidates |
| Book summaries | Structured chapter summaries of the trading books below; rules of thumb become conditions with parameters |
| Channel / site posts | Published written breakdowns from registered channels and education sites |
| Chart-image review | Public chart images from free chart sites are reviewed as **supporting evidence only** — they corroborate zone definitions and context but never by themselves justify a promoted rule |

## Seed sources

| Category | Sources |
| --- | --- |
| Books | Trading in the Zone; The New Trading for a Living; Technical Analysis of the Financial Markets; Market Wizards; Al Brooks price action series; ICT/SMC core material |
| YouTube | Rayner Teo; SMB Capital; TradingView; Humbled Trader; ICT-related channels |
| Sites | BabyPips; Quantpedia; CME education; broker education pages |
| Free data | MT5 built-in history; Yahoo Finance; Stooq; Binance public data |

All listed sources are publicly available educational material. The pipeline reads and backtests them; it does not redistribute copyrighted content — it stores extracted, machine-readable rules and its own test results.

## Free historical data sources

- **MT5 built-in history** — the terminal's own downloadable history for forex majors and XAUUSD.
- **Yahoo Finance** — free OHLCV downloads for many instruments.
- **Stooq** — free CSV daily/intraday historical data.
- **Binance public data** — public klines endpoints for crypto (phase 2; funding-rate gates apply).

Adapters normalize everything into the shared `Candle` model (`common/models.py`) so backtests are source-agnostic.

## Rule format

Every learned rule is stored in a machine-checkable, testable format:

```
IF <condition> THEN <action> WITH <params>
```

Example shape (illustrative only):

```
IF regime == "uptrend" AND pullback_into_demand_D1 AND engulfing_H1
THEN bracket_entry_long
WITH stop=below_zone_low, tp=3R, max_hold=48h
```

Rules carry provenance (source, extraction date), the backtest report card, and the regimes they were validated on.

## Retirement criteria

A promoted rule is retired when either condition holds:

- **Profit factor < 1.0 over a rolling window of 100 trades** (costs included) — the rule no longer pays for its friction.
- **Drawdown breach** — the rule's contribution pushes the account into the drawdown de-risk ladder beyond its tolerance.

Retired rules are kept in the journal with their full history so they can be re-tested later under different regimes; retirement is reversible only through a fresh backtest pass.

## Drift detection

The journal runs rolling drift detection on live and paper results: when a rule's recent rolling statistics (win rate, PF, average R) degrade relative to its backtest baseline, the rule is flagged, its votes are down-weighted, and a review is scheduled. Persistent drift leads to the retirement criteria above. This keeps the strategy library honest as markets change.
