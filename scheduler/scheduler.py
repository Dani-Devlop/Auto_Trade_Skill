"""Scheduler: 24/7 unattended operation for the trading skill.

Provides AUTO session selection (sydney/tokyo/london/newyork, wrap-aware,
overlap = max quality), economic-calendar awareness (high-impact windows
block the affected symbols), a light periodic scan (zone approach alerts +
news blocks) and a graceful error policy: any failure pauses trading and
blocks new orders -- errors are logged, never retried silently (doctrine
section 14). Stdlib only, offline, deterministic.
"""
from __future__ import annotations

import datetime as _dt
import json
import pathlib
import time
from typing import Callable, Dict, List, Optional

from models import Zone

# (name, start_utc_hour, end_utc_hour exclusive with wrap, quality)
SESSIONS = [
    ("sydney", 21, 6, 0.5),
    ("tokyo", 0, 9, 0.7),
    ("london", 7, 16, 0.9),
    ("newyork", 12, 21, 1.0),
]

CRYPTO_SYMBOLS = {"BTCUSD", "ETHUSD", "BTCUSDT", "ETHUSDT"}

ZONE_BAND_FRAC = 0.003  # 0.3% approach band around a zone (no ATR available here)

_UTC = _dt.timezone.utc

# Error log lives next to this module so unattended runs stay self-contained.
ERROR_LOG_PATH = pathlib.Path(__file__).resolve().parent / "scheduler_errors.log"


def _norm_symbol(symbol: str) -> str:
    return str(symbol).upper().replace("/", "").replace(" ", "")


def _to_utc(now) -> _dt.datetime:
    """Accept datetime (naive = UTC) or unix epoch seconds; always return
    an aware UTC datetime."""
    if isinstance(now, _dt.datetime):
        return now.replace(tzinfo=_UTC) if now.tzinfo is None else now
    return _dt.datetime.fromtimestamp(float(now), tz=_UTC)


def active_sessions(now_utc) -> List[str]:
    """Names of sessions active at now_utc, wrap-aware (sydney 21 -> 06)."""
    hour = _to_utc(now_utc).hour
    names: List[str] = []
    for name, start, end, _q in SESSIONS:
        if start <= end:
            on = start <= hour < end
        else:  # wrap-around window, e.g. sydney 21 -> 06
            on = hour >= start or hour < end
        if on:
            names.append(name)
    return names


def session_quality(symbol: str, now_utc) -> float:
    """Effective session quality for a symbol at now_utc.

    Crypto trades around the clock at a flat 0.8; everything else gets the
    MAX quality among active sessions (London/New York overlap 12-16 stays
    1.0), or 0.3 when no session is active.
    """
    if _norm_symbol(symbol) in CRYPTO_SYMBOLS:
        return 0.8
    names = set(active_sessions(now_utc))
    best = 0.0
    for name, _s, _e, q in SESSIONS:
        if name in names:
            best = max(best, q)
    return best if best > 0 else 0.3


def best_session(symbol: str, now_utc) -> Optional[str]:
    """AUTO session pick: highest-quality active session for the symbol,
    "crypto-247" for crypto, or None when no session is active."""
    if _norm_symbol(symbol) in CRYPTO_SYMBOLS:
        return "crypto-247"
    active = active_sessions(now_utc)
    if not active:
        return None
    quality = {name: q for name, _s, _e, q in SESSIONS}
    return max(active, key=lambda name: quality[name])


def symbol_currencies(symbol: str) -> set:
    """Currencies whose news affects a symbol.

    EURUSD -> {"EUR","USD"}; USDJPY -> {"USD","JPY"}; XAUUSD/GOLD -> {"USD"};
    crypto -> {"global","USD"}; unknown symbols -> {"global"}.
    """
    s = _norm_symbol(symbol)
    if s in CRYPTO_SYMBOLS:
        return {"global", "USD"}
    metals = {"XAUUSD", "GOLD", "XAGUSD"}
    if s in metals:
        return {"USD"}
    if len(s) == 6:
        return {s[:3], s[3:]}
    return {"global"}


def _parse_calendar_dt(value) -> _dt.datetime:
    """Defensively parse a calendar timestamp: epoch int/float, numeric
    string, or ISO-8601 string ('Z' suffix allowed). Naive datetimes and
    ISO strings without offset are treated as UTC."""
    if isinstance(value, _dt.datetime):
        return _to_utc(value)
    if isinstance(value, (int, float)):
        return _dt.datetime.fromtimestamp(float(value), tz=_UTC)
    s = str(value).strip()
    if not s:
        raise ValueError("empty calendar timestamp")
    try:
        return _dt.datetime.fromtimestamp(float(s), tz=_UTC)
    except ValueError:
        pass
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    return _to_utc(_dt.datetime.fromisoformat(s))


