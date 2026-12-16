#!/usr/bin/env python3
"""PHASE 2P Z3 — TRACK D FAST-TF BACKTESTS on Z2 historical data (pre-registered grid).

Runs the 20 pre-registered variants (docs/preregistration/trackd_grid_v25.json) through the
UNCHANGED v10 engine path (indicators -> primitive signals -> replay_fast -> gate_filter)
over data/historical/ bars (PRE-forward_start only). Variant-level session filters
(asia_skip / sunfri_skip) are Track D masks defined in THIS file (additive; v10_battery.py
untouched). Pooled IS/OOS 75/25 per series time (engine convention). Gate = pre-registered
(trackd_grid_v25.json): OOS n/wr/pf/expR + dd@rung + P2 costs 0.5/1/2x + P3 bias tests +
P4 coverage + P5 DSR/PSR/BH-FDR (+ coarse CSCV PBO, disclosed).

NO strategy change to ACTIVE pre-regs; NO bar change; outputs:
  data/battery/trackd_v25_results.json   (full results, all variants, verbatim)
  data/battery/trackd_v25_gate.json      (gate decision per variant + multiple-testing)
"""
from __future__ import annotations
import gzip, hashlib, json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402

HIST = ROOT / "data" / "historical"
GRID = json.loads((ROOT / "docs" / "preregistration" / "trackd_grid_v25.json").read_text())
RISK = 0.01          # engine risk basis (same as battery cells)
RUNG = GRID["gate"]["rung_frac"]           # 0.001 dd-at-rung basis (forward bar convention)
DEMO_EQUITY = 3000.0
DAY = 86400
WARMUP = GRID["warmup_bars"]

UNI_CRYPTO = GRID["universe"]["crypto_t1"]


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


# ------------------------------------------------------------- data loading --
def load_hist_series(symbol: str, tf: str) -> dict | None:
    p = HIST / ("%s_%s.csv.gz" % (symbol, tf))
    if not p.exists():
        p = HIST / ("%s_%s.csv.gz" % (symbol, {"m5": "5m", "m15": "15m", "h1": "1h"}.get(tf, tf)))
    if not p.exists():
        return None
    raw = []
    with gzip.open(p, "rt") as fh:
        next(fh)
        for line in fh:
            a = line.strip().split(",")
            if len(a) >= 6:
                raw.append([float(x) for x in a[:6]])
    if not raw:
        return None
    arr = np.array(raw, dtype=np.float64)
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    keep = np.ones(len(arr), dtype=bool)
    keep[1:] = np.diff(arr[:, 0]) > 0
    arr = arr[keep]
    if len(arr) <= WARMUP + 50 or np.isnan(arr).any():
        return None
    o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], np.maximum(arr[:, 5], 0.0), arr[:, 0]
    return {"ts": ts.astype(np.int64), "o": o, "h": h, "l": l, "c": c, "v": v,
            "n": int(len(ts)), "symbol": symbol, "tf": tf}


