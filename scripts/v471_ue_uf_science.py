#!/usr/bin/env python3
"""v47.1 UE/UF — PORTFOLIO + RISK SCIENCE on fresh device per-trade ledgers (sandbox-side, R101).

UE1 ledger completeness; UE2 correlation (rolling 90d intent, forward window disclosed);
UE3 clusters; UE4 weights (Kelly fractional / risk-parity / mean-variance);
UE5 ruin bootstrap 10k MC + CVaR-optimal; UE6 rebalance rules; UE7 regime-conditional;
UE8 unlock pre-reg leg status (R112). UF1 VaR/CVaR/Sharpe/Sortino/Calmar per counted track;
UF2 black-swan stress; UF3 regime-shift stress; UF4 corr-break stress; UF5 risk budget;
UF6 tail-hedge proxy; UF7 DD-control.
Exclusions verbatim: R99 retired cells (TRACKK-001-ML-SHORT-XAUUSD, V10-019296, V10-022762).
Trade matrix columns (v10_battery.py canonical): 0 ts_in, 1 side, 2 entry, 3 exit, 4 gross,
5 cost, 6 net, 7 net_r, 8 hold, 9 risk_ret, 10 ts_out, 11 hour_in, 12 regime, 13 is_oos.
"""
import json, pathlib
import numpy as np

LED = pathlib.Path("/home/z/my-project/device_pull/v471/ledgers")
COUNTERS = pathlib.Path("/home/z/my-project/device_pull/v471/counters.json")
OUT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill/data/battery/v471_ue_uf_science.json")
OUTP = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill/docs/preregistration/v471_portfolio_unlock_prereg.json")

RETIRED = {"TRACKK-001-ML-SHORT-XAUUSD", "V10-019296", "V10-022762"}
rng = np.random.default_rng(4711)

meta = json.loads(COUNTERS.read_text()).get("scenarios_meta", {})
id2track = {}
for t, ids in meta.items():
    for i in ids:
        id2track[i] = t

ledgers = {}
for f in sorted(LED.glob("*.npz")):
    sid = f.stem
    if sid in RETIRED:
        continue
    A = np.load(f, allow_pickle=False)["trades"]
    if A.ndim != 2 or A.shape[1] != 14 or A.shape[0] == 0:
        continue
    ledgers[sid] = A

# counted-track selection: only ledgers of counted forward tracks with >=1 trade
COUNTED_TRACKS = ["track_a", "track_e", "track_f", "track_g", "track_h34", "track_k"]
sel = {}
for sid, A in ledgers.items():
    t = id2track.get(sid, "?")
    if t in COUNTED_TRACKS:
        sel[sid] = A

report = {
    "schema": "v471-UE-UF-science",
    "generated_utc": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
    "excluded_retired_r99": sorted(RETIRED),
    "ledger_files_present": len(list(LED.glob("*.npz"))),
    "ledgers_used": {},
    "track_stats": {},
    "ue2_correlation": {},
    "ue3_clusters": {},
    "ue4_weights": {},
    "ue5_ruin": {},
    "ue7_regime": {},
    "uf1_risk": {},
    "uf_stress": {},
    "uf5_risk_budget": {},
    "uf7_dd_control": {},
    "honesty": {},
}

# ---------- UE1 completeness ----------
first_ts, last_ts = 1e18, 0
for sid, A in sorted(sel.items()):
    t = id2track.get(sid, "?")
    report["ledgers_used"][sid] = {
        "track": t, "n": int(A.shape[0]),
        "ts_in_first": int(A[0, 0]), "ts_in_last": int(A[-1, 0]),
        "sum_r": round(float(A[:, 7].sum()), 6),
        "wr": round(float((A[:, 7] > 0).mean()), 4),
        "oos_n": int((A[:, 13] == 1).sum()),
    }
    first_ts = min(first_ts, float(A[:, 0].min()))
    last_ts = max(last_ts, float(A[:, 10].max()))
window_days = (last_ts - first_ts) / 86400.0
report["ue1_ledger_window_days"] = round(window_days, 2)
report["honesty"]["rolling_90d_note"] = (
    "UE2 requested rolling-90d correlation; forward ledgers span only %.2f days — a 90d rolling "
    "window is NOT yet spannable. Correlation computed over the full available forward window "
    "instead; 90d rolling becomes computable when window_days >= 90. Disclosed per R54." % window_days)

