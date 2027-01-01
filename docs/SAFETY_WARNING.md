# SAFETY WARNING — READ THIS BEFORE USING Auto_Trade_Skill

**Status: EXPERIMENTAL RESEARCH SOFTWARE IN DEMO/PAPER TESTING. NOT READY FOR REAL-MONEY TRADING.**

**HIGH RISK OF LOSING MONEY — DO NOT CONNECT REAL FUNDS. DO NOT USE FOR LIVE TRADING.**

This document is the full, authoritative safety disclaimer for this repository. It is linked
from the warning banner at the top of `README.md` and must never be removed or weakened.

## 1. What this project is

Auto_Trade_Skill is an experimental, open-source (MIT) research project that studies
rule-based and machine-assisted trading strategies. It runs in three modes:

- **Backtest / replay** — historical simulations of candidate rules.
- **Paper** — simulated order placement against live data (no broker involvement).
- **Demo** — orders routed to a broker **demo/test account** with tiny fixed size
  (maximum 0.01 lots) and multiple hard safeguards.

All three modes are simulations or demo-account exercises. **None of them involves real
money, and none of them is a validated trading system.**

## 2. Capital-loss risk

Trading foreign exchange, metals, indices, and cryptocurrencies carries a **high risk of
losing money**. Leveraged instruments can lose more than their notional movement suggests;
slippage, gaps, spreads, financing costs, and outages can turn a modeled profit into a real
loss. Most retail day traders lose money. **Do not connect real funds to this project. Do
not use it for live trading.**

## 3. No validated live edge

As of the latest honest status:

| item | status |
|---|---|
| Historical replay evidence | 8,125,655 replay trades — honest zero (no strategy passed the promotion bar) |
| Forward / demo fills | fwd_demo = 0 (first-confirm ABSENT; campaign time-bound) |
| Portfolio verdict | REFUSE (p_ruin ≈ 0.9 at heat cap) — CAPITAL locked |
| Rubric | 77.0 (honest, no inflation) |
| LIVE mode | HARD-LOCKED (rc=7); enabling it requires an explicit owner authorization word |

Historical or simulated performance has **limited inherent value**: it is modeled, may
contain data or methodology errors, and does not predict future results.

## 4. Live-gate chain (why live is off)

LIVE trading is blocked by an independent chain; removing any single link is insufficient:

1. **rc=7 hard lock** — live-order code paths exit with error 7 unless explicitly unlocked.
2. **Owner authorization word** — a separate, explicit human decision is required.
3. **First-confirm** — a strategy must pass a pre-registered forward confirmation campaign.
4. **Portfolio verdict** — the risk portfolio must pass ruin/stress gates (currently REFUSE).

## 5. Not financial advice

Nothing in this repository — code, documents, dashboards, metrics, or messages — is
financial advice, a solicitation, or a recommendation to buy or sell any instrument. The
project is built to demonstrate disciplined process (analysis, gating, costing, sizing,
journaling), not to promise profit.

## 6. No warranties

The software is provided "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
PURPOSE AND NON-INFRINGEMENT. Use at your own risk. See the MIT license in `LICENSE`.

## 7. If you choose to experiment anyway

- Use only demo/paper accounts. Keep the 0.01-lot cap and every safeguard enabled.
- Assume any strategy can stop working tomorrow; assume any dataset can be wrong.
- Never risk money you cannot afford to lose entirely.
