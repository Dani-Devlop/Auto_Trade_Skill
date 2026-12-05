# Money Management Specification

The money-manager turns PASS candidates into concrete, sized bracket orders. Doctrine: rank by economics after costs, layer into strength, keep every order feasible, and de-risk as drawdown grows.

## Ranking metric

Candidates are ranked by **EV after costs per $ risked**:

```
rank_score = (p * (RR * risk) - (1 - p) * risk - costs) / risk
```

The best-ranked symbol receives the deepest allocation; lower-ranked symbols receive lighter allocations. Infeasible candidates (e.g., a single entry whose notional would fall below the broker minimum) are dropped here — a soft G5 gate fail resolved by the allocator, not a hard block.

## Layer share policy (v1)

Layer shares are distributed over the tradeable zones identified by chart surgery, with the **largest share placed at the highest-probability zone**:

| Tradeable zones | Layer shares (v1) |
| --- | --- |
| 3 | [40%, 35%, 25%] |
| 2 | [55%, 45%] |
| 1 | [100%] |

- The best symbol may take **2–3 layered entries**; other symbols take **1 entry**.
- **Minimum 2 layers when capital allows** for the top-ranked symbol (the layered shape is the default plan, not an exception).
- Each layer carries its own stop distance derived from its own zone, so layers stagger entries into the same idea at different prices/probabilities.

## Sizing

```
per_layer_risk = account_balance * risk_per_trade_pct * layer_share * kelly_scaler
```

- **Fixed-fractional base:** the user's risk per trade (default **1%**).
- **Half-Kelly scaler:** computed from the candidate's edge (win probability and R:R) using half-Kelly, **clamped to [0.5, 2.0]**, and **always ≤ the user risk lock** — the scaler may reduce but never exceed the user's configured risk percentage.
- **Effective leverage cap:** total open notional / equity stays ≤ the user cap (default 10x), regardless of broker leverage.
- Example: a $5 account at 1% risks $0.05/trade; three layers at 40%/35%/25% risk $0.0200/$0.0175/$0.0125.

## Independent per-layer brackets

Every layer is an **independent bracket order** with its own stop-loss and take-profit:

- Layer 1 (highest probability zone): tightest stop, highest hit probability.
- Deeper layers: wider stops, lower zone probabilities, each still satisfying G4 (R:R ≥ user minimum) and G5 (EV after costs > 2x layer costs).
- A layer fills only if its zone is reached; unfilled layers never widen the average entry beyond plan.
- No averaging down: a stopped-out layer is not re-added at a worse price.

## Tiny-account rule

**Prefer fewer feasible orders over many infeasible ones.** When the account is small relative to broker minimum notional and margin rules (Example A: $5 account, $1.40 min notional), the allocator drops candidates whose entries cannot clear the floor and concentrates the risk budget on the feasible top-ranked candidates rather than fragmenting into sub-minimum orders.

## Drawdown de-risk ladder (default cap 15%)

| Drawdown | Action |
| --- | --- |
| ≥ 9% (60% of the 15% cap) | **Halve** the size of all new trades |
| ≥ 15% (at cap) | **Pause** all new trades |
| Recovery | Resume at **50% size** until equity > 90% of the pre-drawdown peak |

The ladder is enforced by the risk-manager; the money-manager applies the resulting size multiplier.

## Concurrent-trades accounting

- Layered brackets on **one symbol count as one concurrent trade** — three layer brackets on S1 consume one of the 4 slots, not three.
- The hard cap of **4** counts **distinct symbols with open positions**.
- Within the cap, the AI decides how many symbols to trade per cycle (onboarding question 8: AI decides, hard cap 4).

## Example A allocation (asserted by offline tests)

Setup: $5 account, risk 1% = $0.05/trade, broker min notional $1.40, effective leverage cap 10x, round-trip cost model 0.4% of notional.

Candidate ranking by cost-adjusted EV per $ risked: S1 2.07 > S2 1.73 > S3 1.50 > S4 (infeasible, dropped: notional $1.25 < $1.40).

S1 (top-ranked) receives 3 layered entries — 40% / 35% / 25% of the $0.05 risk budget:

| Layer | Share | Risk ($) | Stop distance | Notional ($) | Zone hit prob | RR | EV after costs ($) | 2x layer costs ($) | G5 check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 40% | 0.0200 | 0.5% | 4.00 | ~70% | 5:1 | 0.048 | 0.032 | pass |
| 2 | 35% | 0.0175 | 0.6% | 2.92 | ~60% | 5:1 | 0.034 | 0.023 | pass |
| 3 | 25% | 0.0125 | 0.7% | 1.79 | ~55% | 5:1 | 0.022 | 0.014 | pass |

- Notional = risk / stop distance (e.g., layer 1: $0.0200 / 0.005 = $4.00).
- Every layer's notional clears the $1.40 broker minimum.
- Each layer EV after costs > 2x that layer's costs.
- S2 and S3 receive **1 entry each**; the $0.05 daily risk budget is respected in total.
- S4 is dropped by the allocator: its single entry would carry notional $1.25 < $1.40 (soft G5 fail).
- A separate candidate with a $0.30 target and $0.70 total costs was REFUSED by G5 at the gate stage (EV after costs −$0.52, hard block) and therefore never reaches the allocator.
