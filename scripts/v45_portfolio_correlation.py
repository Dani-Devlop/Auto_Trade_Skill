#!/usr/bin/env python3
"""v45.1 GB4 PORTFOLIO CORRELATION + ALLOCATION (prereg: v45_portfolio_prereg.md).

Deterministic, recompute-only. Builds per-track DAILY net-R series from
data/forward/trades/*.npz (cols: ts_in, side, entry, exit, gross, c, net,
net_r, hold, risk_ret, ts_out, hour_in, reg, is_end — v39.1 AF4 ledger) plus
the shadow journal (pnl_r by exit ts), computes the pairwise Pearson rho on
overlapping days, clusters at |rho| >= 0.50, sizes equal-risk weights within
the heat cap, and runs the ruin bootstrap (P(DD >= 15%) < 1% at the chosen
heat, halving to the 0.5% floor). Writes data/forward/portfolio_v45.json.

BUILD-ONLY (R53): nothing is applied; sizing remains a document until demo/
live is owner-authorized. No orders (R1). Counters untouched.

Usage:
  /usr/bin/python3 scripts/v45_portfolio_correlation.py --root /root/forward_state
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R53 BUILD-ONLY)\n")
    sys.exit(7)

HEAT_CAP_DEMO = 0.03
HEAT_CAP_LIVE = 0.01
CLUSTER_RHO = 0.50
MIN_OVERLAP_DAYS = 20
RUIN_DD = 0.15
RUIN_P_MAX = 0.01
HEAT_FLOOR = 0.005
BOOTSTRAP_N = 1000
DAY = 86400


def daily_r_track(days: np.ndarray, rs: np.ndarray) -> dict:
    """Aggregate (ts_in, net_r) pairs to daily sums keyed by UTC day number."""
    out = {}
    for d, r in zip(days // DAY, rs):
        out[int(d)] = out.get(int(d), 0.0) + float(r)
    return out


def load_track_series(fwd: pathlib.Path) -> dict:
    """Per-track daily net-R maps from committed per-trade ledgers."""
    tracks: dict = {}
    for f in sorted(glob.glob(str(fwd / "trades" / "*.npz"))):
        name = pathlib.Path(f).stem
        if name.startswith("V10-"):
            track = "forward_cells"
        elif name.startswith("TRACK"):
            track = name.split("-")[0] + "-" + name.split("-")[1]
        else:
            track = name
        try:
            z = np.load(f, allow_pickle=False)
            t = np.asarray(z["trades"], dtype=np.float64)
        except Exception:
            continue
        if t.ndim != 2 or t.shape[0] == 0 or t.shape[1] < 8:
            continue
        days, rs = t[:, 0], t[:, 7]  # ts_in, net_r
        m = daily_r_track(days, rs)
        cur = tracks.setdefault(track, {})
        for d, r in m.items():
            cur[d] = cur.get(d, 0.0) + r
    # shadow journal (uncounted namespace, sizing-only input)
    jp = fwd / "shadow" / "shadow_journal.jsonl"
    if jp.exists():
        sh = {}
        with open(jp) as fh:
            for raw in fh:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    rec = json.loads(raw)
                except ValueError:
                    continue
                if rec.get("event") != "EXIT":
                    continue
                d = int(float(rec.get("ts_out") or 0)) // DAY
                sh[d] = sh.get(d, 0.0) + float(rec.get("pnl_r") or 0.0)
        if sh:
            tracks["shadow"] = sh
    return tracks


def rho_pair(a: dict, b: dict) -> tuple:
    """Pearson rho over overlapping days; (rho, n_overlap)."""
    common = sorted(set(a) & set(b))
    n = len(common)
    if n < 3:
        return 0.0, n
    va = np.array([a[d] for d in common])
    vb_ = np.array([b[d] for d in common])
    if va.std() == 0 or vb_.std() == 0:
        return 0.0, n
    return float(np.corrcoef(va, vb_)[0, 1]), n


def cluster_tracks(names: list, rhos: dict) -> list:
    """Union-find clusters at |rho| >= CLUSTER_RHO."""
    parent = {n: n for n in names}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (a, b), r in rhos.items():
        if abs(r) >= CLUSTER_RHO:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
    groups: dict = {}
    for n in names:
        groups.setdefault(find(n), []).append(n)
    return [sorted(g) for g in groups.values()]


def ruin_bootstrap(daily: dict, heat: float, seed: int) -> float:
    """P(portfolio DD >= RUIN_DD) via i.i.d. daily resampling at given heat.

    Each day's portfolio return = heat * (risk-weighted mean daily R across
    active tracks that day) — the prereg heat semantics."""
    days = sorted({d for m in daily.values() for d in m})
    if not days:
        return 1.0
    per_day = []
    for d in days:
        vals = [m[d] for m in daily.values() if d in m]
        per_day.append(float(np.mean(vals)))  # equal-risk across active tracks
    arr = np.array(per_day)
    rng = np.random.RandomState(seed)
    breach = 0
    eq0 = 1.0
    for _ in range(BOOTSTRAP_N):
        sample = arr[rng.randint(0, len(arr), size=len(arr))]
        eq = eq0 * np.cumprod(1.0 + heat * sample)
        peak = np.maximum.accumulate(eq)
        dd = ((peak - eq) / peak).max()
        if dd >= RUIN_DD:
            breach += 1
    return float(breach / BOOTSTRAP_N)


def compute(fwd: pathlib.Path, mode: str = "demo", seed_extra: int = 0) -> dict:
    tracks = load_track_series(fwd)
    names = sorted(tracks)
    rhos = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            r, n = rho_pair(tracks[names[i]], tracks[names[j]])
            if n < MIN_OVERLAP_DAYS:
                r = 0.0
                disclosed_low_overlap = True
            rhos[(names[i], names[j])] = r
    clusters = cluster_tracks(names, rhos) if names else []
    heat_cap = HEAT_CAP_DEMO if mode == "demo" else HEAT_CAP_LIVE
    weights = {}
    heat = heat_cap
    if clusters:
        per_cluster = heat_cap / len(clusters)
        for g in clusters:
            w = per_cluster / len(g)
            for n in g:
                weights[n] = round(w, 6)
        seed = int(time.strftime("%Y%m%d", time.gmtime())) + seed_extra
        while heat >= HEAT_FLOOR:
            p_ruin = ruin_bootstrap(tracks, heat, seed)
            if p_ruin < RUIN_P_MAX:
                break
            heat = heat / 2.0
        if heat < HEAT_FLOOR:
            heat = None  # portfolio may NOT go live (prereg rule)
    else:
        p_ruin = None
    return {
        "schema": "v45.1-GB4-portfolio", "generated_utc":
            time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "state_root": str(fwd),
        "mode": mode, "r53_note": "BUILD-ONLY; weights are a document until "
        "owner-authorized demo/live; sizing-only; counters untouched",
        "tracks": names, "rho": {"%s|%s" % k: round(v, 6) for k, v in rhos.items()},
        "min_overlap_days": MIN_OVERLAP_DAYS,
        "clusters": clusters, "weights_at_heat_cap": weights,
        "heat_accepted": heat, "heat_cap": heat_cap,
        "p_ruin_at_accepted_heat": p_ruin,
        "ruin": {"RUIN_DD": RUIN_DD, "RUIN_P_MAX": RUIN_P_MAX,
                 "HEAT_FLOOR": HEAT_FLOOR, "BOOTSTRAP_N": BOOTSTRAP_N},
        "not_liveable": heat is None,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--mode", choices=["demo", "live"], default="demo")
    args, _ = ap.parse_known_args()
    state_root = pathlib.Path(args.root) if args.root else \
        pathlib.Path(os.environ.get("ATS_STATE_ROOT") or ROOT)
    fwd = state_root / "data" / "forward"
    out = compute(fwd, args.mode)
    dest = fwd / "portfolio_v45.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=1) + "\n")
    print("portfolio: tracks=%d clusters=%d heat=%s p_ruin=%s not_liveable=%s"
          % (len(out["tracks"]), len(out["clusters"]), out["heat_accepted"],
             out["p_ruin_at_accepted_heat"], out["not_liveable"]))
    print("wrote %s" % dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
