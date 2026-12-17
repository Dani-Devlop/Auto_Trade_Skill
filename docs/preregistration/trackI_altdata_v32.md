# PRE-REGISTRATION — Track I: ALT-DATA FILTERS (v32.1 H5, owner word AUTHORIZE ALT-DATA PREREG)

Registered 2026-12-17 BEFORE any n>=30 evaluation. R10: no retroactive edits.

- **Base**: family `ewmac_set__p0__R3__long` (registry params UNCHANGED) on BTCUSDT m5 +
  ETHUSDT m5 (data/historical Binance stores).
- **Alt-data available (verified)**: Binance fundingRate 8h series Oct2024->Dec2026 for both
  symbols (data/universe/funding_history_v10.json, fetched 2026-12-11, sha'd manifest).
- **Filter (pre-registered constant, NOT fitted)**: trailing mean of the last 3 funding rates
  (24h) at entry ts; LONGS blocked if mean > +1e-4 (crowded-long p90 region — the 1e-4 bound
  is the funding-history p90_abs rounded up, fixed in this doc before evaluation); SHORTS
  blocked if mean < -1e-4. (Base families here are long-only; the short rule is registered for
  completeness of future short variants.)
- **Disclosed limitations**: OBI (order-book imbalance) and taker-buy-ratio require kline
  fields / websocket depth NOT present in the local stores; bounded fetch of those fields is
  a FUTURE pre-reg (no silent data-source change). OBI/taker legs are UNTESTED-DEFERRED, not
  silently dropped.
- **GATE per symbol (all required, then BH-FDR alpha=0.05 across 2 tests)**: filtered OOS PF
  >= 1.3x unfiltered OOS PF AND filtered OOS PF >= 1.5 AND filtered OOS n >= 100 AND cost2x
  PF>=1.5 & expR>0 AND shift1 expR>0 AND shuffle-attribution AND DD<=15% @0.10 rung.
- **Enqueue**: only on PASS -> Track I cells = funding-filtered variants (filter constant and
  funding-series sha pinned in executor spec), own forward_start = first executor cycle after
  the refresh carrying TRACK_I_IDS (lesson-26 mechanical bound). BH-FDR cap N=2.
- **No exit change** (R15). Funding COST is already charged by CostEngine (pay-side) — the
  filter is informational positioning, not a cost change. PBO-aware C3 gate unchanged.
