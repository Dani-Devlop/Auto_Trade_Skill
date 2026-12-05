#!/usr/bin/env python3
"""Demo run (§18 definition-of-done): emits PASS / WAIT / BLOCK decisions with
full per-gate reasoning, a Chart Surgery snapshot on synthetic multi-TF data,
and the layered money-manager allocation. Offline, deterministic, no secrets.
Writes docs/demo_output.txt as well as stdout.
"""
from __future__ import annotations

import datetime
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))
import bootstrap  # noqa: F401  (adds all module dirs to sys.path)

import market_regime
import chart_surgery
import strategies
import scheduler as sched
from models import Account, Candle
from gate_engine import GateEngine, explain
from money_manager import MoneyManager
from costs import estimate_costs
from tests.helpers import (example_a_account, example_a_symbols, make_candidate,
                           fixture_costs, COST_FRAC)

CONFIG = {
    "version": 1, "style": "hybrid", "risk_per_trade_pct": 1.0,
    "daily_max_losing_trades": 3, "weekly_max_losing_trades": 7,
    "daily_drawdown_cap_pct": 15.0, "consecutive_loss_pause": 3,
    "max_concurrent_trades": 4, "gate_strictness": "standard",
    "min_rr": 3.0, "max_effective_leverage": 10.0, "min_strategy_consensus": 2,
    "turbo_mode": False, "news_mode": False, "session_min_quality": 0.5,
    "total_open_risk_cap_pct": 6.0, "max_layers_best_symbol": 3,
    "source_min_g12_score": 0.6,
}


def uptrend_candles(n: int, base: float = 100.0, step: float = 0.05,
                    seed_seed: int = 3) -> list:
    import math
    out = []
    for i in range(n):
        mid = base + step * i + 1.5 * math.sin(2 * math.pi * i / 40.0)
        o = mid - 0.1
        c = mid + 0.15
        out.append(Candle(ts=float(i), open=o, high=max(o, c) + 0.25,
                          low=min(o, c) - 0.25, close=c, volume=1000.0))
    return out


def surgery_snapshot(buf: io.StringIO) -> None:
    """Chart Surgery (§4) top-down snapshot on synthetic EURUSD data."""
    data = {"W1": uptrend_candles(120, step=0.4), "D1": uptrend_candles(150, step=0.2),
            "H4": uptrend_candles(180, step=0.1), "H1": uptrend_candles(220, step=0.05),
            "M15": uptrend_candles(200, step=0.02), "M5": uptrend_candles(160, step=0.01)}
    surgery = chart_surgery.run_surgery(data, "EURUSD")
    votes = strategies.evaluate_all(surgery, data, market_regime.classify(data["H1"]))
    buf.write("Chart Surgery snapshot (synthetic EURUSD, W1->M5)\n")
    buf.write("  bias: %s\n" % surgery["bias"])
    buf.write("  direction_hint: %s | trigger: %s\n" % (
        surgery["direction_hint"],
        (surgery["trigger"] or {}).get("type", "none")))
    buf.write("  zones: %d marked (%s)\n" % (
        len(surgery["zones"]),
        ", ".join(sorted({z["kind"] for z in surgery["zones"]})) or "none"))
    for v in votes:
        buf.write("  strategy %-16s -> %s (conf %.2f)\n" % (
            v.strategy, v.direction or "no-opinion", v.confidence))
    buf.write("\n")


def main() -> int:
    buf = io.StringIO()
    now = datetime.datetime(2026, 12, 5, 13, 0, 0, tzinfo=datetime.timezone.utc)
    buf.write("chart-surgeon demo run — %s UTC\n" % now.strftime("%Y-%m-%d %H:%M"))
    buf.write("=" * 68 + "\n\n")

    surgery_snapshot(buf)

    account = example_a_account()
    engine = GateEngine(CONFIG)
    mm = MoneyManager(CONFIG)

    # --- PASS: Example A top-ranked symbol with layered zones ---------------
    cands = example_a_symbols()
    decisions = []
    for c, e in cands:
        e["session_quality"] = 0.4  # fixture: off-peak session (G7 fails)
        d = engine.evaluate(c, account, extra=e, now=now)
        decisions.append((c, e, d))
    buf.write("-" * 68 + "\nPASS candidate (Example A symbol S1, 9/11 gates)\n")
    buf.write("-" * 68 + "\n" + explain(decisions[0][2]) + "\n\n")

    # --- WAIT: hard blocks clean but gates below threshold ------------------
    weak, wextra = make_candidate("GBPUSD", hit_prob=0.6, entry=100.0, stop=99.0,
                                  target=103.0, zone_kind="SR", evidence=(),
                                  session_quality=0.3, sentiment_score=0.2,
                                  open_symbols=("corr",), correlated_symbols=("corr",),
                                  account=account)
    wd = engine.evaluate(weak, account, extra=wextra, now=now)
    buf.write("-" * 68 + "\nWAIT candidate (patience is a feature)\n")
    buf.write("-" * 68 + "\n" + explain(wd) + "\n\n")

    # --- BLOCK: refused on R:R below user minimum ---------------------------
    bad, bextra = make_candidate("USDJPY", hit_prob=0.7, entry=100.0, stop=99.0,
                                 target=101.5, session_quality=0.9, account=account)
    bd = engine.evaluate(bad, account, extra=bextra, now=now)
    buf.write("-" * 68 + "\nBLOCK candidate (R:R below user minimum)\n")
    buf.write("-" * 68 + "\n" + explain(bd) + "\n\n")

    # --- Allocation: layered plan for the PASS candidates -------------------
    alloc = mm.allocate([c for c, _, _ in decisions], account,
                        cost_fn=lambda n: fixture_costs(n, COST_FRAC))
    buf.write("-" * 68 + "\nMoney manager allocation (Example A)\n")
    buf.write("-" * 68 + "\n")
    for plan in alloc["plans"]:
        buf.write("%s rank %d — %s — %d layer(s), EV/$risk %.4f\n" % (
            plan["symbol"], plan["rank"], plan["direction"], len(plan["layers"]),
            plan["ev_per_dollar_risked"]))
        for l in plan["layers"]:
            buf.write("   layer share %.0f%% | prob %.2f | entry %.4f | SL %.4f | "
                      "TP %.4f | notional $%.4f | EV $%.4f\n" % (
                          l["share_pct"], l["prob"], l["entry"], l["sl"], l["tp"],
                          l["notional"], l["ev_after_costs"]))
    for d in alloc["dropped"]:
        buf.write("dropped %s — %s\n" % (d["symbol"], d["reason"]))
    buf.write("\nmargin used: $%.4f of $%.2f equity; concurrent trades: %d\n" % (
        alloc["margin_used"], account.equity, alloc["concurrent_trades"]))

    text = buf.getvalue()
    print(text)
    out = ROOT / "docs" / "demo_output.txt"
    out.write_text(text)
    statuses = [d.status for _, _, d in decisions] + [wd.status, bd.status]
    assert "PASS" in statuses and "WAIT" in statuses and "BLOCK" in statuses, statuses
    print("saved -> %s" % out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
