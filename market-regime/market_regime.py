"""Market regime classification for the chart-surgeon trading skill.

Deterministic, stdlib-only trend/bias tooling:
- ema(): standard exponential moving average seeded with an SMA
- atr(): Wilder-smoothed Average True Range
- classify(): trend state ("up" | "down" | "range") plus strength for one timeframe
- bias_map(): per-timeframe trend map
- aligns(): conservative multi-timeframe alignment check that feeds gate G1

Plain imports (`import market_regime`) work after `import bootstrap`
(see bootstrap.py), which puts this directory on sys.path.
"""
from __future__ import annotations

from typing import Dict, List, Sequence

from models import Candle

TF_ORDER = ("W1", "D1", "H4", "H1", "M15", "M5", "M1")


def ema(values: Sequence[float], period: int) -> List[float]:
    """Standard EMA seeded with the SMA of the first `period` values.

    Returns a float list the same length as `values`. Positions before the
    SMA seed are forward-filled with the seed so the output is always a
    list[float]. `period` is clamped to [1, len(values)].
    """
    if not values:
        return []
    period = max(1, min(int(period), len(values)))
    out: List[float] = [0.0] * len(values)
    seed = sum(values[:period]) / float(period)
    for i in range(period):
        out[i] = seed
    k = 2.0 / (period + 1.0)
    prev = seed
    for i in range(period, len(values)):
        prev = values[i] * k + prev * (1.0 - k)
        out[i] = prev
    return out


def atr(candles: List[Candle], period: int = 14) -> float:
    """Wilder-smoothed Average True Range (last value) of `candles`.

    True Range is max(high-low, |high-prev_close|, |low-prev_close|); the
    first bar's TR is its high-low. The ATR is seeded with the SMA of the
    first `period` TRs, then smoothed the Wilder way. With fewer bars than
    `period` the available bars are averaged. Empty input returns 0.0.
    """
    if not candles:
        return 0.0
    trs: List[float] = []
    prev_close = candles[0].close
    for i, c in enumerate(candles):
        if i == 0:
            tr = c.high - c.low
        else:
            tr = max(c.high - c.low, abs(c.high - prev_close), abs(c.low - prev_close))
        trs.append(tr)
        prev_close = c.close
    period = max(1, min(int(period), len(trs)))
    a = sum(trs[:period]) / float(period)
    for tr in trs[period:]:
        a = (a * (period - 1) + tr) / float(period)
    return a


def classify(candles: List[Candle]) -> dict:
    """Classify the regime of one candle series.

    Returns a dict with keys:
    - "trend": "up" | "down" | "range" (up when ema20 > ema50 > ema200 and
      the ema20 slope over its last 5 values is positive; down mirrored;
      otherwise range)
    - "strength": |ema20-ema50|/atr clamped to 0..1 (0.0 when atr is 0)
    - "atr": Wilder ATR(14)
    - "ema20", "ema50", "ema200": last EMA values
    - "ema200_partial": True when fewer than 200 candles (ema200 then
      computed over the available data)
    - "bars": number of candles
    """
    closes = [c.close for c in candles]
    n = len(closes)
    if n == 0:
        return {"trend": "range", "strength": 0.0, "atr": 0.0, "ema20": 0.0,
                "ema50": 0.0, "ema200": 0.0, "ema200_partial": True, "bars": 0}
    e20 = ema(closes, 20)
    e50 = ema(closes, 50)
    e200 = ema(closes, 200)
    ema20, ema50, ema200 = e20[-1], e50[-1], e200[-1]
    slope = e20[-1] - e20[-5] if n >= 5 else 0.0
    if ema20 > ema50 > ema200 and slope > 0.0:
        trend = "up"
    elif ema20 < ema50 < ema200 and slope < 0.0:
        trend = "down"
    else:
        trend = "range"
    a = atr(candles, 14)
    if a <= 0.0:
        strength = 0.0
    else:
        strength = max(0.0, min(1.0, abs(ema20 - ema50) / a))
    return {"trend": trend, "strength": strength, "atr": a,
            "ema20": ema20, "ema50": ema50, "ema200": ema200,
            "ema200_partial": n < 200, "bars": n}


def bias_map(candles_by_tf: Dict[str, List[Candle]]) -> Dict[str, str]:
    """Map each timeframe to its classify() trend ("up" | "down" | "range").

    Keys are emitted in canonical W1..M1 order (unknown timeframes last,
    alphabetically) so the mapping is deterministic.
    """
    ordered = [tf for tf in TF_ORDER if tf in candles_by_tf]
    ordered += sorted(tf for tf in candles_by_tf if tf not in TF_ORDER)
    return {tf: classify(candles_by_tf[tf])["trend"] for tf in ordered}


def aligns(bias_by_tf: Dict[str, str], direction: str) -> bool:
    """Conservative multi-timeframe alignment check consumed by gate G1.

    Requires W1 and D1 to match `direction` ("long" -> "up", "short" ->
    "down"; "range" never matches; missing W1/D1 fails). H4, when present,
    must not be opposite ("range" is allowed, a missing H4 is tolerated).
    Unknown directions fail closed.
    """
    want = {"long": "up", "short": "down"}.get(direction)
    if want is None:
        return False
    if bias_by_tf.get("W1") != want or bias_by_tf.get("D1") != want:
        return False
    opposite = "down" if want == "up" else "up"
    return bias_by_tf.get("H4") != opposite