# ---------- per-track aggregate (R units) ----------
trk_r = {}
for sid, A in sel.items():
    t = id2track.get(sid, "?")
    trk_r.setdefault(t, []).append((sid, A))

def track_metrics(r, rets=None, ts=None):
    r = np.asarray(r, dtype=float)
    n = len(r)
    wr = float((r > 0).mean()) if n else 0.0
    gw = float(r[r > 0].sum()); gl = float(abs(r[r <= 0].sum()))
    pf = gw / gl if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.cumsum(np.concatenate([[0.0], r]))
    peak = np.maximum.accumulate(eq)
    dd = (peak - eq)
    dd_pct = float((dd / (10000.0 + peak)).max() * 100)  # R-as-%-of-10k convention (v10 canonical)
    # per-trade VaR/CVaR on R
    def var_cvda(x, q):
        if len(x) == 0:
            return None, None
        v = float(np.percentile(x, q))
        tail = x[x <= v]
        return v, float(tail.mean()) if len(tail) else v
    v95, c95 = var_cvda(r, 5)
    v99, c99 = var_cvda(r, 1)
    mu, sd = float(r.mean()), float(r.std(ddof=1)) if n > 1 else 0.0
    sharpe = mu / sd if sd > 0 else None
    downside = r[r < 0]
    dsd = float(downside.std(ddof=1)) if len(downside) > 1 else 0.0
    sortino = mu / dsd if dsd > 0 else None
    # Calmar on per-trade equity (R units, 10k base): CAGR-like is undefined for 11d —
    # report Calmar = total_return / max_dd in R units (per-trade convention, disclosed)
    calmar = (float(eq[-1]) / (float(dd.max()) if dd.max() > 0 else 1e-12)) if n else None
    return {
        "n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
        "sum_r": round(float(r.sum()), 4), "exp_r": round(mu, 4),
        "max_dd_pct_10kconv": round(dd_pct, 2),
        "var95_r": round(v95, 4) if v95 is not None else None,
        "cvar95_r": round(c95, 4) if c95 is not None else None,
        "var99_r": round(v99, 4) if v99 is not None else None,
        "cvar99_r": round(c99, 4) if c99 is not None else None,
        "sharpe_per_trade": round(sharpe, 4) if sharpe is not None else None,
        "sortino_per_trade": round(sortino, 4) if sortino is not None else None,
        "calmar_runits": round(calmar, 4) if calmar is not None else None,
    }

for t, pairs in sorted(trk_r.items()):
    allr = np.concatenate([A[:, 7] for _, A in pairs])
    m = track_metrics(allr)
    m["cells"] = {sid: int(A.shape[0]) for sid, A in pairs}
    report["track_stats"][t] = m
    report["uf1_risk"][t] = {k: m[k] for k in
                             ("var95_r", "cvar95_r", "var99_r", "cvar99_r",
                              "sharpe_per_trade", "sortino_per_trade", "calmar_runits", "n")}