class EconomicCalendar:
    """Minimal high-impact news calendar.

    events: list of dicts {"start", "end", "impact", "currency"} where
    start/end are ISO strings or epoch values, impact is
    "high"/"medium"/"low" and currency is an ISO code or "global".
    """

    def __init__(self, events: List[dict]):
        self.events: List[dict] = []
        for ev in events or []:
            self.events.append({
                "start": _parse_calendar_dt(ev["start"]),
                "end": _parse_calendar_dt(ev.get("end", ev["start"])),
                "impact": str(ev.get("impact", "low")).lower(),
                "currency": str(ev.get("currency", "global")),
            })

    def is_blocked(self, symbol: str, now,
                   currencies: Optional[Dict[str, set]] = None) -> bool:
        """True when `now` falls inside a high-impact window whose currency
        maps to the symbol (see symbol_currencies; the optional `currencies`
        dict overrides the built-in mapping)."""
        now_dt = _to_utc(now)
        if currencies is not None and symbol in currencies:
            cur = {str(c).lower() for c in currencies[symbol]}
        else:
            cur = {c.lower() for c in symbol_currencies(symbol)}
        for ev in self.events:
            if ev["impact"] != "high":
                continue
            if ev["currency"].lower() not in cur:
                continue
            if ev["start"] <= now_dt < ev["end"]:
                return True
        return False


def _zone_bounds(zone) -> "tuple[float, float]":
    if isinstance(zone, dict):
        return float(zone["top"]), float(zone["bottom"])
    return float(zone.top), float(zone.bottom)


def run_once(now, zones_by_symbol: Optional[Dict[str, List[Zone]]] = None,
             prices: Optional[Dict[str, float]] = None,
             calendar: Optional[EconomicCalendar] = None,
             state: Optional[dict] = None) -> dict:
    """One scheduling cycle: zone-approach alerts, session report and news
    blocks.

    - A symbol's price inside its zone's 0.3% approach band
      ([bottom*(1-0.003), top*(1+0.003)]) yields a "zone_approach" alert.
    - With a calendar, symbols inside a high-impact window for their
      currencies are added to news_blocked_symbols and get a "news_block"
      alert.
    - pause / block_new_orders are False on the happy path; errors are
      handled by guard()/run_forever() instead.
    """
    now_dt = _to_utc(now)
    zones_by_symbol = zones_by_symbol or {}
    prices = prices or {}
    symbols = sorted(set(zones_by_symbol) | set(prices))
    alerts: List[dict] = []
    news_blocked: List[str] = []
    for sym in symbols:
        price = prices.get(sym)
        zones = zones_by_symbol.get(sym) or []
        if price is not None:
            price_f = float(price)
            for zone in zones:
                top, bottom = _zone_bounds(zone)
                lo = bottom * (1.0 - ZONE_BAND_FRAC)
                hi = top * (1.0 + ZONE_BAND_FRAC)
                if lo <= price_f <= hi:
                    alerts.append({
                        "symbol": sym,
                        "type": "zone_approach",
                        "price": price_f,
                        "zone_top": top,
                        "zone_bottom": bottom,
                    })
        if calendar is not None and calendar.is_blocked(sym, now_dt):
            news_blocked.append(sym)
            alert = {"symbol": sym, "type": "news_block"}
            if price is not None:
                alert["price"] = float(price)
            alerts.append(alert)
    if isinstance(state, dict):
        state["last_run"] = now_dt.isoformat()
    return {
        "alerts": alerts,
        "sessions": active_sessions(now_dt),
        "news_blocked_symbols": news_blocked,
        "pause": False,
        "block_new_orders": False,
    }


def guard(fn: Callable, *a, **k) -> dict:
    """Run fn(*a, **k); on ANY exception return a pause dict.

    Errors pause the bot and block new orders -- never a silent retry
    (doctrine section 14). Successful dict results pass through unchanged;
    other results are wrapped as {"ok": True, "result": ...}.
    """
    try:
        result = fn(*a, **k)
    except Exception as exc:  # noqa: BLE001 - any failure must pause trading
        return {
            "error": str(exc)[:200],
            "error_type": exc.__class__.__name__,
            "pause": True,
            "block_new_orders": True,
        }
    if isinstance(result, dict):
        return result
    return {"ok": True, "result": result}


def run_forever(interval_seconds: float = 60, max_cycles: Optional[int] = None,
                **run_once_kwargs) -> dict:
    """Simple scheduling loop.

    Calls run_once(**run_once_kwargs) every interval_seconds. On exception the
    error is appended to scheduler_errors.log and the bot is paused (no new
    orders are scheduled) but the loop keeps running. Exits after max_cycles
    cycles (None = run forever). Returns {"cycles", "paused"}.
    """
    cycles = 0
    paused = False
    while max_cycles is None or cycles < max_cycles:
        cycles += 1
        try:
            run_once(**run_once_kwargs)
            paused = False
        except Exception as exc:  # noqa: BLE001 - log, pause, keep the loop
            paused = True
            entry = {
                "ts": time.time(),
                "cycle": cycles,
                "error": str(exc)[:200],
                "error_type": exc.__class__.__name__,
            }
            try:
                with open(ERROR_LOG_PATH, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(entry, sort_keys=True) + "\n")
            except OSError:
                pass
        if max_cycles is not None and cycles >= max_cycles:
            break
        time.sleep(max(0.0, float(interval_seconds)))
    return {"cycles": cycles, "paused": paused}
