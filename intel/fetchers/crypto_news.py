"""intel/fetchers/crypto_news.py — crypto news feeds (v9 F1).

Live-tested: Cointelegraph RSS (200 probe), Binance announcements CMS (200 probe).
Blocked verbatim: CoinDesk 403, TheBlock 403, CryptoPanic 403 (key), CoinGecko 401
(key) — documented MISSING per v9 F0, parsed only if owner later supplies keys.
"""
from __future__ import annotations

import datetime
import json
import re
import xml.etree.ElementTree as ET

import httpc

IMPACT_KEYWORDS = {
    3: ["hack", "exploit", "liquidat", "etf approval", "etf launch", "sec approves",
        "bailout", "default", "ban", "war", "crash", "insolv", "delist"],
    2: ["fed", "cpi", "inflation", "rate cut", "rate hike", "fomc", "regulat",
        "lawsuit", "sue", "sec ", "treasury", "outflow", "inflow", "halving",
        "upgrade", "partnership", "listing", "launch"],
}


def parse_rss(payload: bytes | str) -> list[dict]:
    """RSS 2.0 -> normalized items. Namespace-tolerant (std xml.etree)."""
    if isinstance(payload, bytes):
        payload = payload.decode("utf-8", "replace")
    root = ET.fromstring(payload)
    items = []
    for item in root.iter("item"):
        def _t(tag):
            el = item.find(tag)
            return (el.text or "").strip() if el is not None and el.text else ""
        pub = _t("pubDate")
        ts = None
        for fmt in ("%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z",
                    "%a, %d %b %Y %H:%M:%S GMT"):
            try:
                ts = int(datetime.datetime.strptime(pub, fmt).timestamp())
                break
            except Exception:
                continue
        items.append({"title": _t("title"), "link": _t("link"), "pub_ts": ts,
                      "pub_date_raw": pub, "summary": _t("description")[:200]})
    return items


def impact_score(title: str, summary: str = "") -> int:
    """Rule-based keyword impact classification (disclosed heuristic, not a feed)."""
    text = (title + " " + summary).lower()
    score = 0
    for s, kws in IMPACT_KEYWORDS.items():
        if any(kw in text for kw in kws):
            score = max(score, s)
    return score


def fetch_cointelegraph(force: bool = False) -> dict:
    r = httpc.cached_get("cointelegraph_rss", "https://cointelegraph.com/rss",
                         ttl_s=900, force=force, ext="xml")
    items = parse_rss(r.payload)
    for it in items:
        it["impact"] = impact_score(it["title"], it.get("summary", ""))
    return {"status": "stale" if r.stale else "ok", "items": items,
            "stale": r.stale, "fetched_at": r.fetched_at, "sha256_12": r.sha256_12,
            "n": len(items), "dead_note": r.dead_note}


def fetch_binance_announcements(force: bool = False) -> dict:
    url = ("https://www.binance.com/bapi/composite/v1/public/cms/article/list/query"
           "?type=1&pageNo=1&pageSize=20&catalogId=48")
    try:
        r = httpc.cached_get("binance_announcements", url, ttl_s=900, force=force)
        d = json.loads(r.payload)
        data = (d.get("data") or {}).get("catalogs") or (d.get("data") or {}).get("articles") or []
        items = []
        for a in data:
            items.append({"title": a.get("title", ""), "url": a.get("url", ""),
                          "ts": int(a.get("releaseDate", 0) or 0) // 1000 or None,
                          "catalogId": a.get("catalogId")})
        return {"status": "stale" if r.stale else "ok", "items": items,
                "stale": r.stale, "fetched_at": r.fetched_at, "n": len(items),
                "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "items": [], "detail": e.error, "n": 0}


def fetch_keyed(key: str, key_cfg: str | None, url_tpl: str, feed_id: str) -> dict:
    """Keyed feeds (CryptoPanic / CoinGecko-pro): OFF unless owner supplies key."""
    if not key_cfg:
        return {"status": "key_off", "items": [],
                "detail": "%s requires key (probe verbatim: 403/401); OFF default per v9" % feed_id}
    try:
        r = httpc.cached_get(feed_id, url_tpl.format(KEY=key), ttl_s=600)
        return {"status": "stale" if r.stale else "ok", "payload": r.payload[:2000],
                "fetched_at": r.fetched_at}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def crypto_news_bundle(force: bool = False) -> dict:
    """Aggregate crypto-news evidence with per-feed status + fallback chain."""
    feeds = {"cointelegraph_rss": fetch_cointelegraph(force),
             "binance_announcements": fetch_binance_announcements(force)}
    blocked = []
    for fid, url in (("coindesk_rss", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
                     ("theblock_rss", "https://www.theblock.co/rss.xml")):
        blocked.append((fid, _try_blocked(fid, url)))
    return {"feeds": feeds, "blocked_verbatim": blocked}


def _try_blocked(fid: str, url: str) -> dict:
    try:
        r = httpc.cached_get(fid, url, ttl_s=900, ext="xml")
        return {"status": "stale" if r.stale else "ok"}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}
