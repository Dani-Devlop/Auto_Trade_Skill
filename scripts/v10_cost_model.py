#!/usr/bin/env python3
"""v10 (PHASE 2E-GENERATIVE) G1 — COST CALIBRATION.

Fixes the ~10x FX/CFD cost error of the 2B/2D assumed tables by replacing
class-level assumed fractions with PER-SYMBOL documented typical round-trip
(RT) costs in NATIVE units (pips / $ per oz / index points / $ per bbl /
taker fraction), each with cited public sources and an ASSUMED-TYPICAL
provenance label until MT5 symbol_info calibration at 2C overrides it.

Contract:
  cost_frac_per_trade = (rt_native * mult) / entry_price   (computed at replay)
  mult in {0.5, 1.0, 2.0} -> sensitivity sweep (G1); measured crypto funding
  is NEVER swept (it is measured, not assumed).

Outputs: data/universe/cost_model_v10.json (committed).
"""
from __future__ import annotations

import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "universe" / "cost_model_v10.json"

SOURCES = {
    "ic_markets_raw": {
        "url": "https://www.icmarkets.eu/en/trading-accounts/overview",
        "claim": "Raw Spread account: EURUSD average 0.1 pips + $3.5/lot/side commission ($7 RT); Standard account 0.8 pips no commission.",
        "retrieved": "2026-12-11",
    },
    "ic_markets_raw_myt4": {
        "url": "https://www.ic.com/en/trading-accounts/raw-spread-account",
        "claim": "Average EUR/USD spread 0.1 pips, commission $3.50 per lot per side.",
        "retrieved": "2026-12-11",
    },
    "vantage_cost_guide_2026": {
        "url": "https://takeprofitapp.com/en/learn/vantage-spreads-commissions-fees",
        "claim": "RAW ECN: EURUSD 0.0-0.2 pips + $3/side (~0.6 pips effective RT); GBPUSD 0.1-0.4; USDJPY 0.1-0.3; AUDUSD 0.1-0.4; EURGBP (minor) 0.4-0.8; XAUUSD raw 0.12-0.25 (USD/oz) + $3/side (~$12-25 RT per 100 oz lot = ~$0.15-0.28/oz); XAGUSD 0.020-0.040 (USD/oz) + $3/side (~$23-43 RT per 5000 oz lot = ~$0.005-0.009/oz comm); Standard STP EURUSD 1.0-1.4 pips; XAUUSD Standard 35-55 cents.",
        "retrieved": "2026-12-11",
    },
    "binance_fees_usdsm": {
        "url": "https://www.binance.com/en/square/post/21585262587618",
        "claim": "USDS-M futures VIP0 base rate: 0.02% maker / 0.04% taker (BNB discount 10%).",
        "retrieved": "2026-12-11",
    },
    "binance_fees_bitsgap": {
        "url": "https://bitsgap.com/blog/binance-trading-fees-explained-what-it-costs",
        "claim": "USDT-M futures 0.02% maker / 0.05% taker at Tier 0.",
        "retrieved": "2026-12-11",
    },
    "us30_spreads": {
        "url": "https://fxnx.com/en/blog/nas100-vs-us30-choosing-index-cfd-account-size",
        "claim": "US30 spread typically 1.5-2.0 points (liquid hours).",
        "retrieved": "2026-12-11",
    },
    "bbcorp_indices": {
        "url": "https://www.bbcorp.trade/markets/indices",
        "claim": "US30/NAS100/GER40 CFD spreads from 0.8 points.",
        "retrieved": "2026-12-11",
    },
    "jp225_spread_avg": {
        "url": "https://brokerchooser.com/broker-reviews/fbs-review/japan225-spread",
        "claim": "Japan 225 CFD spread 8.0 points at FBS vs market average 8.5 points.",
        "retrieved": "2026-12-11",
    },
    "jp225_activtrades": {
        "url": "https://www.activtrades.com/en/instrument/Jp225",
        "claim": "JP225 target spread 8.50 points.",
        "retrieved": "2026-12-11",
    },
    "wti_cfd_tick": {
        "url": "https://www.fxpro.com/help-section/education/beginners/articles/how-to-trade-crude-oil-cfds-lot-sizes-sessions-and-proven-strategies",
        "claim": "WTI minimum price fluctuation 1 cent per barrel (NYMEX); retail WTI CFD typical spread a few cents per barrel.",
        "retrieved": "2026-12-11",
    },
}

PIP = 0.0001
PIP_JPY = 0.01

