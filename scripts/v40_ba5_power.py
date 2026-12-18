#!/usr/bin/env python3
"""v40 BA5 STATISTICAL POWER & TIMELINE (R39 mandatory before any viability claim).

Declared method (frozen inline before run):
  Confirm bar (KEEP BAR, unchanged): WR>=55% AND PF>=1.5 AND DD<=15% at rung.
  Tier 1 (n>=5 forward trades): bootstrap the observed per-trade R dist (npz col 7),
    20k MC draws; power(n) = P(WR_hat>=.55 & PF_hat>=1.5 & DD_hat<=15); required N = min n
    with power >= 0.80 (grid 5..500).
  Tier 2 (1<=n<5): DATA-STARVED — required N floor 30 (per-cell verdict gate) + cadence ETA;
    effect prior disclosed but NOT used for power (too small to estimate).
  Tier 3 (n=0): required N = 30 (verdict gate); cadence from declared historical proxies:
    G: AE2 report verbatim (entries/day post-bind x hist OOS keep rate .2526/.1649);
    P/R/T: BA1 engine-exact filtered counts / 730d; L2/M/N: base-cell engine rows / 730d
    (UPPER BOUND — filters only cut cadence).
  ETA = required_N / cadence (days) from 2026-12-18; classification:
    viable <=30d, underpowered <=180d, hopeless >180d or power(0) (negative observed effect),
    data-starved for Tier 2.
Output: data/battery/v40_ba5_power.json. Research only; no orders; NO bar lowering.
"""
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402

OUT = ROOT / "data" / "battery" / "v40_ba5_power.json"
NOW = 1766073600  # 2025-12-18? placeholder replaced below
T_NOW = int(time.time())
FWD_START = "2026-12-12T16:53:54Z"
FWD_START_TS = 1797123234  # epoch of forward_start (2026-12-12T16:53:54Z)
MC = 20000
DAYS_SINCE_START = (T_NOW - FWD_START_TS) / 86400.0


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def confirm(pnl):
    n = len(pnl)
    if n == 0:
        return False
    wr = (pnl > 0).mean()
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = gw / gl if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.empty(n + 1); eq[0] = 1.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + 0.001 * pnl[i])
    dd = ((np.maximum.accumulate(eq) - eq) / np.maximum.accumulate(eq)).max() * 100
    return wr >= 0.55 and pf >= 1.5 and dd <= 15.0


def power_curve(r, grid):
    rng = np.random.default_rng(1234)
    out = {}
    for n_draw in grid:
        idx = rng.integers(0, len(r), size=(MC, n_draw))
        samples = r[idx]
        ok = 0
        for s in samples[:MC]:
            if confirm(s):
                ok += 1
        out[n_draw] = ok / MC
    return out


def classify(eta_days, power_at_30=None, negative_effect=False):
    if negative_effect:
        return "HOPELESS (negative observed effect; confirm-at-bar impossible)"
    if eta_days is None:
        return "DATA-STARVED (cadence unknown)"
    if eta_days <= 30:
        return "VIABLE"
    if eta_days <= 180:
        return "UNDERPOWERED"
    return "HOPELESS (>180d at current cadence)"


