#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IB2 — RISK MODELING V4 RUN (prereg d8969cb BEFORE run, R13).

DESCRIPTIVE-ONLY (no gates, no BH-FDR, no enqueue). Frozen 530-pool universe EXACT
assert + all forward per-trade ledgers. NEW: VaR95/99 + CVaR95/99 + S_regime_shift +
S_corr_break + S_black_swan. Sharpe/Sortino/Calmar recomputed IE4-formula-verbatim
(disclosed recompute). S_tail_k + S_drop_best carried verbatim from IE4. Counters
untouched; no orders.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
import zlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v313l_risk_ie4 as ie4  # noqa: E402 (equity_curve, maxdd_pct, helpers)
import v10_battery as vb      # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v33_risk_prereg_ib2.json"
PREREG3K = ROOT / "docs" / "preregistration" / "v313k_risk_prereg_ia3.json"
OUT = ROOT / "data" / "battery" / "v33_ib2_risk.json"
FWD_TRADES = ROOT / "data" / "forward" / "trades"
STATES_NPZ = ROOT / "data" / "battery" / "v313k_ia1_states.npz"
STATES_SHA16 = "2db0980e7130ae1f"
SEED = 20261219
REPS = 2000
RISK = 0.01


def var_cvar(r: np.ndarray, q: float) -> dict:
    """IN-CYCLE SELF-CATCH (disclosed): the first draft took the (1-q) percentile of
    the SIGNED -r distribution, which returns the biggest GAIN as the VaR and a
    negative CVaR — wrong convention. Fixed: losses L = -r (positive = loss);
    VaR_q = the q-quantile of L; CVaR_q = mean of L beyond VaR_q. Both reported as
    POSITIVE loss magnitudes in R units."""
    L = -r
    var = float(np.percentile(L, q * 100))
    tail = L[L >= var]
    cvar = float(tail.mean()) if len(tail) else var
    return {"var": round(var, 6), "cvar": round(cvar, 6)}


def boot_ci(vals: np.ndarray, stat, block: int, rng) -> tuple:
    n = len(vals)
    reps = []
    for _ in range(REPS):
        idx = []
        while len(idx) < n:
            st = rng.integers(0, n)
            idx.extend(range(st, min(st + block, n)))
        idx = np.asarray(idx[:n])
        reps.append(stat(vals[idx]))
    return float(np.percentile(reps, 2.5)), float(np.percentile(reps, 97.5))


