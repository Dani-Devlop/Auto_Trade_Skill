# 3J IC2 — MICROSTRUCTURE DEEP (research-only)

generated_utc: 2026-12-19T16:10:00Z. Prereg v383j_micro_prereg_ic2.json committed BEFORE run
(R13). RESEARCH-ONLY disclosed UP FRONT: crypto is NOT wired to the battery engine; NO enqueue
from this study; taker buy-share is a PROXY for order-flow imbalance (true OBI not in store).

## Findings (deterministic, seed 20261219, 1000 shuffles, BH q=0.10 over ALL trials)

1. **Taker imbalance persistence — REAL**: pooled ACF1 0.165030 (BTCUSDT) / 0.170979 (ETHUSDT)
   over 210,504 m5 bars each (2024-01..2025-12) — both PASS the pre-declared |ACF1|>=0.15 gate.
2. **Naive 5m threshold signal — DOES NOT SURVIVE COSTS**: gross mean +0.0604 bps (BTC) /
   -0.0006 bps (ETH) at the pre-declared thresholds (x>=0.60 long, x<=0.40 short), hit rates
   0.486/0.481; net-of-cost -9.94/-10.00 bps at the 10bp round-trip hurdle -> **0 BH-FDR
   survivors over ALL 48 symbol-month trials + 2 pooled**. Honest: order-flow persistence is a
   microstructure fact, not a tradable edge at this horizon/cost model.
3. **Funding persistence — 10/10 symbols PASS** |ACF1|>=0.2 (2400 8h points each through
   2026-12-11): funding regimes are highly persistent (mean 8h rates 0.019-0.556 bp).
4. **Funding premia — corr gate FAILS**: corr(funding_t, next-8h return) on the 1,365-bucket
   overlap window (2024-10..2025-12): BTC -0.0031 (p 0.317), ETH -0.0175 (p 0.496) — no
   exploitable 8h carry-return relation on committed data.

## Mechanical fix disclosure

Two join bugs fixed and committed BEFORE results existed (zero results had been written):
bucket-index -> bucket-start-ts for the funding stamp join; positional px indexing. Disclosed
verbatim in the ledger; prereg semantics unchanged.

## Path forward (no owner word spent)

Positive persistence findings (taker ACF, funding ACF) are candidate surfaces for a FUTURE
prereg (e.g., funding-signed carry filter on FX/perp instruments, or taker-imbalance features
inside a wired crypto collector) — requires collector/executor extension + owner authorization
(AUTHORIZE NEW HYPOTHESIS / collector extension precedent v43 EA1). NOT enacted this cycle.

Artifact: data/battery/v383j_ic2_micro.json (committed).