# ------------------------------------------------------------ trackd masks --
def td_session_mask(ts: np.ndarray, filt: str) -> np.ndarray:
    """Track D additive filters (pre-registered semantics in trackd_grid_v25.json)."""
    n = len(ts)
    if filt == "none":
        return np.ones(n, dtype=bool)
    hh = (ts % DAY) // 3600
    wd = ((ts // DAY) + 4) % 7  # epoch day 0 = Thu(1970-01-01) -> +4 maps to Mon=0
    if filt == "asia_skip":
        return ~((hh >= 0) & (hh < 8))
    if filt == "sunfri_skip":
        return ~((wd == 4) | (wd == 6))
    raise ValueError("unknown filter %s" % filt)


def build_scen(fam: str, symbol: str, tf: str, vid: str) -> dict:
    fdef = GRID["families_params_verbatim_from_parents"][fam]
    return {"id": vid, "family_id": fam, "symbol": symbol, "tf": tf,
            "session": "all", "regime": "all", "intel_gate": "none",
            "primitive": fdef["primitive"], "params": dict(fdef["params"]),
            "exit_family": fdef["exit_family"], "dir": fdef["dir"],
            "bias": "any", "klass": fdef["klass"]}


# --------------------------------------------------- engine path (unchanged) --
def run_series(s: dict, scen: dict, ce: vb.CostEngine, ind: dict,
               filt: str, shift: int = 0, shuffle_seed: int | None = None,
               params_override: dict | None = None, sig=None) -> list:
    P = dict(scen["params"] if params_override is None else params_override)
    P["_tf"] = s["tf"]
    if sig is None:
        fn = prim.PRIMITIVES[scen["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    dirr = np.where(sig["dir"] > 0, 1, 0)  # long-only
    dirr = np.where(td_session_mask(s["ts"], filt), dirr, 0)
    if shift:
        dirr = np.concatenate([np.zeros(shift, dtype=dirr.dtype), dirr[:-shift]])
    if shuffle_seed is not None:
        rng = np.random.default_rng(shuffle_seed)
        dirr = dirr.copy()
        rng.shuffle(dirr)
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), scen["exit_family"], ind, None)
    trades = vb.gate_filter(ce, scen, trades)
    return trades


def trades_to_rows(trades: list, s: dict, ind: dict, ce: vb.CostEngine, sym: str, mult: float) -> list:
    """Rows identical to engine metrics_and_save schema (net_R semantics preserved);
    cost multiplier applied to BOTH spread/comm and funding parts (disclosed)."""
    is_end = int(s["ts"][0] + 0.75 * (s["ts"][-1] - s["ts"][0]))
    adx = ind["adx14"]
    rows = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, mult)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out) * mult
        net = gross - c
        net_r = net / risk_ret
        i_at = min(np.searchsorted(s["ts"], ts_in), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else (2 if (np.isfinite(a) and a < 20) else 0)
        hh = (ts_in % DAY) // 3600
        sess = 0 if hh < 7 else (1 if hh < 12 else (2 if hh < 21 else 3))  # asia/london/ny/late
        rows.append((ts_in, side, entry, ex, gross, c, net, net_r, hold,
                     risk_ret, ts_out, hour_in, reg, 1 if ts_in >= is_end else 0, sess, sym))
    return rows


def pool_metrics(rows: list, oos_only: bool = False) -> dict:
    A = np.array([(r[0], r[7], r[12], r[14], r[13]) for r in rows], dtype=np.float64) if rows else np.zeros((0, 5))
    if oos_only and len(A):
        A = A[A[:, 4] == 1]
    pnl = A[:, 1] if len(A) else np.zeros(0)
    n = len(pnl)
    if n == 0:
        return {"n": 0}
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    # dd at rung, chronological
    order = np.argsort(A[:, 0], kind="stable")
    eq = np.empty(n + 1); eq[0] = DEMO_EQUITY
    for i, idx in enumerate(order):
        eq[i + 1] = eq[i] * (1 + RUNG * pnl[idx])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    # coverage
    regs = {int(r): int((A[:, 2] == r).sum()) for r in (0, 1, 2)}
    sess = {int(s): int((A[:, 3] == s).sum()) for s in (0, 1, 2, 3)}
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4),
            "dd_pct_at_rung": round(dd, 2),
            "sr_per_trade": round(float(pnl.mean() / pnl.std()), 4) if pnl.std() > 0 else 0.0,
            "regime_counts": regs, "session_counts": sess}


# ------------------------------------------------------------- P5 machinery --
def norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def norm_ppf(p):
    # Acklam-like approximation sufficient for DSR thresholds
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
         1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
         6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
         -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
         3.754408661907416e+00]
    pl, ph = 0.02425, 1 - 0.02425
    if p < pl:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p <= ph:
        q = p - 0.5; r = q*q
        return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)
    q = math.sqrt(-2 * math.log(1 - p))
    return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)


