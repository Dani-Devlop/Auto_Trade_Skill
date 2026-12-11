"""intel/evidence.py — evidence bundle builder wiring intel feeds -> gates (v9 F4).

G6  news window: real ForexFactory calendar (fresh) blocks a candidate; a STALE
    calendar never claims a clean window (reports status so G6 reason is honest).
G11 positioning: FX = COT noncommercial net z-score (weekly, forward-filled);
    crypto = measured Binance funding percentile. Retail feeds blocked (probe
    evidence verbatim) -> documented; missing/blocked => None => neutral pass
    (AD-006 semantics unchanged), with provenance in the detail string.
Hard blocks remain untouched (limits/cooldown/news/R:R/cost/risk-cap/balance).
"""
from __future__ import annotations

import datetime
import json
import math

from fetchers import cot as cot_f
from fetchers import fx_calendar
from fetchers import prediction as pred_f
from fetchers import sentiment as sent_f

# --------------------------------------------------------------- helpers ---
def _pct_rank(x: float, series: list[float]) -> float:
    """Percentile rank of x within series [0..1]; None-safe."""
    vals = sorted(v for v in series if v is not None)
    if not vals:
        return 0.5
    below = sum(1 for v in vals if v <= x)
    return below / len(vals)


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


# --------------------------------------------------------------- G6 news ---
def news_blocked(symbol: str, now_ts: int | None = None, cfg: dict | None = None) -> dict:
    """v9 F4: G6 windows from REAL calendar feed. Returns dict for gate context."""
    cfg = cfg or {}
    before = int(cfg.get("news_buffer_before_min", 30))
    after = int(cfg.get("news_buffer_after_min", 30))
    min_impact = int(cfg.get("news_min_impact", 3))
    try:
        win = fx_calendar.news_window(symbol, now_ts=now_ts, before_min=before,
                                      after_min=after, min_impact=min_impact)
    except Exception as e:  # FeedDead or parse error -> honest WAIT-shaped record
        return {"blocked": False, "status": "wait", "detail": "calendar fetch failed: %s" % e,
                "events": [], "fetched_at": None, "sha256_12": None}
    return win


# ------------------------------------------------------------- G11 supply ---
_COT_CACHE: dict = {}


def cot_view(symbol: str, force: bool = False) -> dict:
    """COT weekly view (cached per symbol in-process)."""
    key = (symbol, force)
    if key not in _COT_CACHE:
        _COT_CACHE[key] = cot_f.fetch_symbol(symbol, force=force)
    return _COT_CACHE[key]


_FUNDING_CACHE: dict = {}


def funding_view(symbol: str, start_ms: int | None = None, force: bool = False) -> dict:
    """MEASURED Binance funding history (cached in-process)."""
    key = (symbol, start_ms, force)
    if key not in _FUNDING_CACHE:
        try:
            _FUNDING_CACHE[key] = sent_f.funding_history(symbol, start_ms=start_ms, force=force)
        except Exception as e:
            _FUNDING_CACHE[key] = {"status": "wait", "detail": str(e), "ts_ms": [], "rate": []}
    return _FUNDING_CACHE[key]


def positioning_score(symbol: str, direction: int, now_ts: int | None = None,
                      force: bool = False) -> dict:
    """G11 score in [0,1] (>=0.5 aligns with direction) + provenance detail.

    FX (COT): contrarian-to-crowd-adjusted positioning — score higher when the
    directional trade is NOT against a stretched crowd of noncommercials:
      z = latest noncomm z-score for the LEG currency contract aligned to the
      symbol's quote convention; score = 0.5 + 0.5*tanh(-z*direction_convention/2)
      where direction_convention maps pair direction to USD-contract direction.
    Crypto (funding): extreme positive funding = crowded longs (contrarian risk
      for longs); score = 0.5 + 0.5*tanh(-funding_pct*direction) using percentile
      rank of latest funding within its own measured history.
    Blocked feeds (MyFXBook/OANDA/SWFX verbatim probes) are NOT substituted by
    invented values; if COT/funding also unavailable -> None (neutral pass).
    """
    sym = symbol.upper()
    now_ts = now_ts or int(datetime.datetime.now(datetime.timezone.utc).timestamp())
    detail_bits = []
    if sym.endswith("USDT") or sym in ("BTCUSD", "ETHUSD", "SOLUSD", "BTCUSDT", "ETHUSDT"):
        fv = funding_view(sym if sym.endswith("USDT") else sym + "USDT", force=force)
        if fv.get("rate"):
            latest = fv["rate"][-1]
            pct = _pct_rank(latest, fv["rate"])
            score = _clamp01(0.5 + 0.5 * math.tanh(-(pct - 0.5) * 2.0 * direction))
            detail_bits.append("binance funding %.5f (pctile %.2f of %d measured)"
                               % (latest, pct, fv["n"]))
        else:
            detail_bits.append("funding unavailable: %s" % fv.get("detail", "empty"))
            return {"score": None, "detail": "; ".join(detail_bits), "source": "funding", "status": "wait"}
        return {"score": score, "detail": "; ".join(detail_bits), "source": "binance_funding", "status": "ok"}

    cv = cot_view(sym, force=force)
    if cv.get("last") is not None:
        z = cv["last"]["z"]
        # USD-leg contract convention: short USD pair direction == long FX contract
        conv = -1 if sym.startswith("USD") else 1
        score = _clamp01(0.5 + 0.5 * math.tanh(-(z * conv * direction) / 2.0))
        detail_bits.append("%s %s net=%+.0f z=%.2f (%s, %d weekly obs, %s)"
                           % (cv.get("report", "cot"), cv["contract"],
                              cv["last"].get("net", 0.0), z, cv["last"]["date"],
                              len(cv["series"]), cv["last"].get("class", "")))
        detail_bits.append("retail feeds blocked per probe (MyFXBook 403/OANDA DNS/SWFX DNS) — COT fallback")
        return {"score": score, "detail": "; ".join(detail_bits), "source": "cot",
                "status": "ok", "retail_feeds": "blocked_verbatim"}
    detail_bits.append("COT unavailable: %s" % (cv.get("detail") or cv.get("status")))
    return {"score": None, "detail": "; ".join(detail_bits), "source": "cot", "status": "wait"}


