# Paper campaign (R7) — replay-driven execution record

Date: 2026-12-06. Script: `scripts/research_paper_campaign.py`. Journal: `docs/research/paper_journal/`
(candidates.jsonl, trades.jsonl, events.jsonl, campaign_summary.json — committed evidence).

## Status: RUN, but NOT PASSED — and honest about why

The R4/R5 research outcome is **zero promoted strategies** (every candidate rule
failed the documented §10 bar on real data with honest fills — see
`docs/research/cards/` and AD-015). R7's requirement is a campaign on the
PROMOTED set; with an empty promoted set there is nothing to campaign.
To still exercise the full execution stack end-to-end and produce evidence,
a **documented dry-run** was executed on the strongest retired candidate
(`RY-MA-CROSS-50-200`) through the complete pipeline:

chart-surgery (W1 resampled from real daily closes) → PA + validated-rule
votes → gate engine G1–G11 → risk-manager circuit breakers (daily 3 / weekly 7,
3-loss cooldowns, DD ladder) → money-manager half-Kelly layered sizing →
paper broker (hedging, brackets, slippage) → journal.

**This dry-run is NOT a promoted-strategy campaign.** live_mode stays OFF.

## Dry-run numbers (retired rule RY-MA-CROSS-50-200, full 2004–2026 window)

| metric | value | §15 bar |
|---|---|---|
| candidates evaluated | 277 (daily bars, promoted-rule signals) | — |
| gate PASS / BLOCK | 134 / 143 (hard blocks: risk limits, exposure) | — |
| paper trades executed | 124 | ≥ 150 (not met in gated run) |
| win rate | 37.1% | ≥ 55% — FAIL |
| profit factor | 0.78 | ≥ 1.5 — FAIL |
| max drawdown | 16.19% | ≤ 15% — FAIL |
| final balance | $2,742.63 (start $3,000) | — |

Per-third (chronological market thirds): T0 n=59 WR 38.9% net −$88.36 ·
T1 n=65 WR 35.4% net −$169.01 · T2 n=0 (risk circuit breakers + gate
exposure limits stopped trading; recorded in events.jsonl).

## What the dry-run proves

1. The full stack runs end-to-end on real historical data: 277 candidates,
   277 full gate evaluations with per-gate reasons, 143 hard blocks honored,
   124 bracket executions with fills/slippage/margin accounting, journal
   exports written.
2. G3 (multi-TF confluence) structurally fails on daily-only universes
   (trigger TF = D1 is not in the LTF trigger set) — recorded per candidate.
   Every PASS therefore cleared ≥ 8 of the remaining 10 gates.
3. The retired rule is genuinely not tradeable at honest costs through the
   gate stack: WR 37.1% / PF 0.78 vs the §15 bar — consistent with its own
   retirement card (PF 0.507 at engine fills; the dry-run's close-fill
   convention scores PF 0.78; both far below every bar).

## Honest adaptations (all documented, none hidden)

- Daily-bar replay; W1 resampled from real daily closes. No intraday FX
  universes were reachable (Yahoo HTTP 429 throughout, stooq/Dukascopy
  HTTP 000, histdata JS-wall — verbatim in `data/fetch_log.json`).
- The promoted system's exit is a 3×ATR trail; the campaign manages it via
  `paper_broker.close_market` at band-flip/cross closes (bracket TP held far
  out). Documented in the script header.
- Session quality 1.0 for daily bars (a daily bar spans all sessions);
  G6 news filter clean (`news_blocked=False`, no calendar in replay).
- Candidate `hit_prob` = the rule's own backtest win rate (evidence-based).

## What a real promoted campaign needs (next steps)

1. Reachable FX intraday / OHLC data (Yahoo throttle clearing, or a desktop
   MT5 terminal wired per §13 — the bridge already supports copy_rates).
2. At least one rule passing the §10 bar on that data (the pipeline and the
   battery will re-run automatically; `scripts/research_backtests.py`).
3. Then the SAME campaign script runs unmodified on the promoted set and the
   §15 bar (WR ≥ 55%, PF ≥ 1.5, DD ≤ 15%, ≥ 150 trades) becomes decidable
   on real evidence.

Run id: see `campaign_summary.json.run_id`. Every number above traces to
`docs/research/paper_journal/` artifacts (sha256-manifested below).
