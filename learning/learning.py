"""Learning: extract RULES from educational text, verify them with our own
backtester, then promote or retire them.

Doctrine (section 1.2): learn rules, never copy signals and never trust
claimed backtests. Everything here runs offline, deterministic, stdlib only.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
from typing import Callable, Dict, List, Optional

from models import Candle

MIN_TRADES = 200
MIN_PF = 1.3
MIN_WIN_RATE = 0.5

RULE_MARKERS = (
    "when", "if ", "enter", "exit", "buy", "sell", "stop", "target",
    "break above", "break below", "reject", "confirm", "retest", "sweep",
    "engulf",
)

_SENTENCE_SPLIT_RE = re.compile(r"[.!?]+|\n+")
_SEED_PATH = pathlib.Path(__file__).resolve().parent / "seed_sources.json"


def _normalize(text: str) -> str:
    return " ".join(text.split()).lower()


def extract_rule_candidates(text: str, source: str = "unknown") -> List[dict]:
    """Split text into sentences and keep the ones that look like rules.

    Sentences are split on . ! ? and newlines. A sentence is kept when it is
    15..240 chars long and contains at least one rule marker. Ids are
    "rule-<sha1[0:8]>" of the normalized text (stable across calls) and
    duplicates are dropped by normalized text.
    """
    out: List[dict] = []
    seen: set = set()
    if not isinstance(text, str) or not text:
        return out
    for raw in _SENTENCE_SPLIT_RE.split(text):
        s = raw.strip()
        if not (15 <= len(s) <= 240):
            continue
        low = s.lower()
        if not any(marker in low for marker in RULE_MARKERS):
            continue
        norm = _normalize(s)
        if norm in seen:
            continue
        seen.add(norm)
        rid = "rule-" + hashlib.sha1(norm.encode("utf-8")).hexdigest()[:8]
        out.append({"id": rid, "text": s, "source": source})
    return out


def _atr14(candles: List[Candle], i: int, period: int = 14) -> float:
    """Average true range over the last `period` bars ending at index i."""
    trs = []
    for j in range(max(1, i - period + 1), i + 1):
        c = candles[j]
        pc = candles[j - 1].close
        trs.append(max(c.high - c.low, abs(c.high - pc), abs(c.low - pc)))
    return sum(trs) / len(trs) if trs else 0.0


def default_evaluator(candidate: dict, candles: List[Candle]) -> dict:
    """Deterministic momentum rule used when no custom backtest_fn is given.

    Long when close > close 5 bars ago AND close > mean of the last 20
    closes; short mirrored. Bracket: stop = 1.5 * ATR(14), take profit = 2R.
    Trades are sequential (non overlapping), the stop wins same-bar ties, and
    a bracket that never resolves within 100 bars is discarded. Pnl metrics
    are expressed in R units (risk = 1R per trade); max_dd_pct is the max
    peak-to-trough drawdown of the cumulative R curve as a percent of the
    running peak (peak floored at 1.0).
    """
    n = len(candles)
    closes = [c.close for c in candles]
    trades = 0
    wins = 0
    gross_win = 0.0
    gross_loss = 0.0
    equity = 0.0
    peak = 0.0
    max_dd = 0.0
    i = 20
    while i < n - 1:
        c = candles[i]
        window = closes[max(0, i - 19):i + 1]
        mean20 = sum(window) / len(window) if window else c.close
        prev5 = closes[i - 5] if i >= 5 else c.close
        if c.close > prev5 and c.close > mean20:
            direction = "long"
        elif c.close < prev5 and c.close < mean20:
            direction = "short"
        else:
            i += 1
            continue
        atr = _atr14(candles, i)
        if atr <= 0.0:
            i += 1
            continue
        stop_dist = 1.5 * atr
        entry = c.close
        if direction == "long":
            sl_price = entry - stop_dist
            tp_price = entry + 2.0 * stop_dist
        else:
            sl_price = entry + stop_dist
            tp_price = entry - 2.0 * stop_dist
        outcome = None
        exit_j = None
        limit = min(n, i + 1 + 100)
        j = i + 1
        while j < limit:
            bar = candles[j]
            if direction == "long":
                hit_sl = bar.low <= sl_price
                hit_tp = bar.high >= tp_price
            else:
                hit_sl = bar.high >= sl_price
                hit_tp = bar.low <= tp_price
            if hit_sl:  # conservative: same-bar ties go to the stop
                outcome = "loss"
                exit_j = j
                break
            if hit_tp:
                outcome = "win"
                exit_j = j
                break
            j += 1
        if outcome is None:
            i = limit  # never resolved; skip past the scanned window
            continue
        trades += 1
        if outcome == "win":
            wins += 1
            gross_win += 2.0
            equity += 2.0
        else:
            gross_loss += 1.0
            equity -= 1.0
        peak = max(peak, equity)
        max_dd = max(max_dd, peak - equity)
        i = exit_j + 1
    win_rate = wins / trades if trades else 0.0
    if gross_loss > 0:
        pf = gross_win / gross_loss
    else:
        pf = 999.0 if gross_win > 0 else 0.0  # capped when there are no losses
    expectancy = (gross_win - gross_loss) / trades if trades else 0.0
    max_dd_pct = 100.0 * max_dd / max(peak, 1.0)
    return {
        "trades": trades,
        "wins": wins,
        "win_rate": win_rate,
        "profit_factor": pf,
        "expectancy": expectancy,
        "max_dd_pct": max_dd_pct,
    }


def evaluate_candidate(candidate: dict, candles: List[Candle],
                       backtest_fn: Optional[Callable] = None) -> dict:
    """Evaluate one rule candidate against candles.

    Uses backtest_fn(candidate, candles) when provided, otherwise the
    built-in deterministic momentum evaluator. Always returns the canonical
    metrics dict (missing keys default to 0 / 0.0).
    """
    fn = backtest_fn if backtest_fn is not None else default_evaluator
    metrics = fn(candidate, candles) or {}
    out = {"trades": 0, "wins": 0, "win_rate": 0.0, "profit_factor": 0.0,
           "expectancy": 0.0, "max_dd_pct": 0.0}
    out.update(metrics)
    return out


def promote_or_retire(metrics: dict, min_trades: int = MIN_TRADES,
                      min_pf: float = MIN_PF,
                      min_win_rate: float = MIN_WIN_RATE) -> str:
    """Decide a rule's fate from its own-backtest metrics.

    trades < min_trades -> "keep_testing"; profit_factor >= min_pf AND
    win_rate >= min_win_rate -> "promote"; otherwise "retire".
    """
    trades = int(metrics.get("trades", 0) or 0)
    pf = float(metrics.get("profit_factor", 0.0) or 0.0)
    wr = float(metrics.get("win_rate", 0.0) or 0.0)
    if trades < min_trades:
        return "keep_testing"
    if pf >= min_pf and wr >= min_win_rate:
        return "promote"
    return "retire"


def run_pipeline(text: str, candles: List[Candle],
                 source: str = "unknown") -> List[dict]:
    """extract -> evaluate -> decide for every rule sentence in `text`.

    Each item carries {"id","text","source","metrics","decision",
    "decision_reason"}; decisions are "promote" | "keep_testing" | "retire"
    and the list is sorted promote-first.
    """
    items: List[dict] = []
    for cand in extract_rule_candidates(text, source=source):
        metrics = evaluate_candidate(cand, candles)
        decision = promote_or_retire(metrics)
        if decision == "promote":
            reason = ("trades=%d >= %d, pf=%.2f >= %.2f and win_rate=%.2f >= %.2f"
                      % (metrics["trades"], MIN_TRADES, metrics["profit_factor"],
                         MIN_PF, metrics["win_rate"], MIN_WIN_RATE))
        elif decision == "retire":
            reason = ("enough trades (%d) but pf=%.2f / win_rate=%.2f below "
                      "thresholds" % (metrics["trades"], metrics["profit_factor"],
                                      metrics["win_rate"]))
        else:
            reason = ("trades=%d < %d; needs more history before a verdict"
                      % (metrics["trades"], MIN_TRADES))
        item = dict(cand)
        item["metrics"] = metrics
        item["decision"] = decision
        item["decision_reason"] = reason
        items.append(item)
    order = {"promote": 0, "keep_testing": 1, "retire": 2}
    items.sort(key=lambda it: order.get(it["decision"], 3))
    return items


def load_seed_sources() -> dict:
    """Load the curated learning source list (learning/seed_sources.json).

    Learn RULES from these books/videos/sites/data sources; never copy their
    signals or claimed backtests (doctrine section 1.2).
    """
    with open(_SEED_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)
