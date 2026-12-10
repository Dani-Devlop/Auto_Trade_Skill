"""intel/fetchers/prediction.py — prediction/crowd-probability markets (v9 F1).

Live-tested (200 probes 2026-12-11): Polymarket Gamma + CLOB, Kalshi public
market data, Metaculus api2, Manifold v0, Deribit public ticker.
Blocked verbatim: PredictIt 403, CME FedWatch 403, Deribit DVOL route 403 —
Fed-rate implied probabilities come from Polymarket/Kalshi Fed markets instead
(documented fallback per feeds.json).
"""
from __future__ import annotations

import json
import re

import httpc

FED_PATTERN = re.compile(r"(fed|fomc|rate cut|rate hike|interest rate|cpi|inflation)", re.I)


def _prob_from_price(p) -> float | None:
    try:
        v = float(p)
        if v > 1.0:            # cents convention
            v /= 100.0
        if 0.0 <= v <= 1.0:
            return v
    except (TypeError, ValueError):
        pass
    return None


def polymarket_gamma(force: bool = False, limit: int = 50) -> dict:
    """Gamma markets: question, outcomePrices (prob), volume24hr, endDate."""
    url = ("https://gamma-api.polymarket.com/markets?limit=%d&closed=false"
           "&order=volume24hr&ascending=false" % limit)
    try:
        r = httpc.cached_get("polymarket_gamma", url, ttl_s=900, force=force)
        rows = json.loads(r.payload)
        out = []
        for m in rows:
            prices = m.get("outcomePrices")
            prob = None
            try:
                arr = json.loads(prices) if isinstance(prices, str) else prices
                if arr:
                    prob = _prob_from_price(arr[0])
            except Exception:
                prob = None
            q = m.get("question", "")
            out.append({"question": q, "prob_yes": prob, "volume24hr": m.get("volume24hr"),
                        "end_date": m.get("endDate"), "is_fed_macro": bool(FED_PATTERN.search(q)),
                        "url": ("https://polymarket.com/market/" + m.get("slug", "")) if m.get("slug") else None})
        return {"status": "stale" if r.stale else "ok", "markets": out,
                "stale": r.stale, "fetched_at": r.fetched_at, "sha256_12": r.sha256_12,
                "n": len(out), "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "markets": [], "detail": e.error}


def polymarket_clob(force: bool = False, limit: int = 50) -> dict:
    url = "https://clob.polymarket.com/markets?next_cursor="
    try:
        r = httpc.cached_get("polymarket_clob", url, ttl_s=900, force=force)
        d = json.loads(r.payload)
        rows = d.get("data", [])[:limit]
        out = []
        for m in rows:
            q = m.get("question", "")
            out.append({"question": q, "condition_id": m.get("condition_id"),
                        "is_fed_macro": bool(FED_PATTERN.search(q)),
                        "closed": m.get("closed")})
        return {"status": "stale" if r.stale else "ok", "markets": out, "n": len(out),
                "fetched_at": r.fetched_at, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "markets": [], "detail": e.error}


def kalshi_markets(force: bool = False, limit: int = 50) -> dict:
    """Kalshi public markets: mid of yes_bid/yes_ask -> prob."""
    url = ("https://api.elections.kalshi.com/trade-api/v2/markets?limit=%d&status=open"
           % limit)
    try:
        r = httpc.cached_get("kalshi_markets", url, ttl_s=900, force=force)
        d = json.loads(r.payload)
        out = []
        for m in d.get("markets", []):
            bid, ask = m.get("yes_bid"), m.get("yes_ask")
            prob = _prob_from_price((bid + ask) / 2.0) if bid is not None and ask is not None else None
            title = m.get("title", "")
            out.append({"ticker": m.get("ticker"), "title": title,
                        "prob_yes": prob, "volume": m.get("volume"),
                        "is_fed_macro": bool(FED_PATTERN.search(title)),
                        "close_time": m.get("close_time")})
        return {"status": "stale" if r.stale else "ok", "markets": out, "n": len(out),
                "fetched_at": r.fetched_at, "sha256_12": r.sha256_12, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "markets": [], "detail": e.error}


def metaculus(force: bool = False, limit: int = 20) -> dict:
    url = ("https://www.metaculus.com/api2/questions/?limit=%d&status=open" % limit)
    try:
        r = httpc.cached_get("metaculus_forecasts", url, ttl_s=3600, force=force)
        d = json.loads(r.payload)
        out = []
        for q in d.get("results", []):
            cp = (q.get("community_prediction") or {}).get("full")
            prob = None
            if isinstance(cp, dict):
                prob = cp.get("q2") if isinstance(cp.get("q2"), (int, float)) else None
            title = q.get("title", "")
            out.append({"id": q.get("id"), "title": title, "prob_yes": prob,
                        "is_fed_macro": bool(FED_PATTERN.search(title)),
                        "close_time": q.get("close_time")})
        return {"status": "stale" if r.stale else "ok", "questions": out, "n": len(out),
                "fetched_at": r.fetched_at, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "questions": [], "detail": e.error}


def manifold(force: bool = False, limit: int = 50) -> dict:
    url = ("https://api.manifold.markets/v0/markets?limit=%d&sort=last-bets-time&filter=open"
           % limit)
    try:
        r = httpc.cached_get("manifold_markets", url, ttl_s=900, force=force)
        rows = json.loads(r.payload)
        out = []
        for m in rows:
            q = m.get("question", "")
            out.append({"question": q, "prob_yes": m.get("probability"),
                        "is_fed_macro": bool(FED_PATTERN.search(q)),
                        "url": m.get("url")})
        return {"status": "stale" if r.stale else "ok", "markets": out, "n": len(out),
                "fetched_at": r.fetched_at, "sha256_12": r.sha256_12, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "markets": [], "detail": e.error}


def deribit_ticker(instrument: str = "BTC-PERPETUAL") -> dict:
    url = "https://www.deribit.com/api/v2/public/ticker?instrument_name=" + instrument
    try:
        r = httpc.cached_get("deribit_ticker_%s" % instrument.replace("-", "_"),
                             url, ttl_s=300)
        d = json.loads(r.payload).get("result", {})
        return {"status": "stale" if r.stale else "ok", "instrument": instrument,
                "mark_price": d.get("mark_price"), "index_price": d.get("index_price"),
                "funding_8h": d.get("funding_8h"), "open_interest": d.get("open_interest"),
                "fetched_at": r.fetched_at, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "instrument": instrument, "detail": e.error}


def deribit_dvol(currency: str = "BTC") -> dict:
    """DVOL route — probe gave 403 (verbatim); WAIT with evidence."""
    return {"status": "wait", "currency": currency,
            "detail": "get_volatility_index_data probe -> HTTP 403 (verbatim 2026-12-11); "
                      "tail-prob context unavailable until route unblocks"}


def predictit() -> dict:
    return {"status": "wait", "detail": "predictit.org probe -> HTTP 403 (verbatim 2026-12-11)"}


def cme_fedwatch() -> dict:
    return {"status": "wait",
            "detail": "CME FedWatch CmeWS probe -> HTTP 403 (verbatim 2026-12-11); "
                      "use polymarket/kalshi Fed markets (documented fallback)"}


def crowd_odds_bundle(force: bool = False) -> dict:
    """Aggregate crowd probabilities with per-feed provenance (v9 G11 evidence)."""
    pm = polymarket_gamma(force)
    ks = kalshi_markets(force)
    mf = manifold(force)
    mc = metaculus(force)
    fed = []
    for m in (pm.get("markets") or []) + (ks.get("markets") or []) + (mf.get("markets") or []):
        if m.get("is_fed_macro") and m.get("prob_yes") is not None:
            fed.append({"source": ("polymarket" if m in (pm.get("markets") or []) else
                                   "kalshi" if m in (ks.get("markets") or []) else "manifold"),
                        "question": m.get("question"), "prob_yes": m.get("prob_yes")})
    return {"polymarket_gamma": pm, "polymarket_clob": polymarket_clob(force),
            "kalshi": ks, "manifold": mf, "metaculus": mc,
            "deribit_ticker_btc": deribit_ticker(), "deribit_dvol": deribit_dvol(),
            "predictit": predictit(), "cme_fedwatch": cme_fedwatch(),
            "fed_macro_odds": fed[:10]}