# Per-symbol RT typical in NATIVE units. rt = spread + commission + slippage
# round trip (both legs). band = documented low..high. swap_night_frac =
# conservative overnight financing charged per NIGHT held (fraction of
# notional, cost>=0, ASSUMED-TYPICAL). unit: pip (pip_size given),
# usd_oz, point (index pts), usd_bbl.
FX_MAJORS = {
    "EURUSD": 0.9, "GBPUSD": 1.2, "USDJPY": 1.0, "USDCHF": 1.2,
    "AUDUSD": 1.1, "USDCAD": 1.4, "NZDUSD": 1.5,
}
FX_CROSSES = {
    "EURJPY": 1.3, "GBPJPY": 2.0, "EURGBP": 1.2, "EURAUD": 1.8,
    "AUDJPY": 1.6, "CHFJPY": 1.7, "EURCHF": 1.4, "GBPCHF": 1.9, "CADJPY": 1.7,
}
CFD_PROXIES = {  # histdata generic CFD proxies (NOT broker feed)
    "NSXUSD": {"unit": "point", "rt": 1.5, "band": [1.0, 2.5],
               "src": ["us30_spreads", "bbcorp_indices"],  # tech-index band
               "note": "NSXUSD (Nasdaq100 proxy) RT points; band from US-tech index CFD pages"},
    "SPXUSD": {"unit": "point", "rt": 0.7, "band": [0.4, 1.2],
               "src": ["bbcorp_indices", "ic_markets_raw"],
               "note": "S&P500 cash CFD RT points; IC E-mini S&P from 0.4 points"},
    "JPXJPY": {"unit": "point", "rt": 9.0, "band": [8.0, 10.0],
               "src": ["jp225_spread_avg", "jp225_activtrades"],
               "note": "Nikkei CFD RT points; market avg 8.5, target 8.50, band to 10"},
    "WTIUSD": {"unit": "usd_bbl", "rt": 0.04, "band": [0.03, 0.06],
               "src": ["wti_cfd_tick"],
               "note": "WTI CFD RT $/bbl; NYMEX tick 1c, retail spread a few cents"},
    "BCOUSD": {"unit": "usd_bbl", "rt": 0.05, "band": [0.04, 0.07],
               "src": ["wti_cfd_tick"],
               "note": "Brent CFD RT $/bbl; same tick basis as WTI"},
}


