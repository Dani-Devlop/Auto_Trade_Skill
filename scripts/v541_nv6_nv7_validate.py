#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) NV6+NV7 — VETO-STACK HONEST VALIDATION.

NV6 timemachine honest-odds (day-trader-skill method): 10k block-bootstrap
    replays of a plan over the asset's OWN bars + historical replay count.
NV7 veto ON vs OFF on REAL held-out data:
    reference probe rule = 20-bar momentum long (NOT a promoted strategy;
    exists only to measure how the veto stack changes DD/expectancy).
    IS  = 2025-01..2025-06      OOS (held-out) = 2025-07..2025-12

HONEST SCOPE DISCLOSURE (verbatim, carried into report):
  * Replayable on real history: NV4 vol-spike + regime-shift legs ONLY.
  * NOT replayable without historical sources: NV0/NV3 calendar leg (thisweek
    feed has no history) and NV5 sentiment leg (historical headlines not
    archived) => validated by unit pins + fail-closed unit tests + FORWARD
    monitoring only. Claiming OOS numbers for those legs would be fabrication.
  * Pass criterion (pre-declared here): veto ON must NOT reduce OOS expectancy
    to <= 0 while reducing max DD; any other outcome reported verbatim as a
    fail => veto config stays OFF for that leg until owner words.

