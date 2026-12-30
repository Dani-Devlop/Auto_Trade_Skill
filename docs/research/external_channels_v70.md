# v70 MJ0 — EXTERNAL CHANNELS: GATED CANDIDATE HYPOTHESES ONLY (R214-additive)

Doctrine (v70 spec): external channels are candidate HYPOTHESES only. Each must
pass OUR 8-9 gates (entry-quality LIVE 0.65 / DEMO 0.45), R252 cost-floor,
MF1 walk-forward + BH-FDR before anything beyond sandbox evaluation. NO blind
trust, NO direct order-following, NO fabrication of provider track records.
Provenance: source named + URL + access date 2026-12-30 (web search, sandbox).

## Tier A — academic / quant research (hypothesis generators, high provenance)

| # | Source | URL | Hypothesis -> existing primitive | Gates needed |
|---|---|---|---|---|
| 1 | Quantpedia crypto research hub | quantpedia.com/cryptocurrency-trading-research | BTC intraday/overnight seasonality -> p_seasonal_month (crypto rows); trend/MR reassessment -> p_trend_3rules / p_zscore_mr | entry-quality, cost-floor, WF |
| 2 | Quantpedia FX/asset anomaly library | quantpedia.com | TSMOM/momentum-anomaly controls -> p_tsmom_daily, p_filter_rule | bar + WF + BH-FDR |
| 3 | QuantConnect community research | quantconnect.com | alpha-stream style signals -> p_ma_cross variants (regime-filtered) | all gates |
| 4 | SSRN momentum/carry papers (via GAO/MIM anchor) | ssrn.com (indexed) | carry-momentum overlays -> p_filter_rule + p_nhnl_bounce | all gates |
| 5 | Moskowitz-Ooi-Pedersen TSMOM (already anchor) | pages.stern.nyu.edu | 12m TSMOM FX -> p_tsmom_daily (committed) | already in universe |

## Tier B — broker / institutional public research (schedule + level hypotheses)

| # | Source | URL | Hypothesis | Gates |
|---|---|---|---|---|
| 6 | DailyFX technical/structural dailies | dailyfx.com | session-level momentum setups -> p_session_momentum | all gates |
| 7 | FXStreet economic-calendar reactions | fxstreet.com | pre/post-news vol regime -> vol filter on existing cells (news-veto MI1 alignment) | all gates |
| 8 | Bank FX dailies (public tiers, e.g. Commerzbank/Danske notes) | bank research portals | D1 bias alignment -> d1_bias confluence rung (already engine component) | all gates |
| 9 | CFTC COT positioning (already integrated) | cftc.gov | positioning extremes -> p_rsi_extreme analog on positioning series | all gates |
| 10 | Investing.com technical levels | investing.com | S/R test-hold -> p_sr_test_hold | all gates |

## Tier C — community-verified track records (verified-data only; high skepticism)

| # | Source | URL | Hypothesis | Gates |
|---|---|---|---|---|
| 11 | Myfxbook verified signal providers | myfxbook.com/reviews/signal-providers | ONLY accounts with VERIFIED track records >12m -> strategy-pattern hypotheses (e.g. London-breakout family -> p_orb_session); never follow orders | all gates + provider-pattern fit |
| 12 | ForexFactory calendar + community threads | forexfactory.com | calendar-driven session plays -> p_orb_session, p_session_momentum | all gates |
| 13 | ForexLive analysis | forexlive.com | news-reaction hypotheses -> p_fvg_retrace (displacement after news) | all gates |
| 14 | Reddit r/algotrading datasets/threads | reddit.com/r/algotrading | open-source strategy claims -> re-implement as prereg variants (e.g. Donchian adapt) | all gates |
| 15 | SourceForge free-signals index | sourceforge.net/software/forex-signals/free-version | provider taxonomy for pattern mining only (Forex GDP / FX Leaders / Elite Forex Trades listed 2026) | pattern-mining only, NO trust |

## Tier D — crypto data-driven signals (stricter-only, forward-only confluence per MI2)

| # | Source | URL | Hypothesis | Gates |
|---|---|---|---|---|
| 16 | Glassnode weekly notes | glassnode.com | on-chain regime confluence (whale/netflow) -> MI2 stricter-only confluence | confluence-only (no solo entry) |
| 17 | Coinglass funding/open-interest | coinglass.com | funding extremes -> p_zscore_mr (BTC/ETH) | all gates + R252 crypto costs |
| 18 | Binance research/insights | binance.com/en/research | listing/vol events -> p_vol_breakout_lowvol | all gates |
| 19 | CryptoQuant on-chain alerts | cryptoquant.com | exchange-flow confluence -> MI2 watchlist | confluence-only |
| 20 | Laevitas/Amberdata vol surfaces (public tiers) | laevitas.ch | IV-skew confluence -> optional vol filter | confluence-only |

## Tier E — pattern-mining only (no signal-trust at all)

| # | Source | URL | Use |
|---|---|---|---|
| 21 | TradingView public scripts/library | tradingview.com/scripts | idea mining -> prereg template hypotheses |
| 22 | Backtrader/quant community repos | github.com | implementation-pattern mining |
| 23 | FX Blue personal stats (public) | fxblue.com | pattern verification against OUR engine only |
| 24 | Darwinex Darwin data (public) | darwinex.com | allocation-pattern mining |
| 25 | eToro top-trader public stats | etoro.com | anti-pattern study (survivorship) |
| 26 | ZuluTrade leaderboards | zulutrade.com | anti-pattern study |
| 27 | MQL5 market signals | mql5.com/en/signals | pattern mining (EA-verified tracks) |
| 28 | TradingView ideas FX streams | tradingview.com/ideas | idea mining only |
| 29 | Ichimoku/indicator public backtests (fan sites) | various | hypothesis conversions (p_ma_gap_test family) |
| 30 | Academic tweet streams (QuantResearch lists) | x.com lists (indexed) | paper-alert feed -> SSRN lookup |

## Conversion pipeline (binding)

1. Hypothesis -> NEW prereg template (or existing-template variant) in the v70
   library plane; prereg sha pinned BEFORE evaluation (R221/R224).
2. Evaluate via engine-exact grid path (v70_grid) on committed data only.
3. Promotion ONLY via carried bar + MF1 purged walk-forward + BH-FDR; external
   "track records" NEVER substitute for our backtest or forward counters.
4. Provider track-record data is NEVER summed with forward counters (namespace
   rule R-history: historical replays 8,125,655 never summed; same for external).
5. Tier D sources: stricter-only confluence, forward-only (MI2 alignment).

Honesty note: source descriptions above are based on the 2026-12-30 web-search
snippets + committed anchors; no provider metric was fabricated. Access dates
are recorded; snippets were the only verified content (paywalled/JS-gated
pages NOT accessed in full).
