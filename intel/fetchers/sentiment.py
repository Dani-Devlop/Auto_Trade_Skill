"""intel/fetchers/sentiment.py — positioning feeds (v9 F1/F4).

Live-tested: Binance USD-M funding (latest + full history since 2019, MEASURED
cost source per v9 F0/F3/F5). Blocked verbatim: MyFXBook 403, OANDA DNS,
Dukascopy SWFX DNS, Binance openInterest 418 (probe evidence in feeds.json) —
these return WAIT records, never invented values.
"""
from __future__ import annotations

import datetime
import json
import time

import httpc

BINANCE_FAPI = "https://fapi.binance.com"


def funding_history(symbol: str, start_ms: int | None = None, end_ms: int | None = None,
                    force: bool = False, polite_sleep: float = 0.4) -> dict:
    """Full paginated funding-rate history -> {"ts_ms": [...], "rate": [...]} floats.

    start_ms=None => last 800 days (24mo universe + margin). This is MEASURED
    history (not an assumption) and feeds:
      * F5 battery measured-crypto-funding cost model,
      * G11 crypto positioning percentile scoring.
    Cache key includes the EXACT page cursor so pages never collapse.
    Polite pacing: one page per call + sleep (Binance fapi WAF bans at 418 on
    abuse; verbatim evidence recorded, never masked).
    """
    end_ms = end_ms or int(time.time() * 1000)
    if start_ms is None:
        start_ms = end_ms - 800 * 86400 * 1000
    all_rows = []
    cursor = start_ms
    dead = None
    while cursor < end_ms:
        url = ("%s/fapi/v1/fundingRate?symbol=%s&startTime=%d&endTime=%d&limit=1000"
               % (BINANCE_FAPI, symbol, cursor, end_ms))
        try:
            r = httpc.cached_get("binance_funding_hist_%s_%d" % (symbol, cursor),
                                 url, ttl_s=86400, force=force)
        except httpc.FeedDead as e:
            dead = e.error
            break
        rows = json.loads(r.payload)
        if not rows:
            break
        all_rows.extend(rows)
        last = int(rows[-1]["fundingTime"])
        if len(rows) < 1000 or last <= cursor:
            break
        cursor = last + 1
        time.sleep(polite_sleep)
    ts = [int(x["fundingTime"]) for x in all_rows]
    rate = [float(x["fundingRate"]) for x in all_rows]
    status = "ok" if ts else ("wait" if dead else "empty")
    return {"status": status, "symbol": symbol,
            "ts_ms": ts, "rate": rate, "n": len(ts),
            "mean_rate": (sum(rate) / len(rate)) if rate else None,
            "first": ts[0] if ts else None, "last": ts[-1] if ts else None,
            "dead_note": dead}


def premium_index(symbol: str) -> dict:
    """Latest funding rate + mark price (live, TTL 300s)."""
    try:
        r = httpc.cached_get("binance_premium_%s" % symbol,
                             BINANCE_FAPI + "/fapi/v1/premiumIndex?symbol=" + symbol,
                             ttl_s=300)
        d = json.loads(r.payload)
        return {"status": "stale" if r.stale else "ok", "symbol": symbol,
                "last_funding_rate": float(d.get("lastFundingRate", 0.0) or 0.0),
                "mark_price": float(d.get("markPrice", 0.0) or 0.0),
                "next_funding_ms": d.get("nextFundingTime"),
                "fetched_at": r.fetched_at, "stale": r.stale, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "symbol": symbol, "detail": e.error}


def open_interest(symbol: str) -> dict:
    """Binance OI — probe gave HTTP 418 (verbatim); treated blocked => WAIT."""
    try:
        r = httpc.cached_get("binance_oi_%s" % symbol,
                             BINANCE_FAPI + "/fapi/v1/openInterest?symbol=" + symbol,
                             ttl_s=300)
        d = json.loads(r.payload)
        return {"status": "stale" if r.stale else "ok", "symbol": symbol,
                "open_interest": float(d.get("openInterest", 0.0) or 0.0),
                "fetched_at": r.fetched_at}
    except httpc.FeedDead as e:
        return {"status": "wait", "symbol": symbol,
                "detail": "blocked per probe (HTTP 418 verbatim): %s" % e.error}


def _blocked_probe(feed_id: str, url: str, force: bool = False) -> dict:
    """Registry-tier aware: blocked feeds answered from evidence without network
    unless force=True (explicit probe run); then one polite short attempt."""
    import intelcore
    tier = intelcore.load_feeds().get("feeds", {}).get(feed_id, {}).get("tier")
    if tier == "blocked" and not force:
        return {"status": "wait", "detail": "registry tier=blocked (probe evidence verbatim in feeds.json); no network attempt"}
    try:
        r = httpc.cached_get(feed_id, url, ttl_s=1800, timeout=8.0, retries=0)
        return {"status": "stale" if r.stale else "ok", "fetched_at": r.fetched_at}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def myfxbook_outlook(force: bool = False) -> dict:
    return _blocked_probe("myfxbook_outlook", "https://www.myfxbook.com/community/outlook", force)


def oanda_position_ratios(force: bool = False) -> dict:
    return _blocked_probe("oanda_position_ratios",
                          "https://fx-trade.oanda.com/fxTradeClientIndices/v1/position-ratios", force)


def dukascopy_swfx(force: bool = False) -> dict:
    return _blocked_probe("dukascopy_swfx", "https://swfx.dukascopy.com/jsonp/wavemaphore?format=json", force)
