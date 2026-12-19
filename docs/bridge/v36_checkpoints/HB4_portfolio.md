# HB4 — PORTFOLIO OPTIMIZATION (PHASE 3K v36k) — CYCLE-1 RESULTS

- Status: RUN COMPLETE — BUILD-ONLY, **LOCKED (R53/R58)** until CONNECT MT5 AND pass-set>0.
- Prereg (committed BEFORE run): `docs/preregistration/v36k_portfolio_rule_hb4.json` @ a785bc7
- Code: `scripts/v36k_portfolio_optimize.py` (rc=7 guard active) — results `data/battery/v36k_portfolio_results.json`
- Supersedes-extends v45.1 GB4: v45 ruin-budget rule carried VERBATIM (P(DD≥15%)<1% bootstrap, halving to 0.5% floor); NEW weight schemes added per owner word.

## Universe + clustering (deterministic, seed 20261219)

- 54 daily net-R series: 38 HB1 config pools (HISTORICAL_HB1_RECOMPUTE) + 15 forward per-trade ledgers (AF4 format) + 1 shadow MOCK (R52).
- 621 pairs with Pearson rho (810 excluded below the 20-overlap-day rule, v45 verbatim).
- Union-find clusters at |rho|≥0.50: **21 clusters, 5 multi-member** (multi-member = correlation structure exists among same-symbol/same-family configs, e.g. V2CFG-m15-long pool of 18).

## Four weight schemes (verbatim outcomes, demonstration pools)

| scheme | outcome across 21 clusters |
|---|---|
| equal-risk (v45) | 19/21 NOT_LIVEABLE at 0.5% floor (p_ruin 0.97–1.00); 2 accepted at halved heats (0.0075 / 0.015, p_ruin 0.0) |
| risk-parity | same pattern; accepted heats 0.015 on the two small clusters |
| mean-variance (λ=2, long-only, cap 0.5, projected gradient — prereg-declared approximation) | same pattern; 2 clusters zero-weights |
| quarter-Kelly (f*=μ_d/σ²_d, μ≤0→0) | below_floor_no_position on 19/21 (negative daily μ — Kelly correctly refuses); accepted 0.005716 on one cluster |

## Honest caveats (mandatory reading)

1. **Everything here is DEMONSTRATION-ONLY on HISTORICAL candidate pools — NOT investable.** The two "accepted" clusters (C19/C20 = X2CFG-london-h1/h4 long/short members) FAILED the HB1 mining gates (G1 single-symbol pattern); a ruin-bootstrap acceptance does NOT promote them (R25/R45). They are excluded from any enqueue.
2. p_ruin=0.0 on the two accepted clusters is a sparse-matrix bootstrap artifact (most union days carry 0 R; DD rarely crosses 15% at halved heat). The rule's own floor/halving logic is what matters; treat 0.0 as "below bootstrap resolution".
3. Forward-ledger gate: 15 ledgers × 0–2 trades each → `insufficient_days` — the investable-candidate view continues to be NOT_LIVEABLE (v45 GB4 verdict stands: portfolio sizing refuses on insufficient evidence).
4. LOCKED: weights are a document + JSON state. Application requires owner word CONNECT MT5 (R53/R58) AND ≥1 candidate pass-set>0. rc=7 guard refuses ATS_ALLOW_REAL_ORDERS.

## Honesty

No orders (R1/R52); forward counters untouched; nothing summed with 8,125,655; deterministic formulas per prereg; v45 halving rule unchanged (R10).
