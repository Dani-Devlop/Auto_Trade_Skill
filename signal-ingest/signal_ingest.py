"""Signal ingest: parse external signal messages into structured candidates.

External signals are candidates ONLY. They are never trusted and never traded
directly: every candidate must still pass the full gate engine, including gate
G12, which validates the source against our OWN backtest of that source's
signal history. Sources whose own-backtest score is below the configured
minimum are blocked by G12 -- never trust claimed performance (doctrine
section 1.2).

Stdlib only, offline, deterministic.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import time
from typing import Dict, List, Optional, Set

from models import Candle, SourceRecord

SOURCE_TYPES = {"telegram", "youtube", "instagram", "x", "web"}

# --------------------------------------------------------------------------
# Symbol parsing: FX pairs allow an optional "/" or space between the legs;
# crypto also arrives quoted in USDT; gold arrives as XAUUSD or GOLD.
# --------------------------------------------------------------------------
_SYMBOL_RE = re.compile(
    r"\b(?:(?:EUR|GBP|AUD|NZD)[\s/]?USD|USD[\s/]?(?:JPY|CAD|CHF)"
    r"|XAUUSD|GOLD|XAGUSD|BTCUSDT|BTCUSD|ETHUSDT|ETHUSD)\b",
    re.IGNORECASE,
)
_DIRECTION_RE = re.compile(r"\b(buy|long|sell|short)\b", re.IGNORECASE)
_NUM = r"(-?\d+(?:\.\d+)?)"
# Entry number: prefer an explicit "entry" keyword, then "@", then bare "at"
# (preferring "entry" avoids grabbing the stop/tp price from loose phrasing).
_ENTRY_KW_RE = re.compile(r"\bentry\b\s*(?:@|:|at)?\s*" + _NUM, re.IGNORECASE)
_AT_SIGN_RE = re.compile(r"@\s*" + _NUM)
_AT_WORD_RE = re.compile(r"\bat\b\s*(?:@|:)?\s*" + _NUM, re.IGNORECASE)
_SL_RE = re.compile(r"\b(?:sl|stop)\b\s*(?:@|:|at)?\s*" + _NUM, re.IGNORECASE)
_TP_RE = re.compile(r"\b(?:tp|target|take\s+profit)\b\s*(?:@|:|at)?\s*" + _NUM, re.IGNORECASE)

_CANONICAL = {"GOLD": "XAUUSD", "BTCUSDT": "BTCUSD", "ETHUSDT": "ETHUSD"}


def _canonical_symbol(raw: str) -> str:
    """Normalize a raw symbol match (GOLD -> XAUUSD, BTCUSDT -> BTCUSD, ...)."""
    compact = re.sub(r"[\s/]+", "", raw.upper())
    return _CANONICAL.get(compact, compact)


def _first_float(pattern: "re.Pattern[str]", text: str) -> Optional[float]:
    m = pattern.search(text)
    if m is None:
        return None
    try:
        return float(m.group(1))
    except (ValueError, IndexError):
        return None


def extract_signal(text: str) -> Optional[dict]:
    """Extract {"symbol","direction","entry","sl","tp"} from free text.

    Symbols: major FX pairs (with optional "/" or space between legs),
    XAUUSD/GOLD, BTCUSD/ETHUSD (also USDT quotes, canonicalized).
    Direction: buy|long -> "long", sell|short -> "short".
    Numbers: first float after the entry/at/@, sl/stop and tp/target/
    take-profit keywords.

    Returns None when no symbol or no direction keyword is found; entry, sl
    and tp are None when their keyword+number pair is missing.
    """
    if not isinstance(text, str) or not text:
        return None
    sym = _SYMBOL_RE.search(text)
    if sym is None:
        return None
    d = _DIRECTION_RE.search(text)
    if d is None:
        return None
    direction = "long" if d.group(1).lower() in ("buy", "long") else "short"
    entry = _first_float(_ENTRY_KW_RE, text)
    if entry is None:
        entry = _first_float(_AT_SIGN_RE, text)
    if entry is None:
        entry = _first_float(_AT_WORD_RE, text)
    sl = _first_float(_SL_RE, text)
    tp = _first_float(_TP_RE, text)
    return {
        "symbol": _canonical_symbol(sym.group(0)),
        "direction": direction,
        "entry": entry,
        "sl": sl,
        "tp": tp,
    }


class SourceRegistry:
    """Registry of external signal sources (20-100 sources expected).

    Each source is a SourceRecord; its g12_score/history_n are filled in by
    our own backtest of the source's history (see backtest_source_score) --
    never from anything the source claims about itself.
    """

    def __init__(self, max_sources: int = 100):
        max_sources = int(max_sources)
        if max_sources < 1:
            raise ValueError("max_sources must be >= 1")
        self.max_sources = max_sources
        self.sources: Dict[str, SourceRecord] = {}

    def add_source(self, sid: str, stype: str, name: str) -> SourceRecord:
        """Register a source; raises ValueError on unknown type or when the
        registry is already at max_sources (users may register 20-100)."""
        if stype not in SOURCE_TYPES:
            raise ValueError("unknown source type: %r (expected one of %s)"
                             % (stype, sorted(SOURCE_TYPES)))
        if sid not in self.sources and len(self.sources) >= self.max_sources:
            raise ValueError("source registry full: max_sources=%d"
                             % self.max_sources)
        rec = SourceRecord(id=sid, type=stype, name=name)
        self.sources[sid] = rec
        return rec

    def mark_score(self, sid: str, score: float, n: int, now_ts: Optional[float] = None) -> SourceRecord:
        """Store our own-backtest G12 score (0..1) and sample count for a
        source. Raises KeyError for an unknown sid. Records scoring time so
        track-record decay (see decay_scores) can age the score."""
        rec = self.sources[sid]
        rec.g12_score = float(score)
        rec.history_n = int(n)
        rec.live_track["last_scored_ts"] = float(now_ts if now_ts is not None else time.time())
        return rec

    def decay_scores(self, now_ts: float, half_life_days: float = 30.0,
                     neutral: float = 0.5) -> Dict[str, dict]:
        """v9 F2: track-record scores DECAY toward the neutral prior with a
        half-life since the last own-backtest refresh; they GROW only via a
        fresh mark_score(). Sources never scored (no timestamp) are left
        untouched and reported as never_scored. Returns per-source detail —
        the DECAYED value is what the candidate builder must feed gate G12.

        effective = neutral + (g12_score - neutral) * 0.5 ** (age_days / half_life)
        """
        if half_life_days <= 0:
            raise ValueError("half_life_days must be > 0")
        out: Dict[str, dict] = {}
        for sid, rec in self.sources.items():
            ts = rec.live_track.get("last_scored_ts")
            before = rec.g12_score
            if ts is None:
                out[sid] = {"before": before, "after": before,
                            "age_days": None, "state": "never_scored"}
                continue
            age_days = max(0.0, (float(now_ts) - float(ts)) / 86400.0)
            eff = neutral + (before - neutral) * (0.5 ** (age_days / float(half_life_days)))
            eff = max(0.0, min(1.0, eff))
            rec.g12_score = eff  # stored score ages; mark_score() refreshes it
            out[sid] = {"before": round(before, 6), "after": round(eff, 6),
                        "age_days": round(age_days, 2), "state": "decayed"}
        return out

    def to_dict(self) -> dict:
        return {
            "max_sources": self.max_sources,
            "sources": {sid: rec.to_dict() for sid, rec in self.sources.items()},
        }

    def save(self, path) -> None:
        p = pathlib.Path(path)
        if str(p.parent):
            p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(self.to_dict(), indent=2, sort_keys=True),
                     encoding="utf-8")

    @classmethod
    def from_file(cls, path) -> "SourceRegistry":
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        reg = cls(max_sources=int(data.get("max_sources", 100)))
        for sid, d in data.get("sources", {}).items():
            rec = SourceRecord(
                id=str(d.get("id", sid)),
                type=str(d.get("type", "web")),
                name=str(d.get("name", sid)),
                g12_score=float(d.get("g12_score", 0.0)),
                history_n=int(d.get("history_n", 0)),
                live_track=dict(d.get("live_track", {}) or {}),
            )
            reg.sources[sid] = rec
        return reg


def ingest_message(registry: SourceRegistry, source_id: str, text: str,
                   ts: float, seen: Optional[Set[str]] = None) -> Optional[dict]:
    """Turn one message into a deduplicated signal candidate, or None.

    - registry must contain source_id (KeyError otherwise).
    - extract_signal failure -> None.
    - dedupe key = sha1("source|symbol|direction|round(entry,5)|day") where
      day = int(ts) // 86400. A duplicate returns None and never overwrites
      the previously stored entry; the seen set is created when not provided.
    - New candidates carry external=True: they are proposals only and must
      still pass the full gate engine (incl. G12) before anything else.
    """
    if source_id not in registry.sources:
        raise KeyError("unknown source_id: %r" % (source_id,))
    sig = extract_signal(text)
    if sig is None:
        return None
    entry = sig.get("entry")
    if isinstance(entry, (int, float)):
        entry_part = round(float(entry), 5)
    else:
        entry_part = "none"
    raw = "%s|%s|%s|%s|%d" % (source_id, sig["symbol"], sig["direction"],
                              entry_part, int(ts) // 86400)
    key = hashlib.sha1(raw.encode("utf-8")).hexdigest()
    if seen is None:
        seen = set()
    if key in seen:
        return None  # duplicate within the same day: ignore, never overwrite
    seen.add(key)
    return {
        "source": source_id,
        "symbol": sig["symbol"],
        "direction": sig["direction"],
        "entry": sig.get("entry"),
        "sl": sig.get("sl"),
        "tp": sig.get("tp"),
        "ts": float(ts),
        "dedupe_key": key,
        "external": True,
    }


def backtest_source_score(signals: List[dict], candles: List[Candle],
                          cost_frac: float = 0.0004) -> float:
    """Score a source by replaying its signals against the symbol's candles.

    For each signal: the entry candle is the first candle with ts >= signal
    ts; entry = signal entry (or that candle's open when missing); risk =
    |entry - sl|; reward = 3 * risk (fixed RR-3 bracket). Scanning up to 100
    bars (including the entry bar): hit TP -> win, hit SL -> loss (SL wins
    same-bar ties, conservatively); neither -> discarded. Per-trade cost is
    cost_frac * entry, subtracted from the trade pnl.

    score = 0.6 * win_rate + 0.4 * min(pf / 2, 1)
            - min(avg_cost / expectancy, 0.2)   [only when expectancy > 0]
    With fewer than 20 evaluated trades the score is halved (insufficient
    history penalty, G12). Result is clamped to 0..1.

    Sources scoring below the configured minimum are blocked by gate G12 --
    never trust claimed performance (doctrine section 1.2).
    """
    wins = 0
    losses = 0
    gross_win = 0.0
    gross_loss = 0.0
    total_cost = 0.0
    for sig in signals or []:
        if not isinstance(sig, dict):
            continue
        ts = sig.get("ts", 0.0) or 0.0
        start = None
        for i, candle in enumerate(candles or []):
            if candle.ts >= ts:
                start = i
                break
        if start is None:
            continue
        candle = candles[start]
        entry = sig.get("entry")
        if entry is None:
            entry = candle.open
        sl = sig.get("sl")
        if entry is None or sl is None:
            continue
        entry = float(entry)
        sl = float(sl)
        risk = abs(entry - sl)
        if risk <= 0.0:
            continue
        direction = (sig.get("direction") or "long").lower()
        reward = 3.0 * risk
        if direction == "short":
            tp_price = entry - reward
            sl_price = entry + risk
        else:
            tp_price = entry + reward
            sl_price = entry - risk
        cost = cost_frac * entry
        outcome = None
        limit = min(len(candles), start + 100)
        for j in range(start, limit):
            bar = candles[j]
            if direction == "short":
                hit_sl = bar.high >= sl_price
                hit_tp = bar.low <= tp_price
            else:
                hit_sl = bar.low <= sl_price
                hit_tp = bar.high >= tp_price
            if hit_sl:  # conservative: same-bar ties go to the stop
                outcome = "loss"
                break
            if hit_tp:
                outcome = "win"
                break
        if outcome is None:
            continue  # bracket never resolved within 100 bars: discard
        total_cost += cost
        if outcome == "win":
            wins += 1
            gross_win += reward - cost
        else:
            losses += 1
            gross_loss += risk + cost
    n = wins + losses
    if n == 0:
        return 0.0
    win_rate = wins / n
    expectancy = (gross_win - gross_loss) / n
    if gross_loss > 0:
        pf = gross_win / gross_loss
    else:
        pf = 1e9 if gross_win > 0 else 0.0
    score = 0.6 * win_rate + 0.4 * min(pf / 2.0, 1.0)
    avg_cost = total_cost / n
    if expectancy > 0 and avg_cost > 0:
        score -= min(avg_cost / expectancy, 0.2)
    if n < 20:
        score *= 0.5
    return max(0.0, min(1.0, score))