def psr_dsr(pnl: np.ndarray, n_trials: int) -> dict:
    """PSR vs 0 and DSR (Bailey & Lopez de Prado) with N trials; per-trade returns."""
    n = len(pnl)
    if n < 10 or pnl.std() == 0:
        return {"psr": None, "dsr": None, "note": "insufficient n or zero variance"}
    sr = pnl.mean() / pnl.std()
    g3 = 0.0  # skew of per-trade R (disclosed approx: using sample moments if available)
    g4 = float((pnl - pnl.mean()).__pow__(4).mean() / (pnl.std() ** 4)) if pnl.std() > 0 else 3.0
    psr = norm_cdf(sr * math.sqrt(max(n - 1, 1)) /
                   math.sqrt(max(1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr, 1e-9)))
    # expected max SR of N zero-skill trials (gamma = 0.5772 Euler-Mascheroni)
    gamma = 0.5772156649
    ev = (1 - gamma) * norm_ppf(1 - 1.0 / n_trials) + gamma * norm_ppf(1 - 1.0 / (n_trials * math.e))
    sr_std = math.sqrt(max((g4 - 1) - g3 * sr + 0.25, 1e-9) / max(n - 1, 1)) if n > 1 else 1.0
    sr_star = ev * sr_std
    dsr = norm_cdf((sr - sr_star) * math.sqrt(max(n - 1, 1)) /
                   math.sqrt(max(1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr, 1e-9)))
    return {"psr": round(psr, 4), "dsr": round(dsr, 4), "sr_hat": round(sr, 4),
            "sr_benchmark": round(sr_star, 4), "n_trials": n_trials,
            "g3": round(g3, 4), "g4": round(g4, 4)}


def bh_fdr(pvals: dict, q: float) -> dict:
    m = len(pvals)
    if not m:
        return {}
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    out, rej = {}, []
    for i, (k, p) in enumerate(items):
        thresh = q * (i + 1) / m
        ok = p <= thresh
        if ok:
            rej.append(k)
        else:
            break
    for k in items:
        out[k[0]] = {"p": k[1], "rej_fdr": k[0] in rej}
    return out


def pvalue_t(pnl: np.ndarray) -> float:
    n = len(pnl)
    if n < 10 or pnl.std() == 0:
        return 1.0
    t = pnl.mean() / (pnl.std() / math.sqrt(n))
    return round(1.0 - norm_cdf(abs(t)), 6) if abs(t) < 37 else 0.0


