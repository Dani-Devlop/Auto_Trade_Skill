# 01 — Capital allocation plan (BUILD-ONLY)

## Sizing model

Fixed-fractional risk sizing, identical to the pre-registered engine semantics
(executor RISK stays 0.01 for trade-selection basis per Amendment A; the
SIZING/equity walk rung is the pre-registered 0.10% ladder for forward
evidence). The shadow-demo engine (GB1) runs the DEMO sizing plan:

- risk_frac = 0.0025 (0.25% of current equity risked per trade) — the demo
  sizing rung documented in scripts/v45_shadow_engine.py and mirrored by the
  executor's recompute-only equity walk at its own pre-registered rung.
- Position size = risk_usd / stop_distance, where risk_usd = equity * 0.0025
  and stop_distance is the engine's own risk_ret (carried verbatim from the
  signal; the shadow engine never invents stops).
- Account base: DEMO_EQUITY = 3000.0 USD (matches the real demo account
  balance observed in broker_spread_snapshots.jsonl ACCOUNT snapshots:
  balance 3000.0, server MetaQuotes-Demo — committed artifact).

## Why 0.25% for demo

The 0.25% rung keeps the demo P&L curve on the same order of magnitude as the
0.10% pre-registered forward rung while leaving headroom for spread/slippage
modeling differences to be visible without hitting the 15% ruin gate on noise
alone. It is a simulation choice for the shadow/demo namespace ONLY; it does
NOT change any pre-registered forward constant (R10: no bar lowering; R16: ops
locked; prereg SHAs unchanged).

## Escalation ladder (locked to owner words)

| Stage | Sizing | Requires |
| --- | --- | --- |
| Shadow-demo (GB1) | 0.25% simulated | AUTHORIZE SHADOW-DEMO (given) |
| Real demo execution | 0.25% real demo orders | pass-set>0 + owner word CONNECT MT5 |
| Live micro | the pre-registered 0.10% rung | full promotion bar + CONNECT LIVE |
| Autonomous live | same rung | owner word AUTONOMOUS LIVE only |

No stage can be skipped; R11 requires demo before live; R25 requires the
promotion dossier + explicit owner word; the historical 8,125,655 replays are
never summed with forward or demo counters (never_summed).

## Portfolio overlay

Cross-track allocation follows the v45.1 GB4 portfolio pre-registration
(correlation-aware weights + ruin budget, committed separately). Until a
validated set exists, the default is the executor's own LIMITS caps
(3 concurrent symbols, 7 entries/day), which bound concentration mechanically.