def main():
    log("days since forward_start: %.2f" % DAYS_SINCE_START)
    trades_dir = ROOT / "data" / "forward" / "trades"
    rows = []

    def add(name, track, n_now, cadence, tier, required_n, power30, neg, note):
        eta = required_n / cadence if (cadence and cadence > 0 and not isinstance(required_n, str)) else None
        if neg and cadence and cadence > 0 and n_now < 30:
            eta = (30 - n_now) / cadence  # ETA to per-cell verdict gate, not to confirm
            eta_date = time.strftime("%Y-%m-%d", time.gmtime(T_NOW + eta * 86400))
        else:
            eta_date = time.strftime("%Y-%m-%d", time.gmtime(T_NOW + eta * 86400)) if eta else None
        rows.append({"candidate": name, "track": track, "n_forward": n_now,
                     "cadence_trades_per_day": round(cadence, 4) if cadence else None,
                     "tier": tier, "required_n_power80": required_n,
                     "power_at_n30": power30, "eta_days": round(eta, 1) if eta else None,
                     "eta_calendar": eta_date,
                     "classification": classify(eta, power30, neg), "note": note})
        log("%-30s n=%-3s cad=%.3f reqN=%-4s ETA=%s %s" % (
            name, n_now, cadence or 0, required_n, eta_date or "-",
            rows[-1]["classification"]))

    # Tier 1: A + E (n>=5)
    for name, track, note in (
            ("V10-017853", "A", "A-017853 watch; auto-REJECT pre-declared at n>=30 (v39.1)"),
            ("V10-024378", "E", "Track E base")):
        d = np.load(trades_dir / ("%s.npz" % name))["trades"]
        r = d[:, 7]
        n_now = len(r)
        cad = n_now / DAYS_SINCE_START
        neg = float(r.mean()) <= 0
        if neg:
            add(name, track, n_now, cad, 1, "INF", 0.0, True, note + " | observed expR<=0")
            continue
        grid = list(range(5, 201, 5)) + [250, 300, 400, 500]
        pc = power_curve(r, grid)
        req = next((k for k in sorted(pc) if pc[k] >= 0.80), None)
        add(name, track, n_now, cad, 1, req or ">500", pc.get(30), False, note)

    # Tier 2: F/K/H34 (1<=n<5)
    for name, track in (("TRACKF-003-PEF-CHFJPY", "F"),
                        ("TRACKF-005-PEF-USDJPY", "F"),
                        ("TRACKK-001-ML-SHORT-XAUUSD", "K"),
                        ("TRACKH34-001-REGDIV-XAGUSD", "H34")):
        p = trades_dir / ("%s.npz" % name)
        if p.exists():
            d = np.load(p)["trades"]
            n_now = len(d[:, 7])
        else:
            n_now = 0
        cad = n_now / DAYS_SINCE_START
        add(name, track, n_now, cad, 2, 30, None, False,
            "DATA-STARVED: n<5; required-N floor 30 (per-cell verdict gate); cadence observed")

    # Tier 3: n=0 tracks with declared historical proxies
    # G: AE2 report verbatim
    g = json.loads((ROOT / "data/forward/reports/v39_ae2_g_viability.json").read_text())
    for cell, sym in (("TRACKG-001-ML-XAUUSD", "XAUUSD"),
                      ("TRACKG-002-ML-XAGUSD", "XAGUSD")):
        c = g["cells"][cell]
        bars_post = c["bars_post_bind"]
        entries_post = c["trades_post_bind"]
        entry_rate = entries_post / (bars_post / 24.0)  # m15 bars -> days
        keep = c["hist_keep_rate_oos"]
        cad = entry_rate * keep
        add(cell, "G", 0, cad, 3, 30, None, False,
            "cadence = post-bind entry rate %.2f/day x hist OOS keep %.4f (AE2 verbatim); UNDERPOWERED-DROUGHT disclosed" % (entry_rate, keep))

    # P/R/T: BA1 engine-exact filtered counts over ~730d OOS window
    q = json.loads((ROOT / "data/preregistration/v40_track_st_queue.json").read_text())
    p_r_cad = {"TRACKT-001": 131 / 730.0, "TRACKR": 76 / 730.0}
    for cell in q["track_t_cells"]:
        # filtered n over the ~2y engine window -> cadence proxy
        filt_n = cell["hist_oos_filt"]["n"]
        cad = filt_n / 730.0
        add(cell["cell"], "T", 0, cad, 3, 30, None, False,
            "cadence proxy = engine-exact filt n(%d)/730d; bound pending device sync (UNBOUND lesson-26)" % filt_n)

    # P/R (v39.1 AE4 enqueued, bound 2026-12-18T09:55:01Z)
    for cell, filt_n in (("TRACKP-001-LL2-XAUUSD", 131), ("TRACKR-001-LL2-XAGUSD", 76)):
        cad = filt_n / 730.0
        add(cell, "P/R", 0, cad, 3, 30, None, False,
            "cadence proxy = engine-exact filt n(%d)/730d (AE4 survivors k24)" % filt_n)

    # L2/M/N: base-cell engine rows / 730d (UPPER BOUND)
    for cell, base in (("TRACKL2-001-HTF-XAUUSD", "V10-017853"),
                       ("TRACKM-001-RNG2-XAUUSD", "V10-002209"),
                       ("TRACKN-001-COT-XAGUSD", "V10-024378")):
        rows_all = ab1.registry_rows(base)
        cad = len(rows_all) / 730.0
        add(cell, cell.split("-")[0].replace("TRACK", ""), 0, cad, 3, 30, None, False,
            "cadence proxy = base engine rows(%d)/730d UPPER BOUND (filters only cut cadence); N expected ~0 while gate stands down (N: COT z<0 documented)" % len(rows_all))

    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "days_since_forward_start": round(DAYS_SINCE_START, 2),
           "confirm_bar": "WR>=55% AND PF>=1.5 AND DD<=15% at rung (KEEP BAR)",
           "method": "R39: MC bootstrap 20k draws seed 1234; power>=0.80 target; tiers declared",
           "rows": rows}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("wrote %s" % OUT)


if __name__ == "__main__":
    main()