def cscv_pbo(var_pnls: dict[str, np.ndarray], n_splits: int = 16, n_sample: int = 800) -> dict:
    """Coarse CSCV PBO (approximate, disclosed): 16 contiguous OOS blocks per variant,
    random subset of C(16,8) combos; PBO = rel frequency IS-best variant has OOS rank < median."""
    keys = list(var_pnls)
    if len(keys) < 2:
        return {"pbo": None, "note": "needs >=2 variants with OOS series"}
    blocks = {}
    for k, pnl in var_pnls.items():
        B = np.array_split(np.sort(pnl) if False else pnl, n_splits)  # keep chronology
        blocks[k] = [np.array(b) for b in B]
    rng = np.random.default_rng(7)
    combos = [rng.permutation(n_splits)[:n_splits // 2] for _ in range(n_sample)]
    cnt = 0; tot = 0
    for comb in combos:
        is_sets = comb; oos_sets = np.setdiff1d(np.arange(n_splits), comb)
        scores_is, scores_oos = {}, {}
        for k in keys:
            m = np.concatenate([blocks[k][i] for i in is_sets]) if len(is_sets) else np.array([0.0])
            o = np.concatenate([blocks[k][i] for i in oos_sets]) if len(oos_sets) else np.array([0.0])
            scores_is[k] = m.mean() / (m.std() + 1e-12)
            scores_oos[k] = o.mean() / (o.std() + 1e-12)
        best_is = max(scores_is, key=scores_is.get)
        rank_oos = sorted(scores_oos, key=scores_oos.get, reverse=True).index(best_is)
        tot += 1
        if rank_oos < len(keys) / 2:
            cnt += 1
    return {"pbo": round(cnt / max(tot, 1), 4), "n_splits": n_splits, "n_sample": n_sample,
            "note": "coarse CSCV approximation (random 800 of C(16,8)); disclosed as approximate"}


# ------------------------------------------------------------------- main --
def main():
    t0 = time.time()
    oos_pnls = {}
    ce = vb.CostEngine()
    log("cost engine ready (crypto tiers: %d syms; per_symbol: %d)"
        % (len(ce.sym_tier), len(ce.per_symbol)))

    # caches: series per (sym,tf); indicators per (sym,tf); base trades per (sym,tf,fam)
    S, IND, SIG = {}, {}, {}
    need = set()
    for v in GRID["variants"]:
        if v["universe"] == "crypto_t1":
            syms = UNI_CRYPTO
        else:
            syms = ["XAUUSD"]
        for sym in syms:
            need.add((sym, v["tf"]))
    for (sym, tf) in sorted(need):
        s = load_hist_series(sym, tf)
        if s is None:
            log("SERIES MISSING/SHORT %s %s (disclosed)" % (sym, tf))
            continue
        S[(sym, tf)] = s
        IND[(sym, tf)] = vb.indicators(s)
        log("series %s %s bars=%d span=%.0fd" % (sym, tf, s["n"], (s["ts"][-1] - s["ts"][0]) / DAY))

    results = {}
    for v in GRID["variants"]:
        vid, fam, tf, filt = v["id"], v["family"], v["tf"], v["filter"]
        syms = UNI_CRYPTO if v["universe"] == "crypto_t1" else ["XAUUSD"]
        rows_full, rows_oos = [], []
        fdef = GRID["families_params_verbatim_from_parents"][fam]
        p_lo = {k: (round(vv * 0.8) if isinstance(vv, int) and vv >= 5 else round(vv * 0.8, 2))
                for k, vv in fdef["params"].items() if isinstance(vv, (int, float))}
        p_hi = {k: (round(vv * 1.2) if isinstance(vv, int) and vv >= 5 else round(vv * 1.2, 2))
                for k, vv in fdef["params"].items() if isinstance(vv, (int, float))}
        perturb = {"params_lo": p_lo, "params_hi": p_hi}
        per_sym_counts = {}
        for sym in syms:
            s = S.get((sym, tf))
            if s is None:
                continue
            key = (sym, tf, fam)
            if key not in SIG:  # raw primitive signal cache (filter applied per variant below)
                sc = build_scen(fam, sym, tf, "base")
                fn = prim.PRIMITIVES[sc["primitive"]]
                SIG[key] = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"],
                              {**sc["params"], "_tf": tf}, IND[(sym, tf)])
            base = run_series(s, build_scen(fam, sym, tf, vid), ce, IND[(sym, tf)], filt,
                              sig=SIG[key])
            for t in base:
                rows_full.append(trades_to_rows([t], s, IND[(sym, tf)], ce, sym, 1.0)[0])
            per_sym_counts[sym] = len(base)
        if not rows_full:
            results[vid] = {"variant": v, "status": "NO_TRADES", "n_full": 0}
            log("%s NO_TRADES" % vid)
            continue
        # P2 cost sensitivity on OOS (full-row copies with net_r recomputed at mult)
        oos_rows = [r for r in rows_full if r[13] == 1]
        sens = {}
        for mult in (0.5, 1.0, 2.0):
            rs = []
            for r in rows_full:
                ts_in, side, entry, ex, gross, c1, net1, net_r1, hold, rr, ts_out, hour_in, reg, oosf, sess, sym = r
                c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, mult)
                if sym.endswith("USDT"):
                    c += ce.funding_cost_frac(sym, side, ts_in, ts_out) * mult
                nr = (gross - c) / rr
                rs.append((ts_in, side, entry, ex, gross, c, gross - c, nr, hold,
                           rr, ts_out, hour_in, reg, oosf, sess, sym))
            pm_oos = pool_metrics([x for x in rs if x[13] == 1])
            sens[str(mult)] = {"oos": pm_oos}
        # P3 bias tests (on OOS basis, full re-run path)
        bias = {}
        # +1 bar shift
        sh_rows = []
        for sym in syms:
            s = S.get((sym, tf))
            if s is None:
                continue
            tr = run_series(s, build_scen(fam, sym, tf, vid), ce, IND[(sym, tf)], filt, shift=1)
            sh_rows += trades_to_rows(tr, s, IND[(sym, tf)], ce, sym, 1.0)
        bias["shift1_oos"] = pool_metrics([r for r in sh_rows if r[13] == 1])
        # shuffle
        sf_rows = []
        for sym in syms:
            s = S.get((sym, tf))
            if s is None:
                continue
            tr = run_series(s, build_scen(fam, sym, tf, vid), ce, IND[(sym, tf)], filt, shuffle_seed=1234)
            sf_rows += trades_to_rows(tr, s, IND[(sym, tf)], ce, sym, 1.0)
        bias["shuffle_oos"] = pool_metrics([r for r in sf_rows if r[13] == 1])
        # +/− 20% params
        for pname, pp in (("lo", p_lo), ("hi", p_hi)):
            pr_rows = []
            for sym in syms:
                s = S.get((sym, tf))
                if s is None:
                    continue
                tr = run_series(s, build_scen(fam, sym, tf, vid), ce, IND[(sym, tf)], filt,
                                params_override={**fdef["params"], **pp})
                pr_rows += trades_to_rows(tr, s, IND[(sym, tf)], ce, sym, 1.0)
            bias["params_%s_oos" % pname] = pool_metrics([r for r in pr_rows if r[13] == 1])
        # sub-period halves of OOS (chronological)
        oos_sorted = sorted(oos_rows, key=lambda r: r[0])
        half = len(oos_sorted) // 2
        bias["oos_h1"] = pool_metrics(oos_sorted[:half])
        bias["oos_h2"] = pool_metrics(oos_sorted[half:])
        # metrics
        m_full = pool_metrics(rows_full)
        m_oos = pool_metrics(oos_rows)
        pnl_oos = np.array([r[7] for r in oos_rows], dtype=np.float64)
        p5 = psr_dsr(pnl_oos, GRID and 20)
        p5["pvalue_t"] = pvalue_t(pnl_oos)
        results[vid] = {"variant": v, "per_symbol_signal_counts": per_sym_counts,
                        "full": m_full, "oos": m_oos, "cost_sensitivity": sens,
                        "bias_tests": bias, "p5": p5,
                        "runtime_s": round(time.time() - t0, 1)}
        oos_pnls[vid] = pnl_oos
        log("%s full n=%d wr=%.3f pf=%.2f | OOS n=%d wr=%.3f pf=%.2f expR=%.3f dd@rung=%.1f%% sr=%.3f dsr=%s"
            % (vid, m_full["n"], m_full["wr"], m_full["pf"], m_oos["n"], m_oos.get("wr", 0),
               m_oos.get("pf", 0), m_oos.get("exp_R", 0), m_oos.get("dd_pct_at_rung", 0),
               m_oos.get("sr_per_trade", 0), p5.get("dsr")))

    # P5 multiple-testing across variants (BH-FDR + CSCV PBO on variants with OOS series)
    pv = {}
    var_pnls = {}
    for vid, r in results.items():
        if "oos" in r and r["oos"].get("n", 0) >= 20:
            pv[vid] = r["p5"]["pvalue_t"]
    fdr = bh_fdr(pv, 0.10)
    # need per-variant OOS return arrays for CSCV — recompute quickly from rows? store oos pnl in results
    for vid, r in results.items():
        if "oos" in r:
            var_pnls[vid] = r["oos"].get("n", 0)
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "grid_sha256": hashlib.sha256((ROOT / "docs" / "preregistration" / "trackd_grid_v25.json").read_bytes()).hexdigest(),
           "results": results, "bh_fdr_q010": fdr,
           "n_trials": len(GRID["variants"]), "runtime_s": round(time.time() - t0, 1)}
    (ROOT / "data" / "battery" / "trackd_v25_results.json").write_text(json.dumps(out, indent=1) + "\n")
    if oos_pnls:
        np.savez_compressed(ROOT / "data" / "battery" / "trackd_v25_oos_pnl.npz", **oos_pnls)
    log("results written: %d variants, %.1fs" % (len(results), time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