def build() -> dict:
    per_symbol = {}

    def add_fx(sym, rt_pips, klass):
        per_symbol[sym] = {
            "class": klass, "unit": "pip",
            "pip_size": PIP_JPY if sym.endswith("JPY") else PIP,
            "rt_typical_pips": rt_pips,
            "rt_band_pips": [round(rt_pips * 0.7, 2), round(rt_pips * 1.4, 2)],
            "swap_night_frac": 0.000003 if klass == "fx_major" else 0.000005,
            "swap_basis": "ASSUMED-TYPICAL conservative overnight charge "
                          "(direction-agnostic); MT5 swap_long/short override at 2C",
            "provenance": "ASSUMED-TYPICAL",
            "sources": ["ic_markets_raw", "ic_markets_raw_myt4",
                        "vantage_cost_guide_2026"],
        }

    for sym, rt in FX_MAJORS.items():
        add_fx(sym, rt, "fx_major")
    for sym, rt in FX_CROSSES.items():
        add_fx(sym, rt, "fx_cross")

    per_symbol["XAUUSD"] = {
        "class": "metal", "unit": "usd_oz",
        "rt_typical": 0.27, "rt_band": [0.15, 0.35],
        "swap_night_frac": 0.000006,
        "swap_basis": "ASSUMED-TYPICAL conservative overnight charge; MT5 override at 2C",
        "provenance": "ASSUMED-TYPICAL",
        "sources": ["vantage_cost_guide_2026"],
        "note": "raw ECN $0.12-0.25/oz + commission ~$0.03/oz (=$3/side per 100oz); "
                "owner bar 0.20-0.35 -> mid 0.27; Standard STP 35-55c not used (raw assumed)",
    }
    per_symbol["XAGUSD"] = {
        "class": "metal", "unit": "usd_oz",
        "rt_typical": 0.026, "rt_band": [0.020, 0.045],
        "swap_night_frac": 0.000008,
        "swap_basis": "ASSUMED-TYPICAL conservative overnight charge; MT5 override at 2C",
        "provenance": "ASSUMED-TYPICAL",
        "sources": ["vantage_cost_guide_2026"],
        "note": "raw spread $0.020-0.040/oz + commission ~$0.0006/oz (=$3/side per 5000oz)",
    }
    for sym, cfg in CFD_PROXIES.items():
        per_symbol[sym] = {
            "class": "cfd_proxy", "unit": cfg["unit"],
            "rt_typical": cfg["rt"], "rt_band": cfg["band"],
            "swap_night_frac": 0.000022,   # ~5.5%/yr financing / 252 nights
            "swap_basis": "ASSUMED-TYPICAL financing ~SOFR+100-150bps annualized, "
                          "charged per night held; MT5 override at 2C",
            "provenance": "ASSUMED-TYPICAL",
            "sources": cfg["src"],
            "note": cfg["note"] + "; generic histdata proxy, NOT broker feed",
        }
    per_symbol["US30"] = per_symbol["GER40"] = {
        "class": "cfd_broker", "unit": "point", "rt_typical": 1.8,
        "rt_band": [0.8, 2.5], "provenance": "UNTESTED-MT5-ONLY",
        "sources": ["us30_spreads", "bbcorp_indices"],
        "note": "NO free histdata route (documented in F3); cost from public "
                "index-CFD pages; data + specs via MT5 at 2C",
    }

    # crypto tiers: taker RT = 2 x taker (entry+exit), slip per side, funding MEASURED
    measured_path = ROOT / "data" / "universe" / "cost_model_measured.json"
    measured = json.loads(measured_path.read_text()) if measured_path.exists() else {}
    funding_syms = {k: v.get("annualized_pct") for k, v in
                    (measured.get("measured_crypto_funding") or {}).items()}
    crypto = {
        "t1_core": {"symbols": ["BTCUSDT", "ETHUSDT"],
                    "taker_per_side": 0.0005, "slip_per_side": 0.0002,
                    "basis": "Binance USDT-M futures VIP0 taker 0.04-0.05% "
                             "(upper documented 0.05% used) x2 legs + 2bps/side slippage",
                    "sources": ["binance_fees_usdsm", "binance_fees_bitsgap"]},
        "t1_alt": {"symbols": ["SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT",
                               "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"],
                   "taker_per_side": 0.0005, "slip_per_side": 0.0003,
                   "basis": "same taker; 3bps/side slippage for alts",
                   "sources": ["binance_fees_usdsm", "binance_fees_bitsgap"]},
        "funding_measured": {
            "source": "https://fapi.binance.com/fapi/v1/fundingRate (n=2400 each, 800d)",
            "annualized_pct": funding_syms,
            "note": "MEASURED history; applied signed/conservative as in 2B-EXT "
                    "(positive funding adds cost, receipt clamped to 0); NEVER swept",
        },
        "provenance": "taker/slip ASSUMED-TYPICAL (documented public fee schedule); "
                      "funding MEASURED",
    }

    return {
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "version": "v10",
        "supersedes": "data/universe/cost_model_measured.json assumed_tables "
                      "(p2b_battery COSTS dict) for backtest use",
        "contract": (
            "Per-symbol documented typical ROUND-TRIP cost in NATIVE units; "
            "converted per-trade at replay: cost_frac = rt_native * mult / entry_price "
            "(pip symbols: rt_pips * pip_size / entry_price). mult in {0.5,1.0,2.0} "
            "= sensitivity sweep (G1). Crypto: (2*taker + 2*slip) * mult + MEASURED "
            "funding (never swept). FX/metal/CFD: rt * mult + swap_night_frac * "
            "nights_held * mult. Label ASSUMED-TYPICAL everywhere until MT5 "
            "symbol_info calibration at 2C-C4 overrides per symbol."),
        "vs_old_model": {
            "old": "p2b_battery.COSTS class tables applied once per trade "
                   "(spread+comm+slip as fraction of notional) + asia/rollover "
                   "extras + per-bar swap/funding",
            "old_effective_rt_pips_eurusd": 1.9,
            "old_effective_rt_usd_oz_xau": 1.05,
            "old_effective_rt_bps_xag": 4.6,
            "old_effective_rt_frac_t3_crypto": 0.0026,
            "note": "old_effective values computed from the committed COSTS dict "
                    "(ex asia/rollover extras which add up to +3.6 pips more at "
                    "worst hours). New table cuts EURUSD RT ~2.1x, XAU ~3.9x, "
                    "XAG ~4.4x vs the old class assumptions; remaining gap to the "
                    "owner-quoted ~10x is absorbed by asia_extra/rollover stacking "
                    "in the old model at off-hours. All ratios re-derived per trade "
                    "in the funnel artifacts (v10_cost_sensitivity.json).",
        },
        "per_symbol": per_symbol,
        "crypto_tiers": crypto,
        "sensitivity": {"multipliers": [0.5, 1.0, 2.0],
                        "applies_to": "rt components + swap/financing; NOT measured funding",
                        "artifact": "data/battery/v10_cost_sensitivity.json"},
        "sources": SOURCES,
        "override_pending": "MT5 symbol_info + real spread/commission/swap at 2C-C4 "
                            "(investor read-only first, trading creds only at F7)",
    }


def main() -> int:
    model = build()
    OUT.write_text(json.dumps(model, indent=1, sort_keys=True))
    n = len(model["per_symbol"])
    print("cost_model_v10.json written: %d symbols + %d crypto tiers, %d sources"
          % (n, len(model["crypto_tiers"]), len(model["sources"])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
