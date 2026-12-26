# PHASE 5A (v52) OA0 — ON-CHAIN DATA ACCESS (R202)

UTC: 2026-12-26T10:20Z · owner words: ON-CHAIN WHALE CONFLUENCE ; WHALE INVESTIGATION ; ON-CHAIN ADDITIONAL GATE

## Key inventory (verbatim, values never printed)
Device `.env` key NAMES: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_OWNER_CHAT_ID` only.
**Owner-provided on-chain API keys ABSENT** — Nansen / Glassnode / CryptoQuant /
Arkham / WhaleAlert / Etherscan / BscScan: UNAVAILABLE, disclosed verbatim (R202).
NO key was guessed, requested from logs, or substituted (R94 precedent).

## Free keyless sources REACHABLE from device (provenance-verified 200 OK)
| source | use | probe |
|---|---|---|
| api.hyperliquid.xyz/info | whale positions (clearinghouseState), signed long/short split | 200 |
| stats-data.hyperliquid.xyz/Mainnet/leaderboard | whale universe (48,861 addresses) | 200 |
| ethereum-rpc.publicnode.com | eth_getBalance + eth_call (USDT/USDC of curated CEX wallets; burn addrs) | 200 |
| mempool.space/api/address | BTC curated CEX + burn address chain balance | 200 |
| api.binance.com | ETHUSDT/BTCUSDT price for USD conversion | 200 |
| eth.llamarpc.com | tested | **403 — excluded** |

## Access discipline
- read-only GET/POST-info calls only; rate-limit friendly (1 leaderboard + 60
  clearinghouseState + ~18 RPC + 3 mempool + 2 price calls per HOUR ≈ far under limits);
- every HTTP call appended to `data/onchain/provenance_log.jsonl`
  (ts_utc, source, host, status, latency_ms, bytes, note);
- keys: none used, none needed, none printed (no secrets in artifacts);
- collector: `scripts/v52_onchain_collector.py` (stdlib-only, tiny RSS).
