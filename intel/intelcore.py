"""intel/intelcore.py — paths, feed registry, staleness policy (v9 F1).

Feeds registry (feeds.json) fields per feed id:
  tier       : "live" (free public, live-tested) | "key_off" (works, but needs a
               key the owner has not supplied -> OFF default, honest WAIT)
               | "blocked" (verbatim probe evidence: 403/401/DNS/timeout -> WAIT)
  ttl_s      : cache time-to-live before payload counts stale
  backoff    : retry base seconds (exponential, capped, jittered)
  fallbacks  : ordered fallback feed ids for the same evidence need
  category   : forex_calendar | cot | sentiment | crypto_news | onchain | whale | prediction | data_fx

Staleness policy (v9 F1): dead feed => WAIT or cached+staleness-flag; NEVER
fabricate. A bundle entry carries {"status": ok|stale|wait|key_off|blocked,
"fetched_at", "sha256_12", "age_s", "source_url"} — every number downstream must
trace to this provenance.
"""
from __future__ import annotations

import json
import pathlib
import time

INTEL_DIR = pathlib.Path(__file__).resolve().parent
CACHE_DIR = INTEL_DIR / "cache"
FIXTURES_DIR = INTEL_DIR / "fixtures"
ROOT = INTEL_DIR.parent
FEEDS_JSON = INTEL_DIR / "feeds.json"
MANIFEST = INTEL_DIR / "CACHE_MANIFEST.json"


def load_feeds() -> dict:
    return json.loads(FEEDS_JSON.read_text())


def load_config() -> dict:
    """Merge config.example.json with trader/config.json when present."""
    cfg = {}
    for p in (ROOT / "config.example.json", ROOT / "trader" / "config.json"):
        try:
            cfg.update(json.loads(p.read_text()))
        except Exception:
            pass
    return cfg


def read_manifest() -> dict:
    try:
        return json.loads(MANIFEST.read_text())
    except Exception:
        return {"entries": {}}


def feed_status(feed_id: str, feeds: dict | None = None, now: float | None = None) -> dict:
    """Provenance for one feed from CACHE_MANIFEST + registry (no network)."""
    feeds = feeds if feeds is not None else load_feeds()
    spec = feeds.get(feed_id, {})
    ent = read_manifest().get("entries", {}).get(feed_id, {})
    now = time.time() if now is None else now
    if not ent.get("fetched_at_ts"):
        return {"feed": feed_id, "status": spec.get("tier", "unknown"),
                "age_s": None, "stale": True, "fetched_at": None,
                "sha256_12": None, "source_url": spec.get("url")}
    age = now - ent["fetched_at_ts"]
    ttl = float(spec.get("ttl_s", 900))
    return {"feed": feed_id, "status": "stale" if age > ttl else "ok",
            "age_s": round(age, 1), "stale": age > ttl,
            "fetched_at": ent.get("fetched_at"), "sha256_12": ent.get("sha256_12"),
            "source_url": ent.get("url", spec.get("url"))}


def status_line() -> str:
    """One-line per-feed summary for §2 reports (honest coverage view)."""
    feeds = load_feeds()
    parts = []
    for fid, spec in sorted(feeds.items()):
        st = feed_status(fid, feeds)
        parts.append("%s=%s" % (fid, st["status"] if st["status"] != "unknown" else spec.get("tier")))
    return " ".join(parts)