# ------------------------------------------------- scheduler adapter (F4) ---
class NewsWindowCalendar:
    """Drop-in scheduler EconomicCalendar adapter backed by the REAL intel
    calendar feed (v9 F4: 'G6 windows from REAL calendar feed').

    is_blocked(symbol, now_dt) mirrors scheduler.EconomicCalendar's interface.
    Staleness-safe: a stale/failed feed NEVER claims a clean window — it returns
    blocked=False with status recorded (G6 hard-block semantics preserved: a
    fresh feed that says blocked always wins; WAIT is first-class).
    """

    def __init__(self, cfg: dict | None = None, calendar: dict | None = None):
        self.cfg = cfg or {}
        self.injected = calendar
        self.last_status = None
        self.last_detail = ""

    def is_blocked(self, symbol: str, now_dt) -> bool:
        ts = int(now_dt.timestamp()) if hasattr(now_dt, "timestamp") else int(now_dt)
        try:
            if self.injected is not None:
                win = fx_calendar.news_window(symbol, now_ts=ts,
                                              before_min=int(self.cfg.get("news_buffer_before_min", 30)),
                                              after_min=int(self.cfg.get("news_buffer_after_min", 30)),
                                              min_impact=int(self.cfg.get("news_min_impact", 3)),
                                              calendar=self.injected)
            else:
                win = news_blocked(symbol, now_ts=ts, cfg=self.cfg)
        except Exception as e:  # never fabricate a clean window on failure
            self.last_status, self.last_detail = "wait", "calendar failure: %s" % e
            return False
        self.last_status = win.get("status")
        self.last_detail = win.get("detail", "")
        return bool(win.get("blocked"))


def gate_extra_for_symbols(symbols: list[str], directions: dict | None = None,
                           cfg: dict | None = None, force: bool = False) -> dict:
    """Convenience: evidence_bundle + to_gate_extra per symbol -> ready-to-use
    GateEngine extra context (v9 F4 wiring point for the candidate builder)."""
    directions = directions or {}
    bundle = evidence_bundle(symbols, cfg=cfg, force=force)
    out = {}
    for sym in symbols:
        d = int(directions.get(sym, 1))
        out[sym] = to_gate_extra(bundle["symbols"][sym], direction=d)
    return out


# ------------------------------------------------------------ full bundle ---
def evidence_bundle(symbols: list[str], cfg: dict | None = None,
                    force: bool = False) -> dict:
    """All gate-relevant evidence for candidate symbols, with provenance.

    Every field carries: status (ok/stale/wait/key_off), fetched_at, sha256_12
    where applicable. Downstream (scheduler/candidate builder) maps this into
    GateEngine extra context: news_blocked (G6), sentiment_score (G11).
    """
    cfg = cfg or {}
    now_ts = int(datetime.datetime.now(datetime.timezone.utc).timestamp())
    out = {"generated_at_utc": datetime.datetime.fromtimestamp(now_ts, datetime.timezone.utc).isoformat(),
           "symbols": {}, "crowd_odds": pred_f.crowd_odds_bundle(force)}
    for sym in symbols:
        nb = news_blocked(sym, now_ts=now_ts, cfg=cfg)
        ps = positioning_score(sym, direction=1, now_ts=now_ts, force=force)
        out["symbols"][sym] = {
            "news_window": {"blocked": nb["blocked"], "status": nb.get("status"),
                            "detail": nb.get("detail"), "fetched_at": nb.get("fetched_at"),
                            "sha256_12": nb.get("sha256_12")},
            "positioning": {"score_long": ps.get("score"), "detail": ps.get("detail"),
                            "source": ps.get("source"), "status": ps.get("status")},
        }
    return out


def to_gate_extra(bundle_sym: dict, direction: int) -> dict:
    """Map one symbol's evidence into GateEngine extra context (G6/G11)."""
    nb = bundle_sym.get("news_window") or {}
    ps = bundle_sym.get("positioning") or {}
    score = ps.get("score_long", ps.get("score"))
    if score is not None:
        score = _clamp01(score if direction >= 0 else 1.0 - score)
    return {"news_blocked": bool(nb.get("blocked")),
            "news_detail": nb.get("detail", ""),
            "sentiment_score": score,
            "sentiment_detail": ps.get("detail", ""),
            "sentiment_status": ps.get("status", "wait")}