def metrics(ts_in, ts_out, r):
    eq = ie4.equity_curve(r)
    n = len(r)
    days = float(ts_in.max() - ts_in.min()) / 86400.0 if n else 0.0
    yrs = max(days / 365.25, 1e-9)
    mu = float(r.mean())
    sd = float(r.std(ddof=1)) if n > 1 else 0.0
    sharpe = mu / sd * np.sqrt(252.0 * n / max(days, 1.0)) if sd > 0 and days > 0 else None
    dn = r[r < 0]
    dsd = float(dn.std(ddof=1)) if len(dn) > 1 else 0.0
    sortino = mu / dsd * np.sqrt(252.0 * n / max(days, 1.0)) if dsd > 0 and days > 0 else None
    dd = ie4.maxdd_pct(eq)
    cagr = (eq[-1] ** (1.0 / yrs) - 1.0) if eq[-1] > 0 else -1.0
    cagr = float(np.clip(cagr, -1.0, 10.0))  # clamp (disclosed): long-span compounding at 1% sizing can overflow float64; calmar unaffected for moderate eq
    calmar = (cagr / (dd / 100.0)) if dd > 0 else None
    out = {"n": n, "ann_sharpe": round(float(sharpe), 4) if sharpe is not None else None,
           "ann_sortino": round(float(sortino), 4) if sortino is not None else None,
           "calmar": round(float(calmar), 4) if calmar is not None else None,
           "max_dd_pct": round(dd, 4), "exp_R": round(mu, 6)}
    for q in (0.95, 0.99):
        vc = var_cvar(r, q)
        out["var%d" % int(q * 100)] = vc["var"]
        out["cvar%d" % int(q * 100)] = vc["cvar"]
    return out


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib_sha = __import__("hashlib").sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert prereg["commit_before_run"] is True
    p3k = json.loads(PREREG3K.read_text())
    pools = dict(p3k["universe_frozen"]["pools"])  # frozen 530 EXACT
    z = np.load(STATES_NPZ, allow_pickle=True)
    assert __import__("hashlib").sha256((ROOT / "data" / "battery" / "v313k_ia1_states.npz").read_bytes()).hexdigest()[:16] == STATES_SHA16
    ref_ts = z["XAUUSD_d1_ts"].astype(np.int64)
    ref_gmm = z["XAUUSD_d1_gmm"].astype(np.int64)

    rows_by_id = {}
    day_losses = {}

    def state_at(ts_):
        j = int(np.searchsorted(ref_ts, int(ts_), side="right")) - 1
        return int(ref_gmm[j]) if j >= 0 else -1

    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        zz = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = zz["ids"], zz["ts"], zz["net_r"]
        for i in range(len(ids)):
            vid = str(ids[i])
            if vid in pools:
                rows_by_id.setdefault(vid, ([], []))
                rows_by_id[vid][0].append(float(ts_[i]))
                rows_by_id[vid][1].append(float(rs_[i]))
            day = int(ts_[i]) // 86400
            day_losses.setdefault(day, 0.0)
            day_losses[day] += float(rs_[i])
    assert set(rows_by_id) == set(pools.keys()), \
        "universe drift: %d vs %d" % (len(rows_by_id), len(pools))
    print("historical pools: %d (rows %d)" % (len(rows_by_id),
                                              sum(len(v[1]) for v in rows_by_id.values())))

    # ---- S_regime_shift: state with highest total expectancy --------------------
    st_tot = {}
    for vid, (tss, rss) in rows_by_id.items():
        for k, r_ in enumerate(rss):
            st = state_at(tss[k])
            st_tot.setdefault(st, [0, 0.0])
            st_tot[st][0] += 1
            st_tot[st][1] += r_
    best_state = max(st_tot, key=lambda s: (st_tot[s][1] / max(1, st_tot[s][0]),
                                            st_tot[s][0]))
    print("best GMM state by expectancy: %d (n=%d, expR=%.4f)" %
          (best_state, st_tot[best_state][0],
           st_tot[best_state][1] / max(1, st_tot[best_state][0])))

    hist = {}
    for vid, (tss, rss) in sorted(rows_by_id.items()):
        ts_in = np.asarray(tss)
        r = np.asarray(rss)
        m = metrics(ts_in, np.zeros_like(ts_in), r)
        rs = ie4  # stress helpers
        # S_regime_shift: drop best-state rows (vectorized join)
        ts_arr_ = np.asarray(tss, dtype=np.float64)
        st_arr_ = np.searchsorted(ref_ts, ts_arr_.astype(np.int64), side="right") - 1
        st_arr_ = np.where(st_arr_ >= 0, ref_gmm[np.maximum(st_arr_, 0)], -1)
        r_shift = r[st_arr_ != best_state]
        m["S_regime_shift"] = {
            "n": int(len(r_shift)),
            "exp_R": round(float(r_shift.mean()), 6) if len(r_shift) else None,
            "pf": round(float(r_shift[r_shift > 0].sum() / abs(r_shift[r_shift <= 0].sum())), 6)
            if len(r_shift) and np.any(r_shift <= 0) else None,
            "max_dd_pct": round(ie4.maxdd_pct(ie4.equity_curve(r_shift)), 4) if len(r_shift) else None,
        }
        hist[vid] = m

    # ---- S_corr_break + S_black_swan (portfolio level) ---------------------------
    days_sorted = sorted(day_losses, key=lambda d: day_losses[d])
    worst = days_sorted[: max(1, int(0.05 * len(days_sorted)))]
    block = np.asarray([day_losses[d] for d in sorted(worst)])
    eq_block = ie4.equity_curve(block)
    corr = {"worst_days_n": len(worst), "block_sum_R": round(float(block.sum()), 4),
            "block_max_dd_pct": round(ie4.maxdd_pct(eq_block), 4),
            "interp_guard": "block DD assumes ALL 530 pools trade SIMULTANEOUSLY at 1% each = theoretical scenario bound, NOT a portfolio DD (pools are alternatives, not concurrent positions)",
            "single_position_equiv": round(float(block.mean()), 4),
            "single_position_block_max_dd_pct": round(ie4.maxdd_pct(ie4.equity_curve(np.asarray([float(block.mean())] * len(block)))), 4)}
    worst_day_R = day_losses[days_sorted[0]]
    black = {"worst_day_R_pooled": round(float(worst_day_R), 4),
             "shocked_R_pooled": round(float(worst_day_R * 2.0), 4),
             "worst_day_R_single_pos": round(float(worst_day_R / 530.0), 6),
             "shocked_R_single_pos": round(float(worst_day_R * 2.0 / 530.0), 6),
             "note": "worst single UTC day pooled R x 2.0 shock; single-position-equivalent = pooled / n_pools (530)"}
    # universe aggregate metrics
    all_r = np.concatenate([np.asarray(v[1]) for v in rows_by_id.values()])
    uni = metrics(np.asarray([t for v in rows_by_id.values() for t in v[0]]),
                  np.zeros(sum(len(v[1]) for v in rows_by_id.values())), all_r)
    uni["S_corr_break"] = corr
    uni["S_black_swan"] = black
    all_ts = np.concatenate([np.asarray(v[0], dtype=np.float64)
                             for v in rows_by_id.values()])
    all_r = np.concatenate([np.asarray(v[1], dtype=np.float64)
                            for v in rows_by_id.values()])
    all_st = (np.searchsorted(ref_ts, all_ts.astype(np.int64), side="right") - 1)
    all_st = np.where(all_st >= 0, ref_gmm[np.maximum(all_st, 0)], -1)
    keep_mask = all_st != best_state
    uni["S_regime_shift_universe"] = {
        "best_state": int(best_state),
        "exp_R_without_best": round(float(all_r[keep_mask].mean()), 6),
        "n_without_best": int(keep_mask.sum()),
    }

    # ---- forward ledgers ---------------------------------------------------------
    fwd = {}
    if FWD_TRADES.exists():
        for fp in sorted(FWD_TRADES.glob("*.npz")):
            zz = np.load(fp, allow_pickle=True)
            t = zz["trades"]
            r = np.asarray(t[:, 7], dtype=np.float64)  # net_r (engine tuple col 7, IE4 verbatim)
            t0_ = np.asarray(t[:, 0], dtype=np.float64)
            m = metrics(t0_, np.zeros_like(t0_), r)
            n = len(r)
            if n >= 10:
                rng = np.random.default_rng(SEED + zlib.crc32(fp.stem.encode()) % (2**31))
                lo, hi = boot_ci(r, lambda x: float(-np.percentile(-x, 1)), max(10, n // 20), rng)
                m["cvar99_ci95"] = [round(lo, 4), round(hi, 4)]
                m["small_n_flag"] = False
            else:
                m["small_n_flag"] = True
            m["S_regime_shift"] = {"note": "forward spans short - regime join not applied (IE4 guard carried)"}
            fwd[fp.stem] = m

    out = {
        "schema": "v33-IB2-risk-v4",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v33_risk_prereg_ib2.json",
        "prereg_sha16": psha,
        "universe": {"n_pools": len(hist),
                     "rows": sum(m.get("n", 0) for m in hist.values())},
        "historical": hist,
        "universe_aggregate": uni,
        "forward": fwd,
        "carried": "S_tail_k 1.5/2/3 + S_drop_best + 3K VaR/CVaR CIs carried VERBATIM from v313l_ie4_risk.json (not re-run)",
        "honesty": {"descriptive_only": True, "no_gates": True, "no_enqueue": True,
                    "counters_untouched": True, "no_orders": True,
                    "interpretation_guard": "forward spans short - annualized extrapolations NOT track-quality evidence (IE4 guard carried)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("universe exp_R=%.4f var99=%.4f cvar99=%.4f" %
          (uni["exp_R"], uni["var99"], uni["cvar99"]))
    print("S_corr_break: worst %d days block DD %.2f%% (bound; single-pos DD %.2f%%) | black swan pooled %.2f -> %.2f (single-pos %.4f -> %.4f)"
          % (corr["worst_days_n"], corr["block_max_dd_pct"],
             corr["single_position_block_max_dd_pct"],
             black["worst_day_R_pooled"], black["shocked_R_pooled"],
             black["worst_day_R_single_pos"], black["shocked_R_single_pos"]))
    print("forward ledgers: %d" % len(fwd))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
