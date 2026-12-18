# v40 BA6 — PORTFOLIO TAILS (checkpoint, LOCKED research artifact)

- Artifact `data/battery/v40_ba6_tails.json`; script `scripts/v40_ba6_tails.py`. Method frozen in-script: t-copula (Kendall-tau rho inversion, df by closed-form pseudo-LL grid), analytic t-copula tail dependence; correlated ruin MC (Gaussian copula over per-trade R streams from R36 ledgers); bagged min-CVaR(5%) grid, cap 0.35/track; fractional Kelly f*=mu/var capped 0.25. Seed 1234.

## Tail dependence (daily log returns 2024-2025)
| pair | pearson | Kendall tau | t-copula rho | df | lambda (joint-crash) |
|---|---|---|---|---|---|
| XAUUSD-XAGUSD | 0.703 | 0.504 | 0.711 | 6 | **0.313** |
| XAUUSD-EURUSD | 0.337 | 0.209 | 0.323 | 5 | 0.130 |
| XAUUSD-CHFJPY | -0.025 | -0.037 | -0.059 | 30 | 0.000 |
| XAGUSD-CHFJPY | 0.027 | 0.033 | 0.051 | 30 | 0.000 |
| BTCUSDT-ETHUSDT | 0.845 | 0.658 | 0.859 | 5 | **0.525** |
| XAGUSD-EURUSD | 0.221 | 0.167 | 0.259 | 10 | 0.027 |

- **Reading**: metals crash TOGETHER (lambda 0.31 — a 1-in-1000 XAU crash day has ~31% probability of a simultaneous XAG crash tail) — XAU/XAG tracks are NOT diversifiers of each other. CHFJPY/EURUSD legs are near-zero-tail diversifiers vs metals. BTC-ETH tail dependence is extreme (0.53) — crypto book would need independent sizing.

## Correlated ruin MC (20k paths x 250 trades, 6 concurrent counted tracks, equal 0.35x exposure at RUNG 0.001 basis)
- **Ruin probability (equity < 50%): 0.0000** (0 of 20,000 paths)
- Worst drawdown: p50 16.66%, p95 19.88% — the concurrent-book worst case stays < 20% DD at current rung exposures, EVEN with same-symbol rho=0.9 and XAU-XAG tail-lambda dependence injected.
- Caveat: R streams are the OBSERVED ledgers (n=1..11) — the A/E negative streams dominate the left tail today; a book of POSITIVE-expectancy tracks would need re-simulation.

## Allocation + Kelly (LOCKED, research-only, estimation-error dominated)
- Min-CVaR(5%) weights put 46% on TRACKK-001 — driven by its single +4.88R trade: **single-trade distortion, disclosed**; equal-weights CVaR 0.476 vs "best" -0.433 is noise, not signal.
- Fractional Kelly: 0.0 for every track at observed forward effects (mu<=0 or n<5) — Kelly machinery refuses to size any counted track today, consistent with BA5 (all candidates underpowered/negative).
- **Owner takeaway**: diversification across symbols helps (CHFJPY/EURUSD zero-tail vs metals), but the XAU/XAG concentration of the current book means the metals lambda 0.31 must be treated as ONE risk unit, not two. No executor change (R16); sizing forks remain gated by owner words.
