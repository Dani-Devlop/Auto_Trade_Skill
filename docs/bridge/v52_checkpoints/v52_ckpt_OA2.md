# PHASE 5A (v52) OA2 — ON-CHAIN FEATURE FAMILY (R202): registry + provenance

Feature store: `data/onchain/features_hourly.csv` (ts_utc, feature, symbol, value, source, unit).
Hourly cadence via supervisor program `v52_onchain` (added 10:22Z; pipeline_loop
children untouched — metatrader/pusher/pipeline uptimes preserved).

## Frozen feature registry (declared BEFORE any OB mining/consumption)
| feature | symbol | source | unit | semantics |
|---|---|---|---|---|
| cex_eth_stables_netflow_proxy(_usd) | ETH | publicnode eth_call USDT+USDC balance delta over curated wallets | USD | + = INTO wallets (proxy for inflow/deposit) |
| cex_eth_native_netflow_proxy | ETH | eth_getBalance delta (curated) | ETH | same, native ETH |
| cex_btc_netflow_proxy(_usd) | BTC | mempool.space chain-balance delta (curated) | BTC/USD | same |
| eth_burn_balance / eth_burn_delta | BURN-DEAD/BURN-ZERO | publicnode | ETH | supply-shock proxy |
| btc_burn_balance / btc_burn_delta | BTC | mempool.space | BTC | supply-shock proxy |
| hl_whale_longs / hl_whale_shorts | per coin | clearinghouseState sum, signed via szi | USD | whale positioning |
| hl_whale_net / hl_whale_lsratio | per coin | derived | USD/ratio | net whale lean |
| hl_whale_count | per coin | derived | count | participation breadth |
| hl_whale_gross_delta_1h | per coin | derived | USD | 1h accumulation/flush delta |

First-run samples (verbatim): eth_burn 12643.2115 (dead) + 14158.4885 (zero) ETH;
btc_burn 809.8441 BTC; cex_eth_stables delta +4013.08 USD; whale shorts dominant
in first snapshot (e.g. kPEPE shorts $693,582 vs longs $1,514; ADA shorts $287,290).

## Honesty boundaries (R202)
- "exchange net-flow" = CURATED-SUBSET BALANCE-DELTA PROXY over 4 ETH + 2 BTC
  community-labeled wallets (labels UNVERIFIED-HERE) — NOT complete exchange flow.
- whale net/longs/shorts = top-60 leaderboard scan; vault-like zero-margin
  entities contribute nothing (verified, disclosed in OA1).
- feature ts = fetch wall-clock UTC; NO backfill/interpolation invented; failed
  source → NO row for that source that hour (gap visible, quarantine via OA3).
- first deltas only from the 2nd completed run; features BEGIN accruing now —
  OB family mining runs against whatever honest history exists by run time
  (insufficient history → honest SERIES-PENDING, never synthetic).
