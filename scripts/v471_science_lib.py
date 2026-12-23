#!/usr/bin/env python3
"""v47.1 UE/UF — pure science functions (canonical, tested). The one-shot
generator v471_ue_uf_science.py imports these; tests pin behavior."""
from __future__ import annotations

import numpy as np


def daily_r_series(trades_matrix):
    """Aggregate a (n,14) trade matrix into {utc_day_index: sum_of_net_r}."""
    days = (trades_matrix[:, 0] // 86400).astype(int)
    out = {}
    for d in np.unique(days):
        out[int(d)] = float(trades_matrix[days == d, 7].sum())
    return out


def align_daily_matrix(daily_by_track):
    """Build a (n_days, n_tracks) aligned matrix over the union of days (0.0 fill)."""
    tracks = sorted(daily_by_track)
    all_days = sorted(set().union(*[set(v) for v in daily_by_track.values()]))
    M = np.zeros((len(all_days), len(tracks)))
    for j, t in enumerate(tracks):
        for i, d in enumerate(all_days):
            M[i, j] = daily_by_track[t].get(d, 0.0)
    return tracks, np.array(all_days), M


def pairwise_corr(M, min_days=5):
    """Daily-R pairwise Pearson correlations; {} when insufficient days/tracks."""
    n_days, n_tr = M.shape
    if n_days < min_days or n_tr < 2:
        return {}
    C = np.corrcoef(M.T)
    out = {}
    for i in range(n_tr):
        for j in range(i + 1, n_tr):
            v = float(C[i, j])
            if np.isfinite(v):
                out[(i, j)] = v
    return out


def clusters_at(tracks, corr_pairs, threshold=0.5):
    """Union-find clusters over track indices at |rho| >= threshold."""
    parent = list(range(len(tracks)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (i, j), v in corr_pairs.items():
        if abs(v) >= threshold:
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[ri] = rj
    groups = {}
    for i in range(len(tracks)):
        groups.setdefault(find(i), []).append(tracks[i])
    return sorted(groups.values(), key=len, reverse=True)


def inverse_vol_weights(r_lists):
    vols = np.array([float(x.std(ddof=1)) if len(x) > 1 else 1.0 for x in r_lists])
    w = (1.0 / vols) / (1.0 / vols).sum()
    return w


def quarter_kelly_weights(r_lists):
    """w_i clipped to >=0 (no negative exposure), quarter-Kelly, normalized if any edge."""
    mus = np.array([float(x.mean()) if len(x) else 0.0 for x in r_lists])
    vols = np.array([float(x.std(ddof=1)) if len(x) > 1 else 1.0 for x in r_lists])
    kelly = np.where(vols > 0, mus / np.maximum(vols ** 2, 1e-12), 0.0)
    kelly = np.clip(kelly / 4.0, 0.0, None)
    if kelly.sum() <= 0:
        return None  # no positive edge anywhere -> caller falls back (honest)
    return kelly / kelly.sum()


def mv_proxy_weights(r_lists, lam=0.5):
    mus = np.array([float(x.mean()) if len(x) else 0.0 for x in r_lists])
    vols = np.array([float(x.std(ddof=1)) if len(x) > 1 else 1.0 for x in r_lists])
    score = mus - lam * vols
    w = np.clip(score, 0, None)
    if w.sum() <= 0:
        return None
    return w / w.sum()


def boot_portfolio(weights, track_r_lists, rng, iters=10000, heat_dd_pct=15.0,
                   base=10000.0, risk_frac=0.0025):
    """I.i.d. per-track bootstrap (serial dependence NOT modeled — disclosed).
    Ruin = equity <= 50% base; killswitch breach = DD >= heat_dd_pct."""
    p_ruin = 0
    p_breach = 0
    finals = np.empty(iters)
    T = max(len(x) for x in track_r_lists)
    for it in range(iters):
        eq = base
        peak = base
        ruin = False
        breach = False
        for _i in range(T):
            for w, x in zip(weights, track_r_lists):
                if not len(x):
                    continue
                r = x[rng.integers(len(x))]
                eq += base * risk_frac * w * r
                peak = max(peak, eq)
                dd = (peak - eq) / peak
                if eq <= base * 0.5:
                    ruin = True
                if dd >= heat_dd_pct / 100.0:
                    breach = True
        p_ruin += ruin
        p_breach += breach
        finals[it] = eq / base - 1.0
    tail = finals[finals <= np.percentile(finals, 5)]
    return {"iters": iters, "p_ruin": float(p_ruin / iters),
            "p_killswitch_breach": float(p_breach / iters),
            "mean_final_return": float(finals.mean()),
            "cvar5_final_return": float(tail.mean()) if len(tail) else float(finals.min())}


def unlock_legs(p_ruin, clusters, track_n_by_track, window_days,
                max_corr_over_90d=None, corr_threshold=0.60):
    """R112 pre-registered unlock rule. Returns (legs, decision)."""
    leg1 = p_ruin is not None and p_ruin < 0.01
    cluster_sizes = [sum(track_n_by_track.get(t, 0) for t in c) for c in clusters]
    leg2 = len(clusters) >= 3 and all(n >= 30 for n in cluster_sizes)
    leg3 = (window_days >= 90 and max_corr_over_90d is not None
            and max_corr_over_90d < corr_threshold)
    legs = {"leg1_p_ruin_lt_0.01": bool(leg1),
            "leg2_clusters_ge3_each_n30": bool(leg2),
            "leg3_max_corr_lt_0.60_over_90d": bool(leg3)}
    decision = "UNLOCK" if all(legs.values()) else "REFUSE"
    return legs, decision