Writes ONLY: data/forward/reports/v541_nv7_veto_validation.json (+ prints).
Never touches device-domain counters (provenance guard).
"""
from __future__ import annotations

import gzip
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v541_news_veto as nv  # noqa: E402

OUT = ROOT / "data" / "forward" / "reports" / "v541_nv7_veto_validation.json"
DATA = ROOT / "data" / "altdata" / "taker"
IS_MONTHS = [f"2025-{m:02d}" for m in range(1, 7)]
OOS_MONTHS = [f"2025-{m:02d}" for m in range(7, 13)]
SYMBOLS = ["BTCUSDT", "ETHUSDT"]


def load_symbol(sym: str) -> dict:
    """Load month files -> arrays. Returns {ts,o,h,l,c} concatenated."""
    cols = {"ts": [], "o": [], "h": [], "l": [], "c": []}
    months = sorted(IS_MONTHS + OOS_MONTHS)
    for m in months:
        p = DATA / f"{sym}_m5_{m}.csv.gz"
        if not p.exists():
            continue
        with gzip.open(p, "rt") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) < 5:
                    continue
                try:
                    cols["ts"].append(int(parts[0]))
                    cols["o"].append(float(parts[1]))
                    cols["h"].append(float(parts[2]))
                    cols["l"].append(float(parts[3]))
                    cols["c"].append(float(parts[4]))
                except ValueError:
                    continue
    return {k: np.array(v) for k, v in cols.items()}


def month_mask(ts: np.ndarray, months) -> np.ndarray:
    """True where ts falls inside the given YYYY-MM months (UTC)."""
    lo = time.mktime(time.strptime(f"{months[0]}-01", "%Y-%m-%d")) - 8 * 3600
    end_y, end_m = int(months[-1][:4]), int(months[-1][5:7])
    ny, nm = (end_y + 1, 1) if end_m == 12 else (end_y, end_m + 1)
    hi = time.mktime(time.strptime(f"{ny:04d}-{nm:02d}-01", "%Y-%m-%d")) - 8 * 3600
    return (ts >= lo) & (ts < hi)


def reference_signals(d: dict, atr_n: int = 14) -> np.ndarray:
    """20-bar momentum long probe: enter next bar after mom>0 AND close>EMA50.
    Fixed rule, no parameters tuned to the veto question. Index = entry bar."""
    c = d["c"]
    n = len(c)
    ema50 = np.full(n, np.nan)
    k = 2.0 / (50 + 1)
    e = c[0]
    for i in range(n):
        e = c[i] * k + e * (1 - k)
        ema50[i] = e
    mom = c / np.roll(c, 20) - 1.0
    mom[:20] = 0.0
    sig = (mom > 0) & (c > ema50)
    sig[:60] = False
    return sig


def simulate(d: dict, sig: np.ndarray, veto_on: bool,
             risk_per_trade: float = 1.0) -> dict:
    """Walk bars; each signal enters at next open, 1.5*ATR stop, 3R target,
    one position at a time, R accounting. When veto ON: consult NV4+regime
    veto on entry bar (stricter-only; blocked trades are skipped)."""
    ts, o, h, l, c = d["ts"], d["o"], d["h"], d["l"], d["c"]
    n = len(c)
    # ATR for stop distance
    prev_c = np.concatenate([[c[0]], c[:-1]])
    tr = np.maximum(h - l, np.maximum(np.abs(h - prev_c), np.abs(l - prev_c)))
    atr = np.full(n, np.nan)
    win = 14
    for i in range(win, n):
        atr[i] = tr[i - win + 1:i + 1].mean()
    R_list, blocked = [], 0
    equity_curve = [0.0]
    eq = 0.0
    i = 0
    entry = None
    while i < n - 1:
        if entry is None and sig[i] and not np.isnan(atr[i]) and atr[i] > 0:
            if veto_on:
                vv = nv.vol_veto(h[max(0, i - 300):i + 1],
                                 l[max(0, i - 300):i + 1],
                                 c[max(0, i - 300):i + 1])
                rv = nv.regime_shift_veto(c[max(0, i - 300):i + 1])
                if vv["veto"] or rv["veto"]:
                    blocked += 1
                    i += 1
                    continue
            entry = {"i": i + 1, "px": o[i + 1], "stop": o[i + 1] - 1.5 * atr[i],
                     "target": o[i + 1] + 3.0 * 1.5 * atr[i]}
            i += 1
            continue
        if entry is not None:
            j = i
            hit_stop = l[j] <= entry["stop"]
            hit_tgt = h[j] >= entry["target"]
            if hit_stop:
                eq -= risk_per_trade
                R_list.append(-1.0)
                equity_curve.append(eq)
                entry = None
            elif hit_tgt:
                eq += 3.0 * risk_per_trade
                R_list.append(3.0)
                equity_curve.append(eq)
                entry = None
            elif o[j] < entry["stop"] * 0.985:  # gap through stop
                eq -= (entry["px"] - o[j]) / max(entry["px"] - entry["stop"], 1e-9) * risk_per_trade
                R_list.append(-2.0)
                equity_curve.append(eq)
                entry = None
        i += 1
    eq_a = np.array(equity_curve)
    peak = np.maximum.accumulate(eq_a) if len(eq_a) else np.array([0.0])
    dd = float((peak - eq_a).max()) if len(eq_a) else 0.0
    n_tr = len(R_list)
    exp = float(np.mean(R_list)) if n_tr else 0.0
    wr = (100.0 * sum(1 for r in R_list if r > 0) / n_tr) if n_tr else 0.0
    return {"n_trades": n_tr, "n_blocked": blocked, "expectancy_R": round(exp, 4),
            "win_rate_pct": round(wr, 2), "max_dd_R": round(dd, 2),
            "final_equity_R": round(eq, 2)}


def main():
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    report = {"tool": "v541_nv6_nv7_validate.py", "utc": t0,
              "scope_disclosure": [
                  "OOS replayable legs: NV4 vol-spike + regime-shift ONLY.",
                  "NV0/NV3 calendar leg: thisweek feed has NO history => "
                  "unit pins + fail-closed tests + forward monitoring only; "
                  "no OOS claim (fabrication refused).",
                  "NV5 sentiment leg: historical headlines not archived => "
                  "same treatment; no OOS claim.",
                  "Reference rule is a measurement probe, NOT a promoted "
                  "strategy; no promotion or gate change is claimed here."],
              "pre_declared_pass": "veto ON must not push OOS expectancy<=0 "
                                   "while reducing max DD; else verbatim fail, "
                                   "leg stays OFF pending owner words",
              "symbols": {}}
    for sym in SYMBOLS:
        d = load_symbol(sym)
        if len(d["c"]) < 5000:
            report["symbols"][sym] = {"ok": False,
                                      "reason": f"insufficient bars {len(d['c'])}"}
            continue
        oos = month_mask(d["ts"], OOS_MONTHS)
        sig_full = reference_signals(d)
        d_oos = {k: v[oos] for k, v in d.items()}
        sig_oos = sig_full[oos]
        off = simulate(d_oos, sig_oos, veto_on=False)
        on = simulate(d_oos, sig_oos, veto_on=True)
        # NV6 honest odds on the OOS tail (plan: entry=last, 1.5ATR stop, 3R tgt)
        c = d_oos["c"]
        prev_c = np.concatenate([[c[0]], c[:-1]])
        tr = np.maximum(d_oos["h"] - d_oos["l"],
                        np.maximum(np.abs(d_oos["h"] - prev_c),
                                   np.abs(d_oos["l"] - prev_c)))
        atr_last = float(tr[-14:].mean())
        entry = float(c[-1])
        odds = nv.honest_odds(entry, entry - 1.5 * atr_last,
                              entry + 4.5 * atr_last, c, horizon=288,
                              n=10_000, seed=19)
        verdict = None
        if on["n_trades"] > 0 and off["n_trades"] > 0:
            dd_down = on["max_dd_R"] < off["max_dd_R"]
            edge_alive = on["expectancy_R"] > 0
            verdict = ("PASS: dd reduced & expectancy>0"
                       if dd_down and edge_alive else
                       f"FAIL/DD_DOWN={dd_down},EDGE_ALIVE={edge_alive}")
        else:
            verdict = "INCONCLUSIVE (blocked-all or empty)"
        report["symbols"][sym] = {"bars_oos": int(len(d_oos["c"])),
                                  "veto_off": off, "veto_on": on,
                                  "nv6_honest_odds": odds,
                                  "verdict": verdict}
        print(f"{sym}: OFF={off}")
        print(f"{sym}: ON ={on}")
        print(f"{sym}: verdict={verdict}  nv6 p_tgt={odds.get('p_target_first')}")
    OUT.write_text(json.dumps(report, indent=2))
    print("WROTE", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
