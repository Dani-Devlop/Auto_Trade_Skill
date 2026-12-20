# PHASE 3L (v33) — 3L_ID1..ID4 — DEEP MICROSTRUCTURE RESEARCH

Generated: 2026-12-20T09:40:30Z. Owner word: `DEEP MICROSTRUCTURE RESEARCH`.
Artifact `data/battery/v46_id_micro.json`; prereg
`docs/preregistration/v46_micro_prereg_id.json` sha16 **bfe07848fdf3c7fb**
committed BEFORE run (R13). 24 crypto h1 registry bases (12 BTCUSDT + 12
ETHUSDT, 3M IB1 mechanical rule) x 4 NEW families x 2 ks = **192 eligible**;
gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 192 + seed 1234.

## ID1 — MICROSTRUCTURE V2 (funding + liquidity families)

NEW families (zero overlap with 3M IB1 MA/MB/MC/MD/ME — novelty disclosed in
prereg, no gate re-shop, R10):
- NA funding_vol: std(21) of 8h funding obs, tercile of trailing-90 std window (hi/lo)
- NB fund_streak: >= 3 consecutive same-sign funding obs (pos/neg)
- NC amihud_slope: 7-bar slope of h1 Amihud |ret|/(c*v) (up/dn)
- ND liq_asym: down-bar vs up-bar Amihud asymmetry (sell_thin/buy_thin)

**Result: 0 BH-FDR survivors (HONEST ZERO — 0/192).** Message target "2+
enqueued" => **0 enqueued** (honest zero documented verbatim; Track AA NOT
created; no near-miss inflation — full per-variant legs in the artifact).

## ID2 — ORDER-FLOW IMBALANCE (research-only, sandbox taker store)

BTCUSDT taker-buy imbalance (2*taker_buy - vol)/vol at h1 aggregation,
n=8,863 hours: mean |imb| 0.906, share |imb|>0.1 = 1.0 (the ratio SATURATES —
m5 taker-buy fraction is nearly one-sided per hour; measurement property
disclosed), hourly autocorrelation ~0 (lag1 -0.043, lag2 -0.003, lag3 +0.035,
lag6 +0.008, lag12 +0.008). **No exploitable 1h persistence** — research-only,
never staged (device stores carry NO taker columns; disclosed).

## ID3 — LIQUIDITY PREMIA

Covered by NC (Amihud slope) + ND (directional asymmetry) eligibility runs —
both honest-zero under the frozen gates. Amihud construction |ret|/(c*v) is
klines-computable (device-computable, R45) — the failures are gate failures,
not computability failures.

## ID4 — REGIME-MICROSTRUCTURE INTERACTION (research-only)

Funding-tercile x ADX-regime descriptive table (9 cells BTCUSDT, ETHUSDT
cells in artifact; min n>=20). Descriptive only — no gate, no variants.

## Computability disclosures (verbatim from prereg)

- Eligible families use ONLY the in-repo funding file + klines c/v (R45 OK).
- **OBI depth + TRUE funding term-structure: NOT computable** (no depth
  snapshots; single-tenor perp funding only) — research-only disclosures.
- Taker store is sandbox-only — profile descriptive, NEVER staged.

No orders; counters EXACT 8,125,655 / fwd_demo=0 untouched; pass-set=0.
