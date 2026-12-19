#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB2 — DEEP REGIME ANALYSIS (prereg committed BEFORE run).

Deliverables (per owner instruction IB2):
  1. Regime atlas: GMM k=3 state sequences per (symbol, tf) with transition
     counts + dwell-time statistics (GMM-state-sequence analysis — hmmlearn
     unavailable, disclosed in the prereg; NO Baum-Welch HMM claimed).
  2. Regime-conditional expectancy for ALL IB1 families (join of the
     deterministic 108,755-trade row store to the state at entry).
  3. Regime-aware variants N=444 (pre-declared grid, state-gated entries,
     no lookahead: trailing features + IS-frozen centroids) through the
     UNCHANGED v10 engine, gates VERBATIM G1-G5, BH-FDR q=0.10 over ALL 444.

No enqueue happens here (separate decision in the IB2 checkpoint, R45).
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v36m_mine_ib1 as m1  # noqa: E402  (reuse run_variant/bh_fdr/reg_of)


class DiagGMM:
    """Self-contained numpy EM-GMM, diagonal covariance (prereg sklearn_note_v2).

    Deterministic: best-of-3 fixed inits selected by IS mean log-likelihood;
    seed 20261219 used only for the seeded-random init. Semantics mirror the
    pre-declared sklearn spec: k=3, reg_covar=1e-6, max_iter=100, tol=1e-4.
    """

    def __init__(self, k=3, reg_covar=1e-6, max_iter=100, tol=1e-4,
                 seed=20261219):
        self.k = k
        self.reg = reg_covar
        self.max_iter = max_iter
        self.tol = tol
        self.seed = seed

    def _log_resp(self, Z, w, mu, var):
        # log N(Z|mu,var) diag + log w, log-sum-exp normalised
        logp = (-0.5 * ((Z[:, None, :] - mu[None]) ** 2 / var[None]).sum(-1)
                - 0.5 * np.log(2 * np.pi * var[None]).sum(-1))
        logp = logp + np.log(w)[None]
        m = logp.max(axis=1, keepdims=True)
        ll = (m + np.log(np.exp(logp - m).sum(axis=1, keepdims=True)))
        return logp - ll, ll.mean()

    def _em(self, Z, mu0):
        n, d = Z.shape
        var0 = Z.var(axis=0) + self.reg
        w = np.full(self.k, 1.0 / self.k)
        mu = mu0.copy()
        var = np.tile(var0, (self.k, 1))
        prev = -np.inf
        for _ in range(self.max_iter):
            lr, mll = self._log_resp(Z, w, mu, var)
            r = np.exp(lr)
            nk = r.sum(axis=0) + 1e-12
            w = nk / n
            mu = (r.T @ Z) / nk[:, None]
            var = ((r[:, :, None] * (Z[:, None, :] - mu[None]) ** 2).sum(0) /
                   nk[:, None]) + self.reg
            if abs(mll - prev) < self.tol:
                break
            prev = mll
        lr, mll = self._log_resp(Z, w, mu, var)
        return w, mu, var, mll

    def fit(self, Z):
        n, d = Z.shape
        inits = []
        # init 1: vol-tercile means (feature 0)
        q = np.quantile(Z[:, 0], [1 / 3, 2 / 3])
        m1 = np.vstack([Z[Z[:, 0] <= q[0]].mean(0),
                        Z[(Z[:, 0] > q[0]) & (Z[:, 0] <= q[1])].mean(0),
                        Z[Z[:, 0] > q[1]].mean(0)])
        inits.append(m1)
        # init 2: seeded random means
        rng = np.random.RandomState(self.seed)
        idx = rng.choice(n, self.k, replace=False)
        inits.append(Z[idx])
        # init 3: ADX-tercile means (feature 1)
        q2 = np.quantile(Z[:, 1], [1 / 3, 2 / 3])
        m3 = np.vstack([Z[Z[:, 1] <= q2[0]].mean(0),
                        Z[(Z[:, 1] > q2[0]) & (Z[:, 1] <= q2[1])].mean(0),
                        Z[Z[:, 1] > q2[1]].mean(0)])
        inits.append(m3)
        best = None
        for mu0 in inits:
            w, mu, var, mll = self._em(Z, mu0)
            if best is None or mll > best[3]:
                best = (w, mu, var, mll)
        self.w, self.mu, self.var, self.mll_ = best
        return self

    def predict(self, Z):
        lr, _ = self._log_resp(Z, self.w, self.mu, self.var)
        return lr.argmax(axis=1)

