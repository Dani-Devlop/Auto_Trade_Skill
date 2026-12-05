# Gate Engine Specification (G1–G12)

Every candidate decision passes through the gate engine before risk and sizing are applied. The engine produces one of three statuses — `PASS`, `WAIT`, or `BLOCK` — always with per-gate reasons. Hard blocks are non-overridable by the AI.

## Gate table

| ID | Question | Inputs | Pass condition | Fail semantics |
| --- | --- | --- | --- | --- |
| G1 | Does regime and trend alignment support the direction? | market-regime output (trend/bias/range, EMA stack, ATR), chart-surgery bias per timeframe | Direction aligns with regime on the entry timeframe and higher timeframes do not contradict | Soft fail (counts toward threshold); contributes to WAIT |
| G2 | Is setup quality and zone confluence sufficient? | Zones from chart-surgery (kind, timeframe, hit probability) | Entry sits at/within a well-defined zone (supply/demand/OB/FVG/SR/liquidity) with clean invalidation | Soft fail |
| G3 | Do multiple timeframes agree (W1 → M1)? | Top-down ladder bias | No higher-timeframe contradiction; at least two timeframes aligned with the direction | Soft fail |
| G4 | Is R:R ≥ user minimum with a logical stop? | Entry, stop, target; user `min_rr` (default 3:1) | Computed R:R ≥ user minimum AND the stop sits beyond a logical invalidation level | **Hard block** when R:R is below the user minimum |
| G5 | Is the trade cost-feasible? | `common/costs.py` estimate (spread, commission, swap, slippage, funding), notional, margin, leverage | EV after costs > 2x total costs; notional ≥ broker minimum; margin within effective-leverage cap; crypto funding included | **Hard block** for EV/margin/leverage cost-infeasibility; a single entry below broker-minimum notional is a **soft G5 fail** dropped by the allocator (see below) |
| G6 | Is there a blocked news/event window? | Economic calendar (scheduler) | No high-impact event inside the blocked window around the trade | **Hard block** when inside a blocked news window |
| G7 | Is session and liquidity quality acceptable? | Session map, spread estimate, style (day/swing/scalp/hybrid) | Trade falls inside a session with adequate liquidity and acceptable spread | Soft fail |
| G8 | Are correlation and total exposure within caps? | Open positions, correlation table, exposure totals | No over-correlated concurrent exposure; totals within caps | Soft fail (candidate skipped this cycle) |
| G9 | Do enough strategies agree? | Strategy votes from strategy-library | Consensus ≥ `min_strategy_consensus` (default 2) in the same direction | Soft fail |
| G10 | Does the trade fit money management? | Risk budget, open risk, sizing feasibility | Position can be sized within the risk lock and layering is feasible | Soft fail |
| G11 | Does sentiment/positioning contradict the trade? | Sentiment/positioning data when available | Neutral when data is absent (pass with note); must not contradict the direction when present | Soft fail when present and contradicting |
| G12 | Is the external source validated? (external signals only) | `SourceRecord`: own backtest of the source's signal history | G12 score ≥ `source_min_g12_score` (default 0.6) | External candidate rejected — external candidates can never proceed without G12 |

## EV formula and G5 feasibility

```
EV = p * (RR * risk) - (1 - p) * risk - costs
```

- `p` — probability of hitting target before stop (from zone hit probability and confluence).
- `RR` — reward-to-risk ratio of the bracket.
- `risk` — dollar risk of the entry (risk × share for layered entries).
- `costs` — full round-trip cost model: spread + commission + swap + slippage (+ funding for crypto).

**G5 pass condition: EV after costs > 2 × total costs.** This is the doctrine "costs everywhere": a trade that merely breaks even after costs is not good enough; the expected profit must exceed twice the estimated cost friction. Implementation: `common/costs.py::expected_value` returns the feasibility verdict used by gate-engine, money-manager, backtest-engine, and execution.

## Margin and notional conditions (G5)

1. **Notional floor:** each order's notional must be ≥ `broker_min_notional` (e.g., $1.40).
2. **Margin check:** margin = notional / leverage. Required margin is computed at the **effective leverage cap** (default 10x), not at the broker's advertised leverage. Margin used must fit within available funds.
3. **Effective leverage cap:** total open notional / equity must stay ≤ the user cap (default 10x), even when the broker offers 1:100 or higher.
4. **Crypto funding:** mandatory funding costs are included in the cost model for crypto candidates.
5. **Balance floor:** the account balance must be above broker minimums to open anything at all.

## Soft vs hard failure

A **single entry whose notional falls below the broker minimum** is a **soft G5 gate fail**: the gate-engine records the failure with its reason, and the **allocator (money-manager) drops the candidate** later when ranking and allocating. This is not a hard block — Example A's S4 (notional $1.25 < $1.40) is dropped this way while the remaining candidates are allocated.

By contrast, **cost-infeasibility on EV, margin, or leverage grounds is a hard block** (Example C: EV after costs −$1.20 ≤ 2x costs ($22.80) → BLOCK).

## Hard blocks (non-overridable by the AI)

- daily/weekly limit active
- cooldown active
- blocked news window
- R:R below user min
- cost-infeasibility (EV/margin/leverage)
- risk-cap breach
- balance below broker minimums

When any hard block is active, the decision is `BLOCK` regardless of gate scores. No user preference, personality setting, or AI reasoning can override a hard block.

## Pass rules per strictness

Thresholds are counted over G1–G11 (11 gates). G12 is an additional, always-required gate for external candidates.

| Strictness | Self setups (min passed of G1–G11) | External sources (min passed of G1–G11 + G12) |
| --- | --- | --- |
| Relaxed | ≥ 7 of 11 | ≥ 8 of 11 **and** G12 |
| Standard (default) | ≥ 8 of 11 | ≥ 9 of 11 **and** G12 |
| Strict | ≥ 10 of 11 | ≥ 11 of 11 **and** G12 |

- External candidates **always** require G12, in every strictness level.
- `config.example.json` ships standard: `gate_thresholds = {"self_min_passed": 8, "external_min_passed": 9, "require_g12_external": true}`.

## Outputs

| Status | Meaning |
| --- | --- |
| `PASS` | Hard blocks clean AND passed gates meet the strictness threshold → candidate proceeds to risk-manager / money-manager |
| `WAIT` | Hard blocks clean but passed gates below the threshold → no trade now; candidate is logged and may be re-evaluated |
| `BLOCK` | At least one hard block active, or disqualifying soft fails → candidate refused with reasons |

Every decision carries per-gate scores and human-readable reasons (`Decision.to_dict()` in `common/models.py`), and every candidate — PASS, WAIT, or BLOCK — is journaled.

## G12 scoring

G12 validates an external signal source by running the skill's **own** backtest over that source's signal history — never by trusting the source's claimed results.

```
score = 0.6 * win_rate + 0.4 * min(PF / 2, 1)
```

- `win_rate` — fraction of the source's historical signals that hit target before stop, measured by our own backtest with full costs.
- `PF` — profit factor (gross profit / gross loss) of the same history.
- `min(PF / 2, 1)` — the PF term saturates at PF ≥ 2.
- **Small-history penalty:** when the source's history contains fewer than 20 signals, the score is **penalized 50%**.
- **Default minimum score:** 0.6 (`source_min_g12_score`).
- **Live track-record updates:** as the source emits live signals that the skill follows to completion, the rolling track record updates — decay/grow with outcomes — so a source's score drifts down after poor results and up after good ones. A source that decays below the minimum is disabled for new candidates.
