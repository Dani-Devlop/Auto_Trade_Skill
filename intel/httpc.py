"""intel/httpc.py — stdlib HTTP with polite retries, backoff, gzip, sha256 cache.

Contract:
- http_get(url, timeout, retries, backoff_base): exponential backoff + jitter,
  honors Retry-After on 429/503, raises FeedDead with verbatim error on failure.
- cached_get(feed_id, url, ttl_s, force): cache-first; stale cache is served with
  stale=True (v9 "cached+staleness-flag"); fresh fetch on miss.
- every successful payload lands in intel/cache/<feed_id>.<ext> and is registered
  into CACHE_MANIFEST.json (sha256_12, bytes, url, fetched_at) — manifest committed.
"""
from __future__ import annotations

import datetime
import gzip
import hashlib
import json
import random
import time
import urllib.error
import urllib.request

from intelcore import CACHE_DIR, MANIFEST

UA = "Mozilla/5.0 (X11; Linux x86_64) ATS-intel/1.0 (stdlib; personal research)"
MAX_RETRY_SLEEP = 20.0


class FeedDead(RuntimeError):
    """Raised when a feed is unreachable after retries. Carries verbatim error."""

    def __init__(self, feed_id: str, url: str, error: str, status=None):
        super().__init__("[%s] %s -> %s (status=%s)" % (feed_id, url, error, status))
        self.feed_id = feed_id
        self.url = url
        self.error = error
        self.status = status


def now_utc() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc)


def sha12(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()[:12]


def _manifest_read() -> dict:
    try:
        return json.loads(MANIFEST.read_text())
    except Exception:
        return {"entries": {}}


def _manifest_write(m: dict) -> None:
    m["updated_at_utc"] = now_utc().isoformat()
    MANIFEST.write_text(json.dumps(m, indent=1, sort_keys=True))


def http_get(url: str, timeout: float = 15.0, retries: int = 2,
             backoff_base: float = 1.5, headers: dict | None = None,
             feed_id: str = "adhoc") -> tuple[int, bytes, float]:
    """Polite GET. Returns (status, body, elapsed_ms). Raises FeedDead verbatim."""
    h = {"User-Agent": UA, "Accept-Encoding": "gzip"}
    h.update(headers or {})
    last_err, last_status = "unknown", None
    for attempt in range(retries + 1):
        t0 = time.time()
        req = urllib.request.Request(url, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip" or raw[:2] == b"\x1f\x8b":
                    try:
                        raw = gzip.decompress(raw)
                    except OSError:
                        pass
                return int(r.status), raw, (time.time() - t0) * 1000.0
        except urllib.error.HTTPError as e:
            last_status = int(e.code)
            body = b""
            if hasattr(e, "read"):
                try:
                    body = e.read()[:300]
                except Exception:
                    pass
            last_err = "HTTPError %s %s" % (e.code, body.decode("utf-8", "replace")[:160])
            if e.code in (429, 503) and attempt < retries:
                ra = e.headers.get("Retry-After") if e.headers else None
                wait = float(ra) if ra and str(ra).isdigit() else backoff_base * (2 ** attempt)
                time.sleep(min(wait, MAX_RETRY_SLEEP) + random.uniform(0, 0.5))
                continue
            if e.code < 500:
                break  # terminal 4xx: never hammer a rejecting host
        except Exception as e:  # noqa: BLE001
            last_err = "%s: %s" % (type(e).__name__, str(e)[:160])
            if attempt < retries:
                time.sleep(min(backoff_base * (2 ** attempt), MAX_RETRY_SLEEP)
                           + random.uniform(0, 0.5))
    raise FeedDead(feed_id, url, last_err, last_status)


class CacheResult:
    __slots__ = ("feed_id", "payload", "stale", "fetched_at", "sha256_12", "url",
                 "from_cache", "status", "dead_note")

    def __init__(self, **kw):
        for k in self.__slots__:
            setattr(self, k, kw.get(k))


def cached_get(feed_id: str, url: str, ttl_s: float = 900.0, force: bool = False,
               ext: str = "json", headers: dict | None = None, **kw) -> CacheResult:
    """Cache-first GET. Dead feed => cached+stale flag (honest); miss+dead => FeedDead."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / ("%s.%s" % (feed_id, ext))
    man = _manifest_read()
    ent = man.get("entries", {}).get(feed_id, {})
    now = time.time()
    fetched_ts = ent.get("fetched_at_ts")
    if not force and cache_path.exists() and fetched_ts and (now - fetched_ts) < ttl_s:
        return CacheResult(feed_id=feed_id, payload=cache_path.read_bytes(), stale=False,
                           fetched_at=ent.get("fetched_at"), sha256_12=ent.get("sha256_12"),
                           url=url, from_cache=True, status=ent.get("status"), dead_note=None)
    try:
        status, body, _ms = http_get(url, headers=headers, feed_id=feed_id, **kw)
    except FeedDead as e:
        if cache_path.exists():
            return CacheResult(feed_id=feed_id, payload=cache_path.read_bytes(), stale=True,
                               fetched_at=ent.get("fetched_at"), sha256_12=ent.get("sha256_12"),
                               url=url, from_cache=True, status="stale-after-dead",
                               dead_note=e.error)
        raise
    cache_path.write_bytes(body)
    digest = sha12(body)
    ent = {"url": url, "status": status, "bytes": len(body), "sha256_12": digest,
           "fetched_at": now_utc().isoformat(), "fetched_at_ts": now}
    man.setdefault("entries", {})[feed_id] = ent
    _manifest_write(man)
    return CacheResult(feed_id=feed_id, payload=body, stale=False,
                       fetched_at=ent["fetched_at"], sha256_12=digest,
                       url=url, from_cache=False, status=status, dead_note=None)
