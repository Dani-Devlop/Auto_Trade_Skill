# PHASE 5A (v52) OA1 — WHALE INVESTIGATION: LABELED WATCHLIST + RECENT-MOVES LOG (R203)

UTC first full run: 2026-12-26T10:20:45Z (sources_ok=4, whales=60, prov=84 calls)

## What was investigated
WHICH whale/entity holds WHAT on Hyperliquid (perp margin + positions, signed
long/short per coin) — the only keyless feed exposing per-entity positioning.
CEX wallet holdings (ETH-chain USDT/USDC/native; BTC chain balance) tracked as
balance-delta proxies. Burns tracked (ETH dead/zero + BTC burn address).

## Watchlist (`data/onchain/watchlist.json`)
- 60 Hyperliquid top-by-leaderboard-AV addresses, each labeled
  `HL-TOPWHALE-NN` + leaderboard AV + clearinghouse AV + day pnl/roi +
  `n_active_positions` + `vault_like` flag.
- VERIFIED FINDING (verbatim): leaderboard top-by-AV rows are mostly VAULT-LIKE:
  rank-1 `0xa822a9ce...18d748` leaderboard AV $13.73B but clearinghouseState
  accountValue **0.0, 0 positions** (vault equity, not perp margin); scan depth
  raised 25→60 so ACTIVE traders are covered.
- 4 curated ETH-chain CEX wallets (community labels: Binance x3, Coinbase x1;
  `label_verified_here: false` — community labels, UNVERIFIED-HERE, disclosed),
  2 BTC CEX wallets (Binance cold `bc1qgdjq...`; BitMEX cold `3D2oetdNuZ...`;
  the earlier `34xp4vRo...` guess returned mempool HTTP 400 and was REPLACED,
  incident disclosed), ETH burn `...dEaD`/`0x0` + BTC burn `1111111111111111111114oLvT2`.
- Label honesty: NO paid entity-label provider (Arkham/Nansen absent) — entity
  names beyond the above are NOT claimed.

## Recent-moves log (`data/onchain/moves_log.jsonl`)
Pre-declared thresholds (frozen BEFORE first run): CEX ETH move ≥ $100k USD
(stables+native), CEX BTC move ≥ 20 BTC, HL whale per-coin notional delta ≥ $1M,
burn movement ≥ 0.1 ETH / 0.01 BTC. First runs: 0 moves (thresholds honest —
no lowering to manufacture activity). Log accrues hourly.

## Research-input status
NOT a trade signal by itself (R203). Feeds OA2 features + OB family mining
under frozen gates only.
