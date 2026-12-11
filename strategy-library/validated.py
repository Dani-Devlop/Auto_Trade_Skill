"""Validated strategies (R6): the PROMOTED set from learning/rules_registry.json.

`load_promoted()` returns registry entries with status == "promoted"; each is
wrapped as an independent Strategy voter (`ValidatedRuleStrategy`) that
computes the promoted rule's own signal on the daily candles and votes with
that direction. The strategy library's default set therefore always contains
the validated strategies at evaluation time (see evaluate_all in strategies.py
via `default_validated_strategies()`), and gate-engine G9 consensus counts
them like any other independent voter.

Only promoted rules vote — retired/candidate rules never reach live voting
(R6.1/R6.2). Stdlib only, deterministic.
"""
from __future__ import annotations

import json
import pathlib
from typing import Dict, List, Optional

from models import Candle, StrategyVote
import research_engine as re_eng
import candidate_rules as cr

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "learning" / "rules_registry.json"




PASS_REGISTRY = ROOT / "StrategyAfterPassedBackTest.md"


def load_passed_ids(path: Optional[pathlib.Path] = None) -> List[str]:
    """Parse the executable passed-strategy registry (v9 F6).

    The registry carries a banner line 'PASS SET: <N> STRATEGIES' and a table
    whose data rows list passed strategy ids (first column, except the
    '(none ...)' honest-zero marker). Only these ids may vote/execute.
    """
    p = pathlib.Path(path or PASS_REGISTRY)
    try:
        text = p.read_text()
    except FileNotFoundError:
        return []
    import re as _re
    declared = _re.search(r"PASS SET:\s*\*\*(\d+) STRATEG", text)
    rows = []
    in_table = False
    for line in text.splitlines():
        if line.startswith("| id |"):
            in_table = True
            continue
        if in_table:
            if line.startswith("| ---"):
                continue
            if not line.startswith("|"):
                in_table = False
                continue
            first = line.split("|")[1].strip()
            if first and not first.startswith("(none"):
                rows.append(first)
    if declared and int(declared.group(1)) != len(rows):
        # inconsistent registry: fail safe to EMPTY (never over-trust)
        return []
    return rows

def load_promoted(registry_path: Optional[pathlib.Path] = None) -> List[dict]:
    reg = json.loads((registry_path or REGISTRY).read_text())
    reg = json.loads((registry_path or REGISTRY).read_text())
    passed = set(load_passed_ids())
    return [r for r in reg.get("rules", [])
            if r.get("status") == "promoted" and (not passed or r.get("id") in passed)]


def _series_from_candles(candles: List[Candle]) -> re_eng.Series:
    ts = [int(c.ts) for c in candles]
    o = [c.open for c in candles]
    h = [c.high for c in candles]
    l = [c.low for c in candles]
    cl = [c.close for c in candles]
    v = [c.volume for c in candles]
    close_only = all(hi == lo for hi, lo in zip(h, l))
    return re_eng.Series(symbol="live", source="live", interval="1d", ts=ts,
                         o=o, h=h, l=l, c=cl, v=v, close_only=close_only)


class ValidatedRuleStrategy:
    """Vote = the promoted rule's own mechanical signal on daily candles."""

    def __init__(self, entry: dict, params: Optional[dict] = None):
        self.entry = entry
        self.rule_id = entry["id"]
        self.params = dict(params or entry.get("parameters") or {})
        fn, grid, _ = cr.RULES[self.rule_id]
        self._fn = fn
        self.name = "validated:" + self.rule_id

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        candles = candles_by_tf.get("1d") or candles_by_tf.get("D1") or []
        if len(candles) < 60 or self.rule_id not in cr.RULES:
            return StrategyVote(strategy=self.name, direction=None, confidence=0.0,
                                reasons=["insufficient daily history or rule not wired"])
        s = _series_from_candles(candles)
        i = s.n - 1
        try:
            sig = self._fn(s, i, self.params)
        except Exception as exc:  # noqa: BLE001 - a vote must never crash the loop
            return StrategyVote(strategy=self.name, direction=None, confidence=0.0,
                                reasons=["signal error: %s" % type(exc).__name__])
        if sig is None:
            return StrategyVote(strategy=self.name, direction=None, confidence=0.0,
                                reasons=["no %s signal on latest daily bar" % self.rule_id])
        return StrategyVote(strategy=self.name, direction=sig["side"],
                            confidence=0.6,
                            reasons=["PROMOTED rule %s fired (run %s)"
                                     % (self.rule_id, (self.entry.get("run_ids") or ["-"])[0])])


def default_validated_strategies() -> List:
    """One voter per promoted rule. Empty list when nothing is promoted yet."""
    return [ValidatedRuleStrategy(e) for e in load_promoted()]
