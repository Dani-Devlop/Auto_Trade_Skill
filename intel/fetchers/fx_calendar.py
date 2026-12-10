"""intel/fetchers/fx_calendar.py — ForexFactory weekly calendar (v9 F1, G6 source).

Live feed: nfs.faireconomy.media/ff_calendar_thisweek.json (HTTP 200 probe
2026-12-11). Offline tests use intel/fixtures/ff_calendar_thisweek.json.
G6 wiring consumes news_window(). Impact scale: High=3, Medium=2, Low=1,
Holiday=0. Currency legs of a pair plus USD/ALL determine exposure.
"""
from __future__ import annotations

import datetime
import json

import httpc
import intelcore

IMPACT_MAP = {"High": 3, "Medium": 2, "Low": 1, "Holiday": 0}

SYMBOL_CURRENCIES = {
    "EURUSD": ("EUR", "USD"), "GBPUSD": ("GBP", "USD"), "USDJPY": ("JPY", "USD"),
    "USDCHF": ("CHF", "USD"), "AUDUSD": ("AUD", "USD"), "USDCAD": ("CAD", "USD"),
    "NZDUSD": ("NZD", "USD"), "EURJPY": ("EUR", "JPY"), "GBPJPY": ("GBP", "JPY"),
    "EURGBP": ("EUR", "GBP"), "EURAUD": ("EUR", "AUD"), "AUDJPY": ("AUD", "JPY"),
    "CHFJPY": ("CHF", "JPY"), "EURCHF": ("EUR", "CHF"), "GBPCHF": ("GBP", "CHF"),
    "CADJPY": ("CAD", "JPY"), "XAUUSD": ("USD",), "XAGUSD": ("USD",),
    "BTCUSD": ("USD",), "BTCUSDT": ("USD",), "ETHUSD": ("USD",), "ETHUSDT": ("USD",),
}


def _parse_ts(date_str: str) -> int | None:
    try:
        dt = datetime.datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return int(dt.timestamp())
    except Exception:
        return None


def parse_calendar(payload: bytes | str) -> list[dict]:
    """Normalize ForexFactory weekly JSON -> sorted event dicts."""
    if isinstance(payload, bytes):
        payload = payload.decode("utf-8", "replace")
    raw = json.loads(payload)
    out = []
    for ev in raw:
        ts = _parse_ts(ev.get("date", ""))
        out.append({
            "title": str(ev.get("title", "")),
            "currency": str(ev.get("country", "")).upper(),
            "impact": IMPACT_MAP.get(ev.get("impact", ""), 0),
            "impact_label": str(ev.get("impact", "")),
            "ts_utc": ts,
            "forecast": ev.get("forecast", ""),
            "previous": ev.get("previous", ""),
            "actual": ev.get("actual", ""),
        })
    out.sort(key=lambda e: (e["ts_utc"] is None, e["ts_utc"] or 0))
    return out


def fetch_calendar(force: bool = False) -> dict:
    """Fetch + normalize. Returns {"status", "events", "stale", "fetched_at", "sha256_12"}."""
    r = httpc.cached_get("ff_calendar_thisweek",
                         "https://nfs.faireconomy.media/ff_calendar_thisweek.json",
                         ttl_s=900, force=force)
    events = parse_calendar(r.payload)
    return {"status": "stale" if r.stale else "ok", "events": events,
            "stale": r.stale, "fetched_at": r.fetched_at,
            "sha256_12": r.sha256_12, "n": len(events), "dead_note": r.dead_note}


def currencies_of(symbol: str) -> tuple[str, ...]:
    return SYMBOL_CURRENCIES.get(symbol.upper(), ("USD",))


def news_window(symbol: str, now_ts: int | None = None,
                before_min: int = 30, after_min: int = 30,
                min_impact: int = 3, calendar: dict | None = None) -> dict:
    """G6 news window (v9 F4): blocked iff a >=min_impact event for one of the
    symbol's currency legs (or ALL) is within [now-before, now+after].

    Calendar staleness => {"blocked": False, "status": "stale", ...}: G6 must
    never claim a clean window from a stale feed (hard-block semantics preserved:
    a fresh feed that says blocked always wins).
    """
    now_ts = int(datetime.datetime.now(datetime.timezone.utc).timestamp()) if now_ts is None else int(now_ts)
    cal = calendar or fetch_calendar()
    legs = currencies_of(symbol)
    hits = []
    if not cal.get("stale"):
        for ev in cal.get("events", []):
            if ev["ts_utc"] is None or ev["impact"] < min_impact:
                continue
            if ev["currency"] in legs or ev["currency"] == "ALL":
                dt = ev["ts_utc"] - now_ts
                if -after_min * 60 <= dt <= before_min * 60:
                    hits.append(ev)
    blocked = bool(hits) and not cal.get("stale")
    detail = "; ".join("%s %s (%s, T%+.0fmin)" % (
        e["currency"], e["title"][:40], e["impact_label"],
        (e["ts_utc"] - now_ts) / 60.0) for e in hits[:3])
    return {"blocked": blocked, "status": cal.get("status"), "events": hits,
            "detail": detail or ("calendar stale — no clean-window claim" if cal.get("stale")
                                 else "no %s+ event for %s within window" % (min_impact, "/".join(legs))),
            "min_impact": min_impact, "before_min": before_min, "after_min": after_min,
            "fetched_at": cal.get("fetched_at"), "sha256_12": cal.get("sha256_12")}