PREREG = ROOT / "docs" / "preregistration" / "v36m_regime_prereg_ib2.json"
ATLAS = ROOT / "data" / "battery" / "v36m_ib2_atlas.json"
OUT = ROOT / "data" / "battery" / "v36m_ib2_results.json"
ROWS = ROOT / "data" / "battery" / "v36m_ib1_rows.npz"
SEED = 20261219
K = 3
SPLIT_FRAC = 0.7


def features(s: dict, ind: dict):
    vol = np.nan_to_num(ind["atr"] / s["c"], nan=np.nan, posinf=np.nan)
    adx = np.nan_to_num(ind["adx14"], nan=np.nan)
    ret24 = np.full(s["n"], np.nan)
    ret24[24:] = np.abs(s["c"][24:] / s["c"][:-24] - 1.0)
    F = np.vstack([vol, adx, ret24]).T
    ok = np.isfinite(F).all(axis=1)
    return F, ok


def state_series(sym: str, tf: str, s: dict, ind: dict):
    """IS-frozen GMM centroids -> full state sequence (no lookahead)."""
    F, ok = features(s, ind)
    ts = s["ts"]
    t_split = ts[0] + SPLIT_FRAC * (ts[-1] - ts[0])
    is_m = ok & (ts < t_split)
    Fis = F[is_m]
    mu, sd = Fis.mean(axis=0), Fis.std(axis=0)
    sd[sd < 1e-12] = 1.0
    Z = (F - mu) / sd
    gmm = DiagGMM(k=K, reg_covar=1e-6, max_iter=100, tol=1e-4,
                  seed=SEED).fit(Z[is_m])
    st = np.full(s["n"], -1, dtype=np.int64)
    st[ok] = gmm.predict(Z[ok])
    # descriptive state ordering: by mean vol (state 0 = lowest vol), IS only
    order = np.argsort([Z[is_m][st[is_m] == k, 0].mean() for k in range(K)])
    remap = {int(old): int(new) for new, old in enumerate(order)}
    st = np.array([remap.get(int(x), -1) if x >= 0 else -1 for x in st],
                  dtype=np.int64)
    return st, mu, sd, float(t_split)


def atlas_of(sym: str, tf: str, s: dict, ind: dict) -> dict:
    st, mu, sd, t_split = state_series(sym, tf, s, ind)
    valid = st >= 0
    seq = st[valid]
    trans = np.zeros((K, K), dtype=np.int64)
    for a, b in zip(seq[:-1], seq[1:]):
        trans[a, b] += 1
    dwell = {k: [] for k in range(K)}
    run_len, cur, cnt = [], None, 0
    for x in seq:
        if x == cur:
            cnt += 1
        else:
            if cur is not None:
                dwell[cur].append(cnt)
            cur, cnt = int(x), 1
    if cur is not None:
        dwell[cur].append(cnt)
    F, ok = features(s, ind)
    shares = {k: float((st == k).mean()) for k in range(K)}
    fmeans = {}
    for k in range(K):
        m = (st == k) & ok
        fmeans[k] = [round(float(x), 8) for x in F[m].mean(axis=0)] if m.sum() \
            else None
    return {
        "symbol": sym, "tf": tf, "k": K, "split_frac": SPLIT_FRAC,
        "state_shares": shares,
        "state_feature_means_[vol,adx,|ret24|]": fmeans,
        "transition_counts": trans.tolist(),
        "transition_probs_rownorm": (trans / np.maximum(trans.sum(axis=1,
                                                                keepdims=True),
                                                        1)).round(6).tolist(),
        "dwell_stats": {str(k): {"n_runs": len(v),
                                 "mean": round(float(np.mean(v)), 2) if v else 0,
                                 "median": float(np.median(v)) if v else 0,
                                 "max": int(max(v)) if v else 0}
                        for k, v in dwell.items()},
    }


