"""Journal: append-only operational memory for the trading skill.

Everything is logged: every candidate (including WAIT and BLOCK outcomes with
gate scores and reasons), every trade with pnl and MFE/MAE, lifecycle events,
plus weekly reviews, win-rate drift checks, plan-adherence stats and rule
retirement. File I/O is robust: parent dirs are created automatically and
empty/corrupt lines are skipped. Stdlib only, offline.
"""
from __future__ import annotations

import datetime as _dt
import json
import pathlib
import time
from typing import Any, Dict, List, Optional

_UTC = _dt.timezone.utc


class Journal:
    """Append-only JSONL logs plus review/analytics helpers.

    Files (created lazily under base_dir):
      - candidates.jsonl : every candidate incl. WAIT/BLOCK + gate scores/reasons
      - trades.jsonl     : trades with pnl, mfe, mae, followed_plan, timestamps
      - events.jsonl     : {"kind", "payload", "ts"} lifecycle events
      - retired_rules.json : JSON list of {"rule", "reason", "ts"}
    """

    def __init__(self, base_dir):
        self.base_dir = pathlib.Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.candidates_path = self.base_dir / "candidates.jsonl"
        self.trades_path = self.base_dir / "trades.jsonl"
        self.events_path = self.base_dir / "events.jsonl"
        self.retired_path = self.base_dir / "retired_rules.json"

    # ------------------------------------------------------------ io ----
    def _append_jsonl(self, path: pathlib.Path, obj: dict) -> None:
        line = json.dumps(obj, sort_keys=True, default=str)
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")

    @staticmethod
    def _read_jsonl(path: pathlib.Path) -> List[dict]:
        items: List[dict] = []
        p = pathlib.Path(path)
        if not p.exists():
            return items
        with open(p, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except ValueError:
                    continue  # tolerate corrupt lines
                if isinstance(obj, dict):
                    items.append(obj)
        return items

    @staticmethod
    def _to_utc(now) -> _dt.datetime:
        if isinstance(now, _dt.datetime):
            return now.replace(tzinfo=_UTC) if now.tzinfo is None else now
        return _dt.datetime.fromtimestamp(float(now), tz=_UTC)

    @staticmethod
    def _trade_ts(trade: dict) -> float:
        ts = trade.get("closed_ts") or trade.get("opened_ts") or 0.0
        try:
            return float(ts)
        except (TypeError, ValueError):
            return 0.0

    @staticmethod
    def _f(trade: dict, key: str) -> float:
        try:
            return float(trade.get(key, 0) or 0)
        except (TypeError, ValueError):
            return 0.0

    # -------------------------------------------------------- append ----
    def append_candidate(self, decision: dict) -> None:
        """Append a candidate decision dict (PASS/WAIT/BLOCK) with its gate
        scores and reasons to candidates.jsonl."""
        self._append_jsonl(self.candidates_path, dict(decision))

    def append_trade(self, trade: dict) -> None:
        """Append a trade dict (entry/sl/tp/pnl/mfe/mae/ts/followed_plan...)
        to trades.jsonl."""
        self._append_jsonl(self.trades_path, dict(trade))

    def append_event(self, kind: str, payload: Any) -> None:
        """Append a lifecycle event {"kind", "payload", "ts"} to events.jsonl."""
        self._append_jsonl(self.events_path,
                           {"kind": kind, "payload": payload, "ts": time.time()})

    # ------------------------------------------------------- reviews ----
    def weekly_review(self, now=None) -> dict:
        """Aggregate the trades of the ISO week (Mon-based) containing `now`.

        A trade belongs to the week via its closed_ts (fallback opened_ts).
        win_rate = wins / trades. mfe_sum / mae_sum are the summed excursions.
        """
        if now is None:
            now = time.time()
        now_dt = self._to_utc(now)
        week_start = (now_dt - _dt.timedelta(days=now_dt.weekday())).replace(
            hour=0, minute=0, second=0, microsecond=0)
        week_end = week_start + _dt.timedelta(days=7)
        lo = week_start.timestamp()
        hi = week_end.timestamp()
        trades = [t for t in self._read_jsonl(self.trades_path)
                  if lo <= self._trade_ts(t) < hi]
        wins = sum(1 for t in trades if self._f(t, "pnl") > 0)
        losses = sum(1 for t in trades if self._f(t, "pnl") < 0)
        return {
            "week_start": week_start.date().isoformat(),
            "trades": len(trades),
            "wins": wins,
            "losses": losses,
            "win_rate": (wins / len(trades)) if trades else 0.0,
            "total_pnl": sum(self._f(t, "pnl") for t in trades),
            "mfe_sum": sum(self._f(t, "mfe") for t in trades),
            "mae_sum": sum(self._f(t, "mae") for t in trades),
        }

    def drift_check(self, baseline_win_rate: float = 0.55,
                    window: int = 30) -> dict:
        """Compare the recent win rate against the baseline.

        drift is True only when there are at least 20 trades in the window and
        recent_win_rate < baseline_win_rate - 0.15 (performance decay alarm).
        """
        trades = self._read_jsonl(self.trades_path)
        trades.sort(key=self._trade_ts)
        recent = trades[-window:] if window and window > 0 else []
        n = len(recent)
        wins = sum(1 for t in recent if self._f(t, "pnl") > 0)
        recent_win_rate = (wins / n) if n else 0.0
        drift = bool(n >= 20 and recent_win_rate < baseline_win_rate - 0.15)
        if n < 20:
            note = ("only %d trades in the window; need >= 20 for a drift "
                    "verdict" % n)
        elif drift:
            note = ("recent win rate %.2f is below baseline %.2f - 0.15; "
                    "investigate rule degradation" % (recent_win_rate,
                                                      baseline_win_rate))
        else:
            note = "no significant drift detected"
        return {"recent_win_rate": recent_win_rate, "n": n,
                "drift": drift, "note": note}

    def monthly_adherence(self, year: int, month: int) -> dict:
        """Plan adherence for one month: percent of trades with
        followed_plan True. Trades missing the key are counted as "unknown"
        and counted as not followed for the percentage."""
        start = _dt.datetime(year, month, 1, tzinfo=_UTC)
        end_year, end_month = (year + 1, 1) if month == 12 else (year, month + 1)
        end = _dt.datetime(end_year, end_month, 1, tzinfo=_UTC)
        lo = start.timestamp()
        hi = end.timestamp()
        trades = [t for t in self._read_jsonl(self.trades_path)
                  if lo <= self._trade_ts(t) < hi]
        total = len(trades)
        followed = sum(1 for t in trades if t.get("followed_plan") is True)
        unknown = sum(1 for t in trades if "followed_plan" not in t)
        return {
            "month": "%04d-%02d" % (year, month),
            "trades": total,
            "adherence_pct": (100.0 * followed / total) if total else 0.0,
            "unknown": unknown,
        }

    # ------------------------------------------------------ retirement --
    def _read_retired(self) -> List[dict]:
        if not self.retired_path.exists():
            return []
        try:
            data = json.loads(self.retired_path.read_text(encoding="utf-8"))
        except ValueError:
            return []
        return data if isinstance(data, list) else []

    def retire_rule(self, name: str, reason: str = "degraded") -> List[dict]:
        """Append {"rule", "reason", "ts"} to retired_rules.json (JSON list)."""
        entries = self._read_retired()
        entries.append({"rule": name, "reason": reason, "ts": time.time()})
        self.retired_path.write_text(
            json.dumps(entries, indent=2, sort_keys=True), encoding="utf-8")
        return entries

    def is_retired(self, name: str) -> bool:
        return any(isinstance(e, dict) and e.get("rule") == name
                   for e in self._read_retired())
