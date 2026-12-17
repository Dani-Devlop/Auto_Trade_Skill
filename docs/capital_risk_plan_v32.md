# CAPITAL & RISK PLAN (v32.1 P8) — per-rung sizing, portfolio allocation, ruin budget
(feeds demo→live ONLY after promotion + owner words; paper rc=7 until then)

## 1. Sizing rungs (RISK per trade as % of equity)

| Rung | Equity hit per -1R | Worst measured be1r_t trade (-16.60R) | H2 MC P(DD≥15%) @019296-type tail | Verdict |
| --- | --- | --- | --- | --- |
| 0.10% (default) | 0.10% | 1.66% (trips 1% daily halt — intentional) | — (loss-dominated sample) | DEFAULT |
| 0.25% | 0.25% | 4.15% | 54% | only w/ ruin-gate PASS |
| 0.50% | 0.50% | 8.30% | 95.4% | NO (bar 15%) |
| 0.75% | 0.75% | 12.45% | 99.4% | NO |
| 1.00% | 1.00% | 16.60% | 99.9% | NO |

The MC sample is a RESEARCH losing cell (019296, C-track, never counts) — it demonstrates
the ladder's shape: rungs above 0.25% turn any non-elite sample into certain drawdown
breach. Ladder upgrades require the H2 ruin gate computed on the CANDIDATE'S OWN forward
npz at n≥30 (P(DD≥15%) < 1% is the working bar; <0.1% for >0.25% rungs).

## 2. Ruin budget (portfolio level)

- Daily halt: -1% equity day-loss → all engines pause (kill-switch armed design).
- Weekly soft stop: -3% → engines pause + owner notification + review.
- Absolute ruin line (paper-defined): -15% from peak → campaign ACCEPT_HONEST_ZERO review.
- Max concurrent open positions: 3 (D5 runbook); per-cell risk budget cap 1/3 of total
  until ≥3 validated edges (H6 corr-adjusted: |rho|≥0.5 pairs share one budget).

## 3. Portfolio allocation (only validated edges; H6 gate)

1. Candidate needs P1 CONFIRM + FULL B6 + C3 PBO + ruin-gate pass — THEN it enters the
   allocation pool with weight ∝ 1/σ_R (battery-OOS sigma; G cells pinned at first re-run).
2. Correlation adjustment: pairs with |rho|≥0.5 on forward trade overlap get a shared
   budget (v28.1 D3 measured 1/78 pairs ≥0.5 — structure currently healthy).
3. No portfolio rule was pre-registered this cycle (materiality leg failed in D3) —
   allocation above is the SIZING ceiling, not a leveraged overlay.

## 4. Demo → LIVE progression (R11; each step needs its owner word)

| Stage | Gate | Sizing |
| --- | --- | --- |
| paper (now) | rc=7, pass-set=0 | simulated 0.10% |
| demo (CONNECT MT5) | promotion dossier complete + kill-switch armed | 0.10% mirrored |
| demo soak | ≥2 weeks or ≥30 demo trades, journal clean | 0.10% |
| live (CONNECT LIVE) | owner word + pass-set>0 + all gates green | 0.10% fixed for first 100 live trades |
| autonomous (AUTONOMOUS LIVE) | owner word only | ladder unchanged |

## 5. Sizing disclosure

- be1r_t-family sizing uses MEASURED tail (worst -16.60R), not nominal 1R (C4).
- Track G cells: filter reduces trade count ~5x — per-trade risk stays at rung; total
  track exposure therefore ~5x lower than the base family (a risk feature, not a bug).
- All numbers here trace to: v32_h1_h2_monitor.json (MC), v28_d1/v28_d6 artifacts (tails),
  v28.1 C3/C4 checkpoint (rung math), v24_y2 cost model (bps).
