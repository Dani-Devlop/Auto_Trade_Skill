#!/usr/bin/env python3
"""PHASE 3K (v31) IA1 — DEEP REGIME ATLAS v2 RUN (prereg 7a1a1df committed BEFORE run, R13).

Extends v383j IC1 VERBATIM (DiagGMM k=3 diag EM, features [vol, adx14, |ret24|],
IS-frozen 70/30 ts-split, vol-ordered states, state gate replaces IB1 vol-gate,
entry-side only R15, G1-G5 identical, BH-FDR q=0.10, seed 20261219).

NEW v2 (all pre-declared in the prereg):
  1. HMM leg: hmmlearn 0.3.3 GaussianHMM (diag, min_covar=1e-6, n_iter=100,
     tol=1e-4, random_state=20261219), IS-frozen, Viterbi decode, dwell+transition
     mandatory. GMM and HMM both reported, neither privileged.
  2. Universe: FULL pre-declared 110-series 2024-25 store (m15/m30/h1/h4/d1;
     m1/m5 exclusion pre-declared; crypto not in engine stores — IA2 covers crypto).
  3. Expectancy: ALL rows-store families (v36m+v383j npz), BOTH models, DESCRIPTIVE.
     DC '<'-token parse defect of IC1 fixed (strip trailing '<'; unjoined counts
     REPORTED, no silent drops).
  4. Regime-gated grid N=24 = 2 models x 2 CRCFG configs x 2 base-pass symbols
     (XAUUSD, XAGUSD) x 3 states. F-3 verdict-completeness assert 24/24.
  5. Parallel per-series fits via v313k_engine.parallel_map (3K IA5; deterministic).
NO enqueue inside this script (prereg enqueue_rule: Track Y/Z staging is a
SEPARATE decision/commit; zero survivors => honest zero regime-v2 documented).
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
import warnings

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v383j_mine_ib1 as m1  # noqa: E402  (reg_of / permutation_p / bh_fdr)
import v383j_regime_ic1 as ic1  # noqa: E402  (DiagGMM class + features VERBATIM)
import v313k_engine as en  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v313k_regime_prereg_ia1.json"
ATLAS_OUT = ROOT / "data" / "battery" / "v313k_ia1_atlas.json"
OUT = ROOT / "data" / "battery" / "v313k_ia1_results.json"
STATES_OUT = ROOT / "data" / "battery" / "v313k_ia1_states.npz"
SEED = 20261219
K = 3
SPLIT_FRAC = 0.7

warnings.filterwarnings("ignore")  # hmmlearn ConvergenceWarning (disclosed)


def hmm_series(sym: str, tf: str, s: dict, ind: dict):
    """IS-frozen hmmlearn GaussianHMM -> full state sequence (no lookahead)."""
    from hmmlearn.hmm import GaussianHMM
    F, ok = ic1.features(s, ind)
    ts = s["ts"]
    t_split = ts[0] + SPLIT_FRAC * (ts[-1] - ts[0])
    is_m = ok & (ts < t_split)
    Fis = F[is_m]
    mu, sd = Fis.mean(axis=0), Fis.std(axis=0)
    sd[sd < 1e-12] = 1.0
    Z = (F - mu) / sd
    h = GaussianHMM(n_components=K, covariance_type="diag", min_covar=1e-6,
                    n_iter=100, tol=1e-4, random_state=SEED)
    h.fit(Z[is_m])
    st = np.full(s["n"], -1, dtype=np.int64)
    st[ok] = h.predict(Z[ok])
    order = np.argsort([Z[is_m][st[is_m] == k, 0].mean() for k in range(K)])
    remap = {int(old): int(new) for new, old in enumerate(order)}
    st = np.array([remap.get(int(x), -1) if x >= 0 else -1 for x in st],
                  dtype=np.int64)
    trans = np.round(np.asarray(h.transmat_), 6).tolist()
    return st, trans, float(t_split)


def gmm_states(sym: str, tf: str, s: dict, ind: dict):
    """IC1 state_series VERBATIM (IS-frozen DiagGMM centroids, full sequence)."""
    F, ok = ic1.features(s, ind)
    ts = s["ts"]
    t_split = ts[0] + SPLIT_FRAC * (ts[-1] - ts[0])
    is_m = ok & (ts < t_split)
    Fis = F[is_m]
    mu, sd = Fis.mean(axis=0), Fis.std(axis=0)
    sd[sd < 1e-12] = 1.0
    Z = (F - mu) / sd
    gmm = ic1.DiagGMM(k=K, reg_covar=1e-6, max_iter=100, tol=1e-4,
                      seed=SEED).fit(Z[is_m])
    st = np.full(s["n"], -1, dtype=np.int64)
    st[ok] = gmm.predict(Z[ok])
    order = np.argsort([Z[is_m][st[is_m] == k, 0].mean() for k in range(K)])
    remap = {int(old): int(new) for new, old in enumerate(order)}
    st = np.array([remap.get(int(x), -1) if x >= 0 else -1 for x in st],
                  dtype=np.int64)
    return st, float(t_split)


def dwell_trans(seq: np.ndarray) -> tuple[list, list, dict]:
    trans = np.zeros((K, K), dtype=np.int64)
    for a, b in zip(seq[:-1], seq[1:]):
        trans[a, b] += 1
    dwell = {k: [] for k in range(K)}
    cur, cnt = None, 0
    for x in seq:
        x = int(x)
        if x == cur:
            cnt += 1
        else:
            if cur is not None:
                dwell[cur].append(cnt)
            cur, cnt = x, 1
    if cur is not None:
        dwell[cur].append(cnt)
    tp = (trans / np.maximum(trans.sum(axis=1, keepdims=True), 1)).round(6).tolist()
    ds = {str(k): {"n_runs": len(v),
                   "mean": round(float(np.mean(v)), 2) if v else 0,
                   "median": float(np.median(v)) if v else 0,
                   "max": int(max(v)) if v else 0}
          for k, v in dwell.items()}
    return trans.tolist(), tp, ds


def atlas_task(args):
    """One (sym, tf): features + GMM + HMM state sequences + both atlases."""
    sym, tf = args
    s = vb.load_series(sym, tf)
    if s is None:
        return {"key": "%s_%s" % (sym, tf), "error": "no_data"}
    ind = vb.indicators(s)
    stg, t_split = gmm_states(sym, tf, s, ind)
    sth, hmm_trans, _ = hmm_series(sym, tf, s, ind)
    F, ok = ic1.features(s, ind)
    out = {"key": "%s_%s" % (sym, tf), "symbol": sym, "tf": tf, "k": K,
           "split_frac": SPLIT_FRAC, "n_bars": int(s["n"]),
           "n_feature_ok": int(ok.sum())}
    for tag, st, extra in (("gmm", stg, None), ("hmm", sth, hmm_trans)):
        valid = st >= 0
        seq = st[valid]
        shares = {k: round(float((st == k).mean()), 6) for k in range(K)}
        fmeans = {}
        for k in range(K):
            m = (st == k) & ok
            fmeans[k] = [round(float(x), 8) for x in F[m].mean(axis=0)] \
                if m.sum() else None
        tc, tp, ds = dwell_trans(seq)
        d = {"state_shares": shares,
             "state_feature_means_[vol,adx,|ret24|]": fmeans,
             "transition_counts": tc,
             "transition_probs_rownorm": tp,
             "dwell_stats": ds}
        if extra is not None:
            d["transition_probs_hmmlearn"] = extra
        out[tag] = d
    return {"key": out["key"], "atlas": out,
            "st_gmm": stg.astype(np.int8), "st_hmm": sth.astype(np.int8),
            "ts": s["ts"]}


def norm_tok(x: str) -> str:
    return x[:-1] if x.endswith("<") else x


def parse_meta(vid: str):
    """IC1 parse_variant_meta + v2 '<' normalization (DC/CJ defect fix, disclosed).

    CJ and DC are BOTH cross-asset lead-lag families with ids
    '<fam>-<target>-<lead>-k<k>' (target token carries the trailing '<'); the
    generic fam-tf-sym parse misroutes them (CJ 6,930 rows unjoined on first
    run — disclosed, then fixed before results were committed).
    """
    parts = vid.split("-")
    fam = parts[0]
    if fam in ("DC", "CJ"):
        tgt = norm_tok(parts[1].split("<-")[0])
        return fam, "h1", tgt
    return fam, norm_tok(parts[1]), norm_tok(parts[2])


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    # gates must be BYTE-identical to the v383j prereg (no bar movement R10)
    g383j = json.loads((ROOT / "docs" / "preregistration" /
                        "v383j_regime_prereg_ic1.json").read_text())
    assert prereg["gates"] == g383j["gates"], "GATE DRIFT vs v383j prereg"
    ce = vb.CostEngine()

    # ---- 1. atlas: FULL pre-declared universe (parallel, deterministic) -----
    universe = prereg["universe_frozen"]["series"]
    pairs = [tuple(x.split("_")) for x in universe]
    results = en.parallel_map(atlas_task, pairs, workers=2)
    atlas = {}
    states = {}
    errors = []
    for r in results:
        if "error" in r:
            errors.append(r["key"])
            continue
        atlas[r["atlas"]["key"]] = r["atlas"]
        states[r["atlas"]["key"]] = (r["st_gmm"], r["st_hmm"], r["ts"])
    print("atlas: %d/%d series (errors: %s)" % (len(atlas), len(pairs), errors))

    # ---- 2. expectancy: ALL rows-store families, BOTH models, DESCRIPTIVE ---
    tbl = {}
    unjoined = {}
    total_rows = 0
    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        z = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = z["ids"], z["ts"], z["net_r"]
        total_rows += len(ids)
        for i in range(len(ids)):
            fam, tf, sym = parse_meta(str(ids[i]))
            key = "%s_%s" % (sym, tf)
            if key not in states:
                unjoined[fam] = unjoined.get(fam, 0) + 1
                continue
            stg, sth, s_ts = states[key]
            j = int(np.searchsorted(s_ts, ts_[i], side="right")) - 1
            g = int(stg[j]) if j >= 0 else -1
            h = int(sth[j]) if j >= 0 else -1
            d = tbl.setdefault(fam, {})
            for tag, stv in (("gmm", g), ("hmm", h)):
                d2 = d.setdefault("%s_s%d" % (tag, stv), [0, 0.0])
                d2[0] += 1
                d2[1] += float(rs_[i])
    expectancy = {}
    for fam, d in sorted(tbl.items()):
        expectancy[fam] = {
            st: {"n": n, "expectancy_R": round(e / n, 6) if n else None}
            for st, (n, e) in sorted(d.items())}
    joined_rows = total_rows - sum(unjoined.values())
    print("expectancy: %d/%d rows joined (%s unjoined)" %
          (joined_rows, total_rows, unjoined))

    # ---- 3. regime-gated variants N=24 (both models) ------------------------
    spec = prereg["regime_aware_variants"]
    variants = []
    for model in ("hmm", "gmm"):
        for cfg_def in spec["base_configs"]:
            scen = m1.reg_of(cfg_def["base_family_long"], cfg_def["override"])
            cfg_tag = "hc126" if cfg_def["override"] else "base"
            for sym in spec["symbols"]:
                for tf in spec["tfs"]:
                    for stt in spec["states"]:
                        variants.append({
                            "id": "RG2-%s-%s-%s-%s-long-s%d" %
                                  (model.upper(), cfg_tag, tf, sym, stt),
                            "cfg": "RG2CFG-%s-%s-%s-%s-long-s%d" %
                                   (model.upper(), cfg_tag, tf, sym, stt),
                            "model": model, "fam": "RG2CR_%s_state_gated" % model,
                            "scen": scen, "sym": sym, "tf": tf, "state": stt})
    N = prereg["disclosure"]["N_total_regime_gated_variants"]
    assert len(variants) == N, "regime grid drifted: %d != %d" % (len(variants), N)
    print("regime grid: %d variants (prereg N=%d) OK" % (len(variants), N))

    def run_state_gated(vid, scen, sym, tf, s, ind, ce_, state_arr, stt):
        """IC1 run_state_gated VERBATIM (entry-side state mask, R15)."""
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
        dirr = vb.apply_masks(s, sc, sig, ind, ce_, None)
        dirr = np.where(state_arr == stt, dirr, 0)
        mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
        trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                                sig.get("flags", {}), sc["exit_family"], ind, mm)
        trades = vb.gate_filter(ce_, sc, trades)
        rows = []
        adx = ind["adx14"]
        for t in trades:
            ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, \
                hour_in, ts_out, skipped, _ = t
            c = ce_.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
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
    rows_by_id: dict = {}
    for v in variants:
        key = "%s_%s" % (v["sym"], v["tf"])
        if key not in states:
            runs[v["id"]] = {"error": "no_data"}
            rows_by_id[v["id"]] = []
            continue
        stg, sth, ts_ = states[key]
        s = vb.load_series(v["sym"], v["tf"])
        ind = vb.indicators(s)
        st = sth.astype(np.int64) if v["model"] == "hmm" else stg.astype(np.int64)
        r = run_state_gated(v["id"], v["scen"], v["sym"], v["tf"],
                            s, ind, ce, st, v["state"])
        rows_by_id[v["id"]] = r.get("_rows") or []
        r.pop("_rows", None)  # F-3: rows must not leak into committed JSON
        runs[v["id"]] = r

    # ---- 4. gates (verbatim v383j ladder) -----------------------------------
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
               "model": v["model"], "symbol": v["sym"], "tf": v["tf"],
               "state": v["state"]}
        if "error" in r:
            rec["error"] = r["error"]
        else:
            rec.update({k: r.get(k) for k in ("n", "win_rate", "profit_factor",
                                              "expectancy_R", "max_dd_pct",
                                              "reg_counts")})
            cfg_syms.setdefault(v["cfg"], {})[v["sym"]] = rec
            rows = rows_by_id.get(v["id"]) or []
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
        verdict = {"cfg": cfg_id, "fam": v0["fam"], "model": v0["model"],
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
        verdicts.append(verdict)

    # F-3 completeness assert: 24/24 verdicts, no silent drops
    err_recs = [r for r in variant_rows if "error" in r]
    print("variant_rows:", len(variant_rows), "errors:", len(err_recs),
          err_recs[:4])
    assert len(verdicts) == len(cfg_syms) == N, \
        "verdict completeness FAIL: %d != %d" % (len(verdicts), N)
    all_p = [v.get("p_value", 1.0) for v in verdicts]
    reject = m1.bh_fdr(all_p, prereg["bh_fdr_q"])
    survivors = []
    for v, rej in zip(verdicts, reject):
        v["bh_fdr_reject"] = bool(rej)
        if v["verdict"] == "CANDIDATE" and rej:
            v["verdict"] = "ENQUEUE"
            survivors.append(v)

    fail_counts: dict = {}
    for v in verdicts:
        if v["verdict"] == "FAIL":
            fs = v.get("fail_stage", "unknown")
            fail_counts[fs] = fail_counts.get(fs, 0) + 1

    out = {
        "schema": "v313k-IA1-regime-atlas-v2",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v313k_regime_prereg_ia1.json",
        "prereg_commit": "7a1a1df",
        "method": prereg["methodology_lineage"][:200] + "... (see prereg)",
        "hmm_implementation": "hmmlearn 0.3.3 GaussianHMM diag min_covar=1e-6 "
                              "n_iter=100 tol=1e-4 random_state=20261219 "
                              "(pip-installed this cycle, disclosed)",
        "atlas_series": len(atlas),
        "atlas_errors": errors,
        "disclosed_N": N,
        "run_variants": len(variant_rows),
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED,
        "n_shuffles": prereg["n_shuffles"],
        "bh_fdr_q": prereg["bh_fdr_q"],
        "expectancy_rows_total": total_rows,
        "expectancy_rows_joined": joined_rows,
        "expectancy_rows_unjoined_by_family": unjoined,
        "regime_conditional_expectancy_by_family": expectancy,
        "variants": variant_rows,
        "verdicts": verdicts,
        "fail_stage_counts": fail_counts,
        "survivors": survivors,
        "honesty": {
            "engine_unchanged": True,
            "costs_included": True,
            "never_summed": True,
            "no_enqueue_in_this_script": True,
            "gates_identical_to_v383j": True,
            "state_gate_entry_side_only_r15": True,
            "dc_join_fix_disclosed": True,
            "descriptive_expectancy_no_gating": True,
        },
    }
    OUT.write_text(json.dumps(out, indent=1))
    ATLAS_OUT.write_text(json.dumps({
        "schema": "v313k-IA1-regime-atlas-v2",
        "generated_utc": out["generated_utc"],
        "prereg": out["prereg"],
        "method_state_order": "states sorted by IS mean vol: s0=lowest vol ... s2=highest",
        "series": atlas}, indent=1))
    np.savez_compressed(STATES_OUT,
                        **{k + "_gmm": v[0] for k, v in states.items()},
                        **{k + "_hmm": v[1] for k, v in states.items()},
                        **{k + "_ts": v[2] for k, v in states.items()})
    print("survivors:", len(survivors), "| fail stages:", fail_counts)
    print("wrote %s + %s + %s (%.0fs)" % (OUT, ATLAS_OUT, STATES_OUT,
                                          time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
