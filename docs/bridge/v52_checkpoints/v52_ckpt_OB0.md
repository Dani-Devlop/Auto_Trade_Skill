# PHASE 5A (v52) OB0 — ON-CHAIN FAMILY PREREG + MINING STATUS (R45 precedent)

Prereg committed BEFORE any run: `data/preregistration/v52_onchain_family_prereg.json`.

## Verbatim honest status: BLOCKED-FEATURE → 0 variants evaluated today
- on-chain features began accruing **2026-12-26T10:13:57Z** (~0.5h history at prereg);
- publicnode archive `eth_call` at ANY historical block returns **403 Forbidden**
  (tested 1h/6h/24h/72h/168h/720h — verbatim probe) → NO honest backfill;
- HL whale positions are snapshot-only (no keyless history endpoint);
- → mining evaluates **0 variants today**: this is a zero OF EVALUATION (no
  variant tested), NOT a tested-and-failed zero (disclosed verbatim, R202).
- Mining runs when feature history ≥ base horizon; BH-FDR alpha 0.05 across the
  32 declared candidates (4 conditions C1-C4 × 4 ks × 2 bases) at that time.

## Family declaration (frozen)
- Bases: V10-000611 + V10-000612 (BTCUSDT h1 short lineage, Track X staged
  survivors, ONE lineage disclosed as 2 cells, no inflation).
- Conditions (deterministic, no learned weights, R15): C1 whale_net<0 (short-
  aligned), C2 whale net 1h-delta<0, C3 cex_btc_netflow_proxy>0 (sell-supply
  proxy, curated-2-wallet disclosure), C4 btc_burn_delta<=0 (absence condition).
- Gates FROZEN verbatim: n>=30/cell + FULL B6 (WR>=55% PF>=1.5 DD<=15% costs
  incl) + C3 PBO-aware + R14 rider + BH-FDR 0.05 + OOS purged/embargo (R199).
- Enqueue: ONLY BH-FDR survivors, own forward_start UNBOUND (lesson-26),
  never pre-applied (R50), never summed with historical 8,125,655.
- Crypto-only: no on-chain feature touches FX/metals/indices tracks.