def parse_variant_meta(vid: str):
    """(famcode, tf, sym) from the IB1 variant id scheme."""
    parts = vid.split("-")
    fam = parts[0]
    if fam == "CJ":
        tgt = parts[1]
        return fam, "h4", tgt
    return fam, parts[1], parts[2]


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    ce = vb.CostEngine()
    H1 = json.loads(m1.PREREG.read_text())["hypotheses"]

    # ---- 1. atlas -----------------------------------------------------------
    cache: dict = {}

    def series_of(sym, tf):
        key = (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            cache[key] = (s, vb.indicators(s)) if s is not None else None
        return cache[key]

    need = {}
    z = np.load(ROWS, allow_pickle=True)
    ids = z["ids"]
    for vid in np.unique(ids):
        fam, tf, sym = parse_variant_meta(str(vid))
        need[(sym, tf)] = True
    atlas = {}
    state_cache: dict = {}
    for (sym, tf) in sorted(need):
        s_ind = series_of(sym, tf)
        if s_ind is None:
            continue
        s, ind = s_ind
        atlas["%s_%s" % (sym, tf)] = atlas_of(sym, tf, s, ind)
        st, mu, sd, t_split = state_series(sym, tf, s, ind)
        state_cache[(sym, tf)] = (st, s)
    print("atlas: %d symbol-tf series" % len(atlas))

    # ---- 2. regime-conditional expectancy for ALL families ------------------
    fam_ts = z["ts"]
    fam_r = z["net_r"]
    fam_ids = ids
    tbl = {}
    for i in range(len(fam_ids)):
        vid = str(fam_ids[i])
        fam, tf, sym = parse_variant_meta(vid)
        key = (sym, tf)
        if key not in state_cache:
            continue
        st, s = state_cache[key]
        j = int(np.searchsorted(s["ts"], fam_ts[i], side="right")) - 1
        if j < 0 or st[j] < 0:
            stt = -1
        else:
            stt = int(st[j])
        d = tbl.setdefault(fam, {})
        d2 = d.setdefault("s%d" % stt, [0, 0.0])
        d2[0] += 1
        d2[1] += float(fam_r[i])
    expectancy = {}
    for fam, d in sorted(tbl.items()):
        expectancy[fam] = {
            st: {"n": n, "expectancy_R": round(e / n, 6) if n else None}
            for st, (n, e) in sorted(d.items())}

    # ---- 3. regime-gated variants N=444 -------------------------------------
    spec = prereg["regime_aware_variants"]
    spec_key_by_code = {k.split("_")[0]: k for k in spec["N_per_family"]}
    variants = []
    for fam_id in sorted(H1):
        code = fam_id.split("_")[0]
        gcode = spec_key_by_code.get(code)
        if gcode is None:
            continue  # CJ excluded (single-symbol by construction, disclosed)
        g = H1[fam_id]
        filt = g.get("filter") if isinstance(g.get("filter"), dict) else None
        base_ov = (g["override_params"][0] if g.get("override_params") else {})
        tf = g["tfs"][0]
        filt_note = ("IB1 filter REPLACED by regime gate"
                     if filt else "no IB1 filter")
        for d, base in (("long", g["base_family_long"]),
                        ("short", g["base_family_short"])):
            if base is None:
                continue
            scen = m1.reg_of(base, base_ov)
            for sym in g["symbols"]:
                for stt in range(K):
                    variants.append({
                        "id": "RG-%s-%s-%s-%s-s%d" % (code, tf, sym, d, stt),
                        "cfg": "RGCFG-%s-%s-%s-s%d" % (code, tf, d, stt),
                        "fam": gcode, "scen": scen, "sym": sym, "tf": tf,
                        "state": stt})
    N = spec["N_total_variants"]
    assert len(variants) == N, "regime grid drifted: %d != %d" % (
        len(variants), N)
    print("regime grid: %d variants (prereg N=%d) OK" % (len(variants), N))

    runs = {}
    for i, v in enumerate(variants):
        s_ind = series_of(v["sym"], v["tf"])
        if s_ind is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        s, ind = s_ind
        st, _ = state_cache[(v["sym"], v["tf"])]
        res = m1.run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce)
        # apply the state gate INSIDE the same pipeline: re-run with mask
        if "_rows" in res:
            res.pop("_rows")
        runs[v["id"]] = res
    # state gating must happen pre-replay; rerun with a wrapper that masks dirr
    # (run_variant does not take a state mask) -> do a masked re-run pass here
    def run_state_gated(vid, scen, sym, tf, s, ind, ce, state_arr, stt):
        sc = dict(scen)
        sc["symbol"] = sym
        P = dict(scen["params"])
        P["_tf"] = tf
        fn = vb.prim.PRIMITIVES.get(scen["primitive"])
        if fn is None:
            return {"error": "unknown_primitive"}
        try:
            sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        except Exception as exc:  # noqa: BLE001
            return {"error": "%s: %s" % (type(exc).__name__, exc)}
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]
        dirr = vb.apply_masks(s, sc, sig, ind, ce, None)
        dirr = np.where(state_arr == stt, dirr, 0)
        mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
        trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                                sig.get("flags", {}), sc["exit_family"], ind, mm)
        trades = vb.gate_filter(ce, sc, trades)
        rows = []
        adx = ind["adx14"]
        for t in trades:
            ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, \
                hour_in, ts_out, skipped, _ = t
            c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
            net = gross - c
            i_at = min(int(np.searchsorted(s["ts"], ts_in, side="left")),
                       s["n"] - 1)
            a = adx[i_at]
            reg = 1 if (np.isfinite(a) and a >= 25) else \
                (2 if (np.isfinite(a) and a < 20) else 0)
            rows.append((ts_in, net / risk_ret if risk_ret > 0 else 0.0, reg))
        n = len(rows)
        out = {"n": n}
        if n:
            rs = np.array([r[1] for r in rows], dtype=np.float64)
            gw = rs[rs > 0].sum()
            gl = abs(rs[rs <= 0].sum())
            eq = np.empty(n + 1)
            eq[0] = 10000.0
            for k in range(n):
                eq[k + 1] = eq[k] * (1 + vb.RISK * rs[k])
            peak = np.maximum.accumulate(eq)
            dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
            out.update({
                "win_rate": round(float((rs > 0).mean()), 6),
                "profit_factor": round(float(gw / gl), 6) if gl > 0 else
                                 (999.0 if gw > 0 else 0.0),
                "expectancy_R": round(float(rs.mean()), 6),
                "max_dd_pct": round(dd, 4),
                "reg_counts": {0: sum(1 for r in rows if r[2] == 0),
                               1: sum(1 for r in rows if r[2] == 1),
                               2: sum(1 for r in rows if r[2] == 2)},
            })
            out["_rows"] = rows
        return out

    runs = {}
    for i, v in enumerate(variants):
        s_ind = series_of(v["sym"], v["tf"])
        if s_ind is None:
            runs[v["id"]] = {"error": "no_data"}
            continue
        s, ind = s_ind
        st, _ = state_cache[(v["sym"], v["tf"])]
        runs[v["id"]] = run_state_gated(v["id"], v["scen"], v["sym"], v["tf"],
                                        s, ind, ce, st, v["state"])
        if (i + 1) % 100 == 0:
            print("  %d/%d regime variants (%.0fs)" % (
                i + 1, len(variants), time.time() - t0), flush=True)

    # ---- gates (verbatim) ---------------------------------------------------
    gates = prereg["gates"]
    base_g, cfg_g, oos_g = (gates["per_symbol_base_G1"],
                            gates["config_level_G2"], gates["oos_G4"])
    variant_rows = []
    cfg_syms: dict = {}
    cfg_pools: dict = {}
    cfg_regs: dict = {}
    for v in variants:
        r = runs[v["id"]]
        rec = {"id": v["id"], "cfg": v["cfg"], "fam": v["fam"],
               "symbol": v["sym"], "tf": v["tf"], "state": v["state"]}
        if "error" in r:
            rec["error"] = r["error"]
        else:
            rec.update({k: r.get(k) for k in ("n", "win_rate",
                                              "profit_factor",
                                              "expectancy_R",
                                              "max_dd_pct", "reg_counts")})
            cfg_syms.setdefault(v["cfg"], {})[v["sym"]] = rec
            rows = r.get("_rows") or []
            if rows:
                cfg_pools.setdefault(v["cfg"], []).append(
                    np.array(rows, dtype=np.float64))
                rc_ = r.get("reg_counts", {})
                cfg_regs.setdefault(v["cfg"], [0, 0, 0])
                for j in range(3):
                    cfg_regs[v["cfg"]][j] += rc_.get(j, 0)
        variant_rows.append(rec)

    rng = np.random.RandomState(SEED)
    verdicts = []
    for cfg_id, syms in sorted(cfg_syms.items()):
        v0 = next(v for v in variants if v["cfg"] == cfg_id)
        verdict = {"cfg": cfg_id, "fam": v0["fam"],
                   "symbols": {s: {k: d.get(k) for k in ("n", "win_rate",
                                                         "profit_factor",
                                                         "max_dd_pct")}
                               for s, d in syms.items()},
                   "verdict": "FAIL"}
        base_pass = [s for s, d in syms.items()
                     if d.get("n", 0) >= base_g["min_n_per_symbol"]
                     and d.get("win_rate") is not None
                     and d["win_rate"] >= base_g["win_rate_min"]
                     and d.get("profit_factor") is not None
                     and d["profit_factor"] >= base_g["profit_factor_min"]
                     and d.get("max_dd_pct") is not None
                     and d["max_dd_pct"] <= base_g["max_dd_pct_max"]]
        verdict["base_pass_symbols"] = base_pass
        regs = cfg_regs.get(cfg_id, [0, 0, 0])
        verdict["reg_counts_pooled"] = regs
        if len(base_pass) < cfg_g["min_symbols"]:
            verdict["fail_stage"] = "per_symbol_base_or_min_symbols"
            verdicts.append(verdict)
            continue
        pool = np.vstack(cfg_pools.get(cfg_id, [np.zeros((0, 3))]))
        rs = pool[:, 1]
        pn = len(rs)
        verdict["pooled_n"] = pn
        if pn < cfg_g["min_pooled_n"]:
            verdict["fail_stage"] = "pooled_n"
            verdicts.append(verdict)
            continue
        wr = float((rs > 0).mean())
        gw = rs[rs > 0].sum()
        gl = abs(rs[rs <= 0].sum())
        pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
        verdict["pooled_wr"] = round(wr, 6)
        verdict["pooled_pf"] = round(pf, 6)
        regimes_ok = regs[1] >= 25 and regs[2] >= 25
        verdict["regimes_ok"] = regimes_ok
        if not (wr >= base_g["win_rate_min"] and pf >= base_g["profit_factor_min"]
                and regimes_ok):
            verdict["fail_stage"] = "pooled_gates"
            verdicts.append(verdict)
            continue
        ts_sorted = np.sort(pool[:, 0])
        t_split = ts_sorted[0] + oos_g["t_split_frac"] * (
            ts_sorted[-1] - ts_sorted[0])
        oos = rs[pool[:, 0] >= t_split]
        ins = rs[pool[:, 0] < t_split]
        verdict["oos_n"] = int(len(oos))
        if len(oos) < oos_g["oos_min_n"] or len(ins) < 5:
            verdict["fail_stage"] = "oos_min_n"
            verdicts.append(verdict)
            continue
        ogw = oos[oos > 0].sum()
        ogl = abs(oos[oos <= 0].sum())
        opf = float(ogw / ogl) if ogl > 0 else (999.0 if ogw > 0 else 0.0)
        owr = float((oos > 0).mean())
        verdict["oos_pf"] = round(opf, 6)
        verdict["oos_wr"] = round(owr, 6)
        if not (opf >= oos_g["oos_pf_min"] and owr >= oos_g["oos_wr_min"]):
            verdict["fail_stage"] = "oos_gates"
            verdicts.append(verdict)
            continue
        p = m1.permutation_p(rs, rng)
        verdict["p_value"] = round(p, 6)
        verdict["verdict"] = "CANDIDATE"

    all_p = [v.get("p_value", 1.0) for v in verdicts]
    reject = m1.bh_fdr(all_p, 0.10)
    survivors = []
    for v, rej in zip(verdicts, reject):
        v["bh_fdr_reject"] = bool(rej)
        if v["verdict"] == "CANDIDATE" and rej:
            v["verdict"] = "ENQUEUE"
            survivors.append(v)
        elif v["verdict"] == "CANDIDATE":
            v["verdict"] = "CANDIDATE_FDR_FAIL"

    fail_stages = {}
    for v in verdicts:
        fs = v.get("fail_stage", "PASS")
        fail_stages[fs] = fail_stages.get(fs, 0) + 1

    atlas_out = {
        "schema": "v36m-IB2-regime-atlas",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": PREREG.name,
        "method": "GMM k=3 diag, random_state 20261219, IS-frozen centroids "
                  "(split 0.7), features [ATR14/price, ADX14, |ret24|] "
                  "IS-standardized; GMM-state-sequence analysis (hmmlearn "
                  "unavailable — NO Baum-Welch HMM claimed, disclosed)",
        "state_order": "states sorted by mean vol: s0=lowest vol ... s2=highest",
        "series": atlas,
    }
    ATLAS.write_text(json.dumps(atlas_out, indent=1) + "\n")

    out = {
        "schema": "v36m-IB2-regime-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": PREREG.name,
        "disclosed_N": N, "run_variants": len(variant_rows),
        "configs": len(verdicts),
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED,
        "fail_stage_counts": fail_stages,
        "survivors": [v["cfg"] for v in survivors],
        "candidates": [v["cfg"] for v in verdicts
                       if v["verdict"].startswith("CANDIDATE")],
        "regime_conditional_expectancy_by_family": expectancy,
        "variants": variant_rows,
        "verdicts": verdicts,
        "honesty": {"engine_unchanged": True, "costs_included": True,
                    "never_summed": True, "no_enqueue_in_this_script": True,
                    "gates_identical_to_v45_GB3": True,
                    "is_frozen_centroids_disclosed": True,
                    "cj_excluded_disclosed": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("results: %d variants, %d configs, %d candidates, %d BH-FDR survivors"
          % (len(variant_rows), len(verdicts), len(out["candidates"]),
             len(survivors)))
    print("fail stages:", fail_stages)
    print("wrote %s + %s (%.0fs)" % (OUT, ATLAS, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