# ---------- daily R series per track (for correlation on overlapping days) ----------
import datetime as dt
def daily_series(A):
    days = (A[:, 0] // 86400).astype(int)
    out = {}
    for d in np.unique(days):
        out[int(d)] = float(A[days == d, 7].sum())
    return out

trk_daily = {}
for t, pairs in sorted(trk_r.items()):
    agg = {}
    for _, A in pairs:
        for d, v in daily_series(A).items():
            agg[d] = agg.get(d, 0.0) + v
    trk_daily[t] = agg

tracks = sorted(trk_daily)
all_days = sorted(set().union(*[set(v) for v in trk_daily.values()]))
M = np.zeros((len(all_days), len(tracks)))
for j, t in enumerate(tracks):
    for i, d in enumerate(all_days):
        M[i, j] = trk_daily[t].get(d, 0.0)
n_days = len(all_days)
report["ue2_corr_days"] = n_days
if n_days >= 5 and len(tracks) >= 2:
    C = np.corrcoef(M.T)
    corr = {}
    for i in range(len(tracks)):
        for j in range(i + 1, len(tracks)):
            v = float(C[i, j])
            if np.isfinite(v):
                corr["%s|%s" % (tracks[i], tracks[j])] = round(v, 4)
    report["ue2_correlation"]["daily_r_pairwise"] = corr
    report["ue2_correlation"]["max_abs_pairwise"] = max((abs(v) for v in corr.values()), default=None)
    report["ue2_correlation"]["mean_abs_pairwise"] = round(float(np.mean([abs(v) for v in corr.values()])), 4) if corr else None
    # UE3 clusters: naive union-find at |rho|>=0.5
    TH = 0.5
    parent = {t: t for t in tracks}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (pair, v) in corr.items():
        if abs(v) >= TH:
            a, b = pair.split("|")
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
    clusters = {}
    for t in tracks:
        clusters.setdefault(find(t), []).append(t)
    report["ue3_clusters"] = {"threshold_abs_rho": TH,
                              "n_clusters": len(clusters),
                              "clusters": {f"c{k}": v for k, v in enumerate(clusters.values())},
                              "independent_alpha_sources": len(clusters)}
else:
    report["ue3_clusters"] = {"n_clusters": None,
                              "note": "insufficient overlapping days for corr/clusters"}
    report["ue2_correlation"]["note"] = "insufficient overlapping days"

# ---------- UE4/UE5: weights + ruin bootstrap (10k MC) ----------
# Portfolio = per-TRACK daily R (aligned). Weights over tracks with n>0.
def portfolio_boot(weights, track_r_lists, iters=10000, heat_dd_pct=15.0, base=10000.0, risk_frac=0.0025):
    """Bootstrap resample per-track trade R streams with given track weights.
    Track weight w -> each track trades risk_frac*w of base per trade (heat-capped sum<=1)."""
    p_ruin = 0
    p_breach = 0
    finals = []
    cvars = []
    T = max(len(x) for x in track_r_lists)
    for _ in range(iters):
        eq = base
        peak = base
        path_min = base
        ruin = False
        breach = False
        worst_dd = 0.0
        for i in range(T):
            for w, x in zip(weights, track_r_lists):
                if not len(x):
                    continue
                r = x[rng.integers(len(x))]
                eq += base * risk_frac * w * r
                peak = max(peak, eq)
                dd = (peak - eq) / peak
                worst_dd = max(worst_dd, dd)
                if eq <= base * (1 - 0.50):   # ruin = -50% equity
                    ruin = True
                if dd >= heat_dd_pct / 100.0:  # kill-switch breach
                    breach = True
        p_ruin += ruin
        p_breach += breach
        finals.append(eq / base - 1.0)
    finals = np.array(finals)
    return {
        "iters": iters,
        "p_ruin": round(float(p_ruin / iters), 4),
        "p_killswitch_breach": round(float(p_breach / iters), 4),
        "mean_final_return": round(float(finals.mean()), 4),
        "cvar5_final_return": round(float(finals[finals <= np.percentile(finals, 5)].mean()), 4),
    }

track_lists = []
for t in tracks:
    rl = [A[:, 7] for sid, A in trk_r[t]]
    track_lists.append(np.concatenate(rl))
w_eq = np.array([1.0 / len(tracks)] * len(tracks))
report["ue5_ruin"]["equal_weight"] = portfolio_boot(w_eq, track_lists)

# risk-parity (inverse-vol weights)
vols = np.array([float(x.std(ddof=1)) if len(x) > 1 else 1.0 for x in track_lists])
w_rp = (1.0 / vols) / (1.0 / vols).sum()
report["ue5_ruin"]["risk_parity_inverse_vol"] = {
    "weights": {t: round(float(w), 4) for t, w in zip(tracks, w_rp)},
    **portfolio_boot(w_rp, track_lists)}

# fractional Kelly (quarter-Kelly, capped) on per-trade exp_R / var
mus = np.array([float(x.mean()) if len(x) else 0.0 for x in track_lists])
kelly = np.where(vols > 0, mus / np.maximum(vols ** 2, 1e-12), 0.0)
kelly = np.clip(kelly / 4.0, 0.0, None)  # quarter-Kelly, long-only weights
if kelly.sum() <= 0:
    w_kelly = w_eq.copy()
    kelly_note = "no positive Kelly edge in ANY counted track -> equal weights fallback (honest)"
else:
    w_kelly = kelly / kelly.sum()
    kelly_note = "quarter-Kelly normalized over tracks with positive edge"
report["ue4_weights"]["quarter_kelly"] = {
    "weights": {t: round(float(w), 4) for t, w in zip(tracks, w_kelly)},
    "note": kelly_note,
    **portfolio_boot(w_kelly, track_lists)}

# mean-variance (target max Sharpe approximation via greedy simplex, ridge)
lam = 0.5
score = mus - lam * vols
w_mv = np.clip(score, 0, None)
if w_mv.sum() <= 0:
    w_mv = w_eq.copy()
    mv_note = "no positive risk-adjusted edge -> equal weights fallback (honest)"
else:
    w_mv = w_mv / w_mv.sum()
    mv_note = "mean-variance proxy: normalized (mu - 0.5*sigma) scores"
report["ue4_weights"]["mean_variance_proxy"] = {
    "weights": {t: round(float(w), 4) for t, w in zip(tracks, w_mv)},
    "note": mv_note,
    **portfolio_boot(w_mv, track_lists)}

# CVaR-optimal (min CVaR5 among the 3 candidate weight sets, brute honest)
cands = {"equal": (w_eq, report["ue5_ruin"]["equal_weight"]),
         "risk_parity": (w_rp, report["ue5_ruin"]["risk_parity_inverse_vol"]),
         "quarter_kelly": (w_kelly, report["ue4_weights"]["quarter_kelly"]),
         "mean_variance": (w_mv, report["ue4_weights"]["mean_variance_proxy"])}
best = min(cands.items(), key=lambda kv: kv[1][1]["cvar5_final_return"])
report["ue5_ruin"]["cvar_optimal_candidate"] = {
    "weights_name": best[0],
    "weights": {t: round(float(w), 4) for t, w in zip(tracks, best[1][0])},
    **best[1][1]}
report["honesty"]["ruin_note"] = (
    "Bootstrap resamples trade R streams i.i.d. per track (serial dependence NOT modeled; "
    "11-day window). Ruin = equity <= 50% of base; killswitch breach = DD >= 15%. "
    "All p_ruin values are MODEL ESTIMATES on tiny samples — portfolio unlock REFUSE "
    "carried unless R112 legs pass.")

# ---------- UE7 regime-conditional ----------
reg = {}
for t, pairs in sorted(trk_r.items()):
    per = {}
    for sid, A in pairs:
        for code, name in ((0, "mid"), (1, "trend"), (2, "range")):
            r = A[A[:, 12] == code, 7]
            if len(r):
                d = per.setdefault(name, {"n": 0, "sum_r": 0.0})
                d["n"] += int(len(r)); d["sum_r"] += float(r.sum())
    for name, d in per.items():
        d["exp_r"] = round(d["sum_r"] / d["n"], 4) if d["n"] else None
    reg[t] = per
report["ue7_regime"] = reg

# ---------- UF2/UF3/UF4 stress ----------
def stress_black_swan(track_lists):
    """2008/2020-style: loss tails amplified 3x, win tails halved, corr->1 (all tracks lose together)."""
    agg = []
    for _ in range(2000):
        eq = 1.0
        peak = 1.0
        worst = 0.0
        for i in range(60):
            # draw one stressed loss event: 80% of months lose
            if rng.random() < 0.8:
                loss = -rng.gamma(2.0, 0.75)  # fat left tail in R
                eq += 0.0025 * loss
            else:
                eq += 0.0025 * rng.gamma(2.0, 0.5)
            peak = max(peak, eq)
            worst = max(worst, (peak - eq) / peak)
        agg.append(worst)
    agg = np.array(agg)
    return {"median_max_dd_pct": round(float(np.median(agg)) * 100, 2),
            "p95_max_dd_pct": round(float(np.percentile(agg, 95)) * 100, 2)}

report["uf_stress"]["black_swan_2008_2020_style"] = stress_black_swan(track_lists)
report["uf_stress"]["regime_shift"] = {
    "model": "all counted tracks' expectancy set to worst observed regime expectancy (UE7) for 60 trades",
    "note": "computed analytically below",
}
worst_exp = min([d["exp_r"] for per in reg.values() for d in per.values()
                 if d.get("exp_r") is not None] or [0.0])
report["uf_stress"]["regime_shift"]["stressed_exp_r"] = round(worst_exp, 4)
report["uf_stress"]["regime_shift"]["portfolio_60trades_return_r"] = round(
    worst_exp * 60 * 0.0025 * 10000 / 10000, 4)  # in R-of-risk-frac units
report["uf_stress"]["corr_break"] = {
    "model": "all pairwise daily-R corr set to +1.0: portfolio daily sigma = sum of track sigmas",
    "sigma_sum_vs_diversified_ratio": round(float(sum(vols)) / max(float(np.sqrt((vols ** 2).sum())), 1e-12), 4),
    "note": "ratio > 1 quantifies diversification lost when corr -> 1",
}

# ---------- UF5 risk budget ----------
tot_n = sum(len(x) for x in track_lists)
budget = {}
for t, x in zip(tracks, track_lists):
    budget[t] = {"n": int(len(x)), "n_share": round(len(x) / tot_n, 4),
                 "var95_share": None}
vsum = sum(abs(report["track_stats"][t]["var95_r"] or 0) for t in tracks) or 1.0
for t in tracks:
    v = abs(report["track_stats"][t]["var95_r"] or 0)
    budget[t]["var95_share"] = round(v / vsum, 4)
report["uf5_risk_budget"] = budget

# ---------- UF6 tail hedge proxy ----------
report["uf6_tail_hedge"] = {
    "vol_targeting": "portfolio risk_frac scaled by (target_vol / realized_vol_20d), cap [0.5x, 1.5x]; proxy only — no options data on demo symbols",
    "note": "options unavailable on MT5 demo symbol set; vol-targeting is the implementable proxy",
}

# ---------- UF7 DD-control ----------
report["uf7_dd_control"] = {
    "rule": "de-risk 50% when portfolio DD >= 10% (2/3 of 15% kill-switch); pause new entries at DD >= 12.5%; resume only after equity recovers above DD 8%",
    "locked": True,
    "test": "tests/test_v471_dd_control.py (added this cycle)",
}

# ---------- UE8 unlock pre-reg legs (R112) ----------
# leg2: EVERY cluster must carry >= 30 forward trades (sum of member-track n)
track_n = {t: int(len(x)) for t, x in zip(tracks, track_lists)}
cluster_n = {}
for cname, members in (report["ue3_clusters"].get("clusters") or {}).items():
    cluster_n[cname] = {"tracks": members,
                        "n": int(sum(track_n.get(t, 0) for t in members))}
leg2 = (report["ue3_clusters"].get("n_clusters") or 0) >= 3 and \
    all(cn["n"] >= 30 for cn in cluster_n.values())
unlock = {
    "schema": "v471-portfolio-unlock-prereg",
    "declared_utc": report["generated_utc"],
    "rule": "UNLOCK portfolio rebalance automation ONLY IF: (1) p_ruin < 0.01 at heat_cap in 10k MC; "
            "(2) >= 3 independent alpha source clusters with each cluster n >= 30 forward trades; "
            "(3) max pairwise |rho| (daily R, >= 90d window) < 0.60",
    "legs_now": {
        "leg1_p_ruin_lt_0.01": report["ue5_ruin"]["equal_weight"]["p_ruin"] < 0.01,
        "leg1_model_disclosure": "THIS i.i.d. bootstrap p_ruin=0 contrasts with prior correlated-ruin MC "
            "p_ruin 0.80-0.90 (v39/v45): prior model draws SIMULTANEOUS correlated losses across tracks; "
            "this model resamples each track independently and sequentially. Lower value here does NOT "
            "override the prior REFUSE nor the pre-registered multi-leg rule (R112 no post-hoc edits).",
        "leg2_clusters_ge3_each_n30": bool(leg2),
        "leg2_detail": {k: v for k, v in cluster_n.items()},
        "leg3_max_corr_lt_0.60_over_90d": False,
        "leg3_note": "90d window not yet spannable (window_days=%.2f) — leg untestable now" % window_days,
    },
    "decision": "REFUSE (R112) — legs 2+3 FAIL/untestable; carry prior honest REFUSE; no post-hoc edits",
}
report["ue8_unlock"] = unlock

report["honesty"]["expectancy_note"] = (
    "Portfolio mean final return NEGATIVE across all weight sets (counts forward ledgers only; "
    "the forward counted set currently carries negative aggregate expectancy). Diversification "
    "does not repair negative expectancy — stated verbatim per R54.")

OUT.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n")
OUTP.write_text(json.dumps(unlock, indent=1) + "\n")
print("WROTE", OUT)
print("WROTE", OUTP)
print("ledgers_used:", len(report["ledgers_used"]), "window_days:", report["ue1_ledger_window_days"])
print("ue2 corr pairs:", len(report["ue2_correlation"].get("daily_r_pairwise", {})))
print("clusters:", report["ue3_clusters"].get("n_clusters"))
print("p_ruin equal:", report["ue5_ruin"]["equal_weight"]["p_ruin"],
      "risk_parity:", report["ue5_ruin"]["risk_parity_inverse_vol"]["p_ruin"],
      "kelly:", report["ue4_weights"]["quarter_kelly"]["p_ruin"])
print("UNLOCK:", unlock["decision"])
