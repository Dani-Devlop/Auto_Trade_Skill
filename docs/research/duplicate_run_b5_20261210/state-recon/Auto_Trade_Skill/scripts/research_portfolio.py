#!/usr/bin/env python3
"""QP-FX-MOM-12M: cross-sectional FX momentum portfolio backtest (R4).

Universe: 8 FX pairs (ECB daily reference closes, 2004-2026).
Monthly rebalance: long top-3 / short bottom-3 by 12-month momentum vs USD.
Costs: 17bp round trip per position change (frankfurter COSTS table).
Metrics on R-multiples are not applicable (no per-trade stop) -> portfolio
metrics: annualized return, vol, Sharpe, maxDD, PF of monthly returns.
Output: docs/research/cards/QP-FX-MOM-12M.{md,json} + monthly returns evidence.
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401
import research_engine as eng  # noqa: E402

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "EURJPY"]
COST = eng.COSTS["frankfurter"]["cost_frac"]


def load_returns():
    series = {}
    for pair in PAIRS:
        path = eng.RAW / "frankfurter" / ("%s_1d.csv" % pair)
        s = eng.load_series(path, pair, "frankfurter", "1d")
        series[pair] = s
    return series


def main() -> int:
    series = load_returns()
    # align on common timestamps
    common = sorted(set.intersection(*[set(s.ts) for s in series.values()]))
    idx = {s.symbol: {t: i for i, t in enumerate(s.ts)} for s in series.values()}
    px = {p: [s.c[idx[p][t]] for t in common] for p, s in series.items()}

    lookback, rebal, top_n = 252, 21, 3
    monthly = []  # (date, ret)

    def weights(longs, shorts):
        w = {p: 0.0 for p in PAIRS}
        for p in longs:
            w[p] += 1.0 / top_n
        for p in shorts:
            w[p] -= 1.0 / top_n
        return w

    prev_w = {p: 0.0 for p in PAIRS}
    start = lookback
    while start + rebal < len(common):
        entry, exit_ = start, start + rebal
        mom = {p: px[p][entry - 1] / px[p][entry - 1 - lookback] - 1.0 for p in PAIRS}
        ranked = sorted(PAIRS, key=lambda k: mom[k])
        longs, shorts = ranked[-top_n:], ranked[:top_n]
        ret = 0.0
        for p in longs:
            ret += (px[p][exit_ - 1] / px[p][entry - 1] - 1.0) / top_n
        for p in shorts:
            ret -= (px[p][exit_ - 1] / px[p][entry - 1] - 1.0) / top_n
        new_w = weights(longs, shorts)
        turnover = sum(abs(new_w[p] - prev_w[p]) for p in PAIRS)  # sum |dw| <= 2
        ret -= COST * turnover
        prev_w = new_w
        monthly.append({"date": common[entry], "ret": round(ret, 6), "turnover": round(turnover, 4)})
        start += rebal

    rets = [m["ret"] for m in monthly]
    n = len(rets)
    mu = sum(rets) / n
    vol = (sum((r - mu) ** 2 for r in rets) / max(n - 1, 1)) ** 0.5
    ann_ret = mu * 12
    ann_vol = vol * math.sqrt(12)
    sharpe = ann_ret / ann_vol if ann_vol > 0 else 0.0
    eq, peak, max_dd = 1.0, 1.0, 0.0
    for r in rets:
        eq *= (1 + r)
        peak = max(peak, eq)
        max_dd = max(max_dd, (peak - eq) / peak)
    wins = [r for r in rets if r > 0]
    losses = [r for r in rets if r <= 0]
    pf = sum(wins) / abs(sum(losses)) if losses else float("inf")

    # sub-period thirds
    thirds_out = []
    for t in range(3):
        seg = rets[int(n * t / 3):int(n * (t + 1) / 3)]
        m = sum(seg) / len(seg)
        thirds_out.append({"third": t, "n_months": len(seg), "mean_monthly": round(m, 5),
                           "positive": bool(m > 0)})

    # stress: doubled costs
    rets_stress = []
    prev_w = {p: 0.0 for p in PAIRS}
    start = lookback
    while start + rebal < len(common):
        entry, exit_ = start, start + rebal
        mom = {p: px[p][entry - 1] / px[p][entry - 1 - lookback] - 1.0 for p in PAIRS}
        ranked = sorted(PAIRS, key=lambda k: mom[k])
        longs, shorts = ranked[-top_n:], ranked[:top_n]
        r = 0.0
        for p in longs:
            r += (px[p][exit_ - 1] / px[p][entry - 1] - 1.0) / top_n
        for p in shorts:
            r -= (px[p][exit_ - 1] / px[p][entry - 1] - 1.0) / top_n
        new_w = weights(longs, shorts)
        turnover = sum(abs(new_w[p] - prev_w[p]) for p in PAIRS)
        r -= 2 * COST * turnover
        prev_w = new_w
        rets_stress.append(r)
        start += rebal
    mu_s = sum(rets_stress) / len(rets_stress)
    stress_positive = mu_s > 0

    run_id = eng.run_id("QP-FX-MOM-12M", str(len(common)), str(COST))
    card = {
        "rule_id": "QP-FX-MOM-12M", "run_id": run_id,
        "universe": PAIRS, "lookback_days": lookback, "rebalance_days": rebal,
        "top_n": top_n, "bottom_n": top_n, "cost_frac_rt": COST,
        "cost_model": "COST x sum|dw| per rebalance (actual position changes)",
        "avg_turnover": round(sum(m.get("turnover", 0) for m in monthly) / max(len(monthly), 1), 4),
        "months": n, "mean_monthly_return": round(mu, 5),
        "annualized_return": round(ann_ret, 4), "annualized_vol": round(ann_vol, 4),
        "sharpe": round(sharpe, 3), "max_dd_pct": round(max_dd * 100, 2),
        "profit_factor_monthly": round(pf, 3),
        "win_rate_monthly": round(len(wins) / n, 4),
        "sub_periods": thirds_out,
        "stress_2x_costs_mean_monthly": round(mu_s, 5),
        "stress_positive": bool(stress_positive),
        "decision_note": "§10 bar adaptation for a portfolio rule (no per-trade stop): "
                         "Sharpe >= 0.5, PF_monthly >= 1.2, positive in >= 2/3 thirds, "
                         "positive mean at 2x costs. Quantpedia claims (Sharpe 0.3, maxDD -45.87%, "
                         "negative OOS) recorded in curriculum_extractions.md as claims only.",
        "passes_own_backtest": bool(sharpe >= 0.5 and pf >= 1.2
                                    and sum(1 for t in thirds_out if t["positive"]) >= 2
                                    and stress_positive),
    }
    cards = ROOT / "docs" / "research" / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    (cards / "QP-FX-MOM-12M.json").write_text(json.dumps(card, indent=2))
    (cards / "QP-FX-MOM-12M.md").write_text(
        "# Backtest card — QP-FX-MOM-12M\n\nrun_id: `%s`\n\n"
        "Monthly cross-sectional FX momentum (12m lookback, long top-3 / short bottom-3 vs USD, "
        "8 pairs, 17bp RT per position change, ECB daily reference closes 2004-2026).\n\n"
        "| metric | value |\n|---|---|\n| months | %d |\n| mean monthly | %.3f%% |\n"
        "| annualized return | %.2f%% |\n| annualized vol | %.2f%% |\n| Sharpe | %.3f |\n"
        "| max DD | %.2f%% |\n| PF (monthly) | %.3f |\n| win rate (monthly) | %.1f%% |\n\n"
        "Sub-periods: %s\n\nStress 2x costs mean monthly: %.3f%% (positive: %s)\n\n"
        "Decision: %s\n" % (
            run_id, n, mu * 100, ann_ret * 100, ann_vol * 100, sharpe,
            max_dd * 100, pf, len(wins) / n * 100,
            "; ".join("T%d mean %.2f%%" % (t["third"], t["mean_monthly"] * 100) for t in thirds_out),
            mu_s * 100, stress_positive,
            "**PASSES portfolio bar**" if card["passes_own_backtest"] else "**RETIRED**"))
    print("months=%d ann_ret=%.2f%% sharpe=%.3f maxDD=%.1f%% PF=%.2f -> %s"
          % (n, ann_ret * 100, sharpe, max_dd * 100, pf,
             "PASS" if card["passes_own_backtest"] else "RETIRED"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
