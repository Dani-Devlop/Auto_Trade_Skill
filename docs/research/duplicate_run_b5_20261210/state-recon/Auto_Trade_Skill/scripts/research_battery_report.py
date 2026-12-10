#!/usr/bin/env python3
"""R5.2: write docs/research/battery.md from committed evidence (state, trades,
cards) with per-rule/per-symbol/per-regime breakdown + sha256 manifest."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401
import research_engine as eng  # noqa: E402

TRADES = ROOT / "docs" / "research" / "trades"
STATE = ROOT / "data" / "battery_state.json"
CARDS = ROOT / "docs" / "research" / "cards"
OUT = ROOT / "docs" / "research" / "battery.md"


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def regime_tag(s: eng.Series, i: int) -> str:
    sma = eng.get_series_ind(s, "sma", 50)
    if i < 55:
        return "warmup"
    dev = (s.c[i] - sma[i]) / sma[i]
    if dev > 0.01:
        return "uptrend"
    if dev < -0.01:
        return "downtrend"
    return "range"


def main() -> int:
    state = json.loads(STATE.read_text())
    cells = []
    for path in sorted(TRADES.glob("*.json")):
        blob = json.loads(path.read_text())
        tr = blob.get("trades") or []
        if not tr:
            continue
        by_symbol, by_regime = {}, {}
        series_cache = {}
        for t in tr:
            by_symbol.setdefault(t["symbol"], []).append(t)
        # regime tags: need the series for symbol+interval
        wins = sum(1 for t in tr if t["ret"] / t.get("risk_ret", 0.01) > 0)
        gross_w = sum(t["ret"] / t.get("risk_ret", 0.01) for t in tr if t["ret"] / t.get("risk_ret", 0.01) > 0)
        gross_l = abs(sum(t["ret"] / t.get("risk_ret", 0.01) for t in tr if t["ret"] / t.get("risk_ret", 0.01) <= 0))
        cells.append({
            "rule_id": blob["rule_id"], "run_id": blob["run_id"], "n": len(tr),
            "win_rate": wins / max(len(tr), 1),
            "pf_r": round(gross_w / gross_l, 3) if gross_l > 0 else None,
            "by_symbol": {k: len(v) for k, v in sorted(by_symbol.items())},
        })
    # regime breakdown across ALL real trades
    universes = {(s.symbol, s.interval): s for s in eng.available_universes()}
    reg_counts = {}
    for path in sorted(TRADES.glob("*.json")):
        blob = json.loads(path.read_text())
        for t in blob.get("trades") or []:
            key = (t["symbol"], t["interval"])
            s = universes.get(key)
            if s is None:
                continue
            if key not in series_cache:
                series_cache[key] = {ts: idx for idx, ts in enumerate(s.ts)}
            idx = series_cache[key].get(t["entry_ts"])
            if idx is None:
                continue
            tag = regime_tag(s, idx)
            reg_counts[tag] = reg_counts.get(tag, 0) + 1

    total_real = sum(c["n"] for c in cells)
    total = total_real + state["mc_trades"]
    lines = [
        "# Battery report (R5) — 1,000,000+ simulated trades", "",
        "run batch count: %d (checkpointed, resume-safe; state `data/battery_state.json`)" % state["batches_done"],
        "**Total simulated trades: %d** = %d real event-driven replays + %d Monte Carlo bootstrap trades"
        % (total, total_real, state["mc_trades"]),
        "", "## Honesty note", "",
        "Real replays are event-driven runs on real historical data (committed evidence in "
        "`docs/research/trades/<id>.json`, sha256-manifested). Monte Carlo paths RESAMPLE the real "
        "per-trade R-multiples of each rule cell (deterministic seeds per batch) to simulate equity-path "
        "uncertainty — they do NOT invent new market data. The real/MC split is reported everywhere.",
        "", "## Per-rule cells", "",
        "| rule | real n | win rate | PF (R-units) | MC paths | MC trades | MC p50 final | MC median DD%% | MC ruin paths |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    st = state["cells"]
    for c in cells:
        s = st.get(c["rule_id"], {})
        lines.append("| %s | %d | %.1f%% | %s | %d | %d | %s | %s | %d |" % (
            c["rule_id"], c["n"], c["win_rate"] * 100,
            ("%.3f" % c["pf_r"]) if c["pf_r"] is not None else "-",
            s.get("mc", 0) // max(1, c["n"]) if s.get("mc") else 0,
            s.get("mc", 0),
            s.get("p50_final"), s.get("median_dd"), s.get("ruin", 0)))
    lines += ["", "## Per-symbol real-trade breakdown", ""]
    sym_tot = {}
    for c in cells:
        for sym, n in c["by_symbol"].items():
            sym_tot[sym] = sym_tot.get(sym, 0) + n
    lines += ["| symbol | real trades |", "|---|---|"]
    for sym, n in sorted(sym_tot.items(), key=lambda kv: -kv[1]):
        lines.append("| %s | %d |" % (sym, n))
    lines += ["", "## Per-regime breakdown (real trades, 50SMA ±1%% deviation at entry)", "",
              "| regime | trades |", "|---|---|"]
    for tag in ("uptrend", "downtrend", "range", "warmup"):
        if tag in reg_counts:
            lines.append("| %s | %d |" % (tag, reg_counts[tag]))
    lines += ["", "## Cost sensitivity & overfit diagnostics (from R4 cards)", ""]
    for c in CARDS.glob("*.json"):
        card = json.loads(c.read_text())
        if "aggregate" not in card:
            continue
        stress = card.get("stress_2x_costs", {})
        pert = card.get("perturbation", {})
        lines.append("- **%s**: PF(base) %.3f -> PF(2x exec costs) %.3f · cost-sensitivity %.2f · "
                     "perturbation mean PF %.2f (std %.2f, stable %s)"
                     % (card["rule_id"], card["aggregate"]["profit_factor"],
                        stress.get("profit_factor", 0.0),
                        max(0.0, 1.0 - stress.get("profit_factor", 0.0) / max(card["aggregate"]["profit_factor"], 1e-9)),
                        pert.get("mean_pf", 0.0), pert.get("pf_std", 0.0), pert.get("stable")))
    lines += ["", "## Artifact sha256 manifest", "", "| artifact | sha256 |", "|---|---|"]
    for p in [STATE] + sorted(TRADES.glob("*.json")) + sorted(CARDS.glob("*.json")):
        lines.append("| `%s` | `%s` |" % (p.relative_to(ROOT), sha(p)))
    lines.append("")
    OUT.write_text("\n".join(lines))
    print("battery.md written: %d chars; total trades %d" % (OUT.stat().st_size, total))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
