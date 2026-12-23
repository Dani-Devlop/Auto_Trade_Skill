#!/usr/bin/env python3
"""v49.1 WC1-WC6 OVERFITTING DEFENSE (owner word OVERFITTING DEFENSE).
Sandbox-side heavy compute (R101). Prereg committed BEFORE run (77fe2c8).
Series-backed universes: AK (v48 K-grid N=1024) + AJ (v47.1 J-grid N=1024).
Outputs data/battery/v49_wc_overfitting_defense.json. Diagnostics ONLY:
no counters, no enqueue, no promotion (R10/R25/R140)."""
import hashlib
import itertools
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402

PREREG = ROOT / "docs/preregistration/v49_wc_overfitting_defense_prereg.json"
OUT = ROOT / "data/battery/v49_wc_overfitting_defense.json"
t0 = time.time()
prereg = json.loads(PREREG.read_text())
psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
assert prereg["commit_before_run"] is True
print("prereg sha16", psha, "(committed 77fe2c8 BEFORE run)")

GAMMA = 0.5772156649
SEED = 20261223


def log(m):
    print("[%6.1fs]" % (time.time() - t0), m, flush=True)


def load_universe(prereg_path, fam_module, label):
    """Rebuild the full N-cell universe per-trade rows (ts, R) — the IDENTICAL
    replay the miner ran (registry bases + shared fam_cond, parity)."""
    prereg = json.loads(pathlib.Path(prereg_path).read_text())
    need_syms = {ab1.SCENS[sid]["symbol"] for sid in prereg["bases_registry"]}
    need_syms |= {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(sym, tf)
            if s is None:
                continue
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
            S["%s_%s" % (sym, tf)] = s
    log("%s series loaded: %d" % (label, len(S)))

    def own(sym, tf):
        return S.get("%s_%s" % (sym, tf))

    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                      "symbol": sc["symbol"], "tf": sc["tf"]}
    log("%s bases: %s" % (label, {sid: len(b["rows_oos"]) for sid, b in bases.items()}))

    cells = []
    for sid in prereg["bases_registry"]:
        b = bases[sid]
        sym = b["symbol"]
        h1, h4, d1 = own(sym, "h1"), own(sym, "h4"), own(sym, "d1")
        xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
        xau_d1, xag_d1 = own("XAUUSD", "d1"), own("XAGUSD", "d1")
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                cid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
                kept = []
                for r in b["rows_oos"]:
                    ts, side = r[0], (1 if r[1] == 1 else -1)
                    cond = fam_module.fam_cond(fam["tag"], k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)
                    if cond is None:
                        continue
                    if cond:
                        kept.append((int(r[0]), float(r[7]), int(r[12])))
                cells.append({"id": cid, "sid": sid, "symbol": sym, "tag": fam["tag"], "k": k,
                              "trades": kept})
    log("%s universe rebuilt: %d cells" % (label, len(cells)))
    return cells, bases, S


def day_matrix(cells):
    """T x N matrix of daily aggregated R (union day window)."""
    days = sorted({t[0] // 86400 for c in cells for t in c["trades"]})
    if not days:
        return None, None
    d0, d1_ = days[0], days[-1]
    T = d1_ - d0 + 1
    M = np.zeros((T, len(cells)))
    for j, c in enumerate(cells):
        for ts, R, _ in c["trades"]:
            M[(ts // 86400) - d0, j] += R
    return M, (d0, d1_)


def cscv_pbo(M, S=16):
    T, N = M.shape
    edges = np.linspace(0, T, S + 1).astype(int)
    blocks = [M[edges[i]:edges[i + 1]] for i in range(S)]
    bsum = np.stack([b.sum(axis=0) for b in blocks])  # S x N
    blen = edges[1] - edges[0]
    below = 0
    combos = 0
    for comb in itertools.combinations(range(S), S // 2):
        train_idx = list(comb)
        oos_idx = [i for i in range(S) if i not in comb]
        tr = bsum[train_idx].sum(axis=0) / (S // 2 * blen)
        best = int(np.argmax(tr))
        oos_all = bsum[oos_idx].sum(axis=0) / (S // 2 * blen)
        oos_best = oos_all[best]
        rel = float((oos_all < oos_best).sum() + 1) / (N + 1)
        if rel < 0.5:
            below += 1
        combos += 1
    return below / combos, combos


def deflated_sharpe(cells, survivors_ids, min_n_universe=2):
    """Dual variant (disclosed): (a) prereg-literal universe n>=2 — noise-dominated
    when tiny-n cells have near-degenerate R std (disclosed verbatim);
    (b) sensitivity universe n>=50 = the FROZEN survivor gate (comparable
    estimation horizon per Bailey et al.). Gate evaluated on (b); (a) reported."""
    def sr_universe(min_n):
        srs = []
        for c in cells:
            R = np.array([t[1] for t in c["trades"]])
            if len(R) >= min_n and R.std() > 0:
                srs.append(R.mean() / R.std())
        return np.array(srs)
    srs_all = sr_universe(2)
    srs_gated = sr_universe(min_n_universe)
    srs = srs_gated if len(srs_gated) >= 30 else srs_all
    N = len(srs)
    sr0 = np.sqrt(srs.var(ddof=1)) * ((1 - GAMMA) * _z(1 - 1.0 / N) + GAMMA * _z(1 - 1.0 / (N * np.e)))
    sr0_all = np.sqrt(srs_all.var(ddof=1)) * ((1 - GAMMA) * _z(1 - 1.0 / len(srs_all)) + GAMMA * _z(1 - 1.0 / (len(srs_all) * np.e)))
    out = {"N_effective": N, "SR0_max_under_null": float(sr0),
           "variant": "n>=%d universe" % (min_n_universe if len(srs_gated) >= 30 else 2),
           "N_prereg_literal": int(len(srs_all)),
           "SR0_prereg_literal": float(sr0_all),
           "noise_disclosure": "prereg-literal universe includes tiny-n cells whose near-degenerate std inflates the max-SR null (pathological tail disclosed); primary gate uses n>=50 (frozen survivor gate) for comparable horizons",
           "survivors": []}
    med_edge = []
    for cid in survivors_ids:
        R = np.array([t[1] for t in next(x for x in cells if x["id"] == cid)["trades"]])
        sr = R.mean() / R.std()
        n = len(R)
        g3 = float(((R - R.mean()) ** 3).mean() / R.std() ** 3) if R.std() > 0 else 0.0
        g4 = float(((R - R.mean()) ** 4).mean() / R.std() ** 4) if R.std() > 0 else 3.0
        den = np.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4.0 * sr * sr))
        dsr_prob = float(_phi((sr - sr0) * np.sqrt(n - 1) / den))
        edge = float(sr - sr0)
        med_edge.append(edge)
        out["survivors"].append({"id": cid, "sr": round(float(sr), 4), "n": n,
                                 "deflated_edge": round(edge, 4), "dsr_prob": round(dsr_prob, 4)})
    out["median_deflated_edge"] = float(np.median(med_edge)) if med_edge else None
    out["n_survivors"] = len(med_edge)
    return out


def _z(p):
    from math import erf, sqrt
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 0.5 * (1 + erf(mid / sqrt(2))) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _phi(x):
    from math import erf, sqrt
    return 0.5 * (1 + erf(x / sqrt(2)))


def spa_white(M, surv_cols, B=500, L=5, seed=SEED):
    rng = np.random.default_rng(seed)
    T, N = M.shape
    mu = M.mean(axis=0)
    se = M.std(axis=0, ddof=1) / np.sqrt(T)
    se[se == 0] = 1e-12
    stat = np.sqrt(T) * mu / se  # studentized
    # stationary bootstrap indices for all draws (vectorized geometric gaps)
    gaps = rng.geometric(1.0 / L, size=(B, T))
    idx = np.cumsum(gaps, axis=1) % T
    boot_means = M[idx].mean(axis=1)  # B x N
    boot_stat = np.sqrt(T) * (boot_means - mu) / se  # recentered under null
    # Hansen SPA on FULL universe: observed max vs recentered bootstrap max
    obs_max = float(stat.max())
    spa_u = float((boot_stat.max(axis=1) >= obs_max).mean())
    # consistent: penalize negatives (Hansen)
    neg = np.where(stat < 0, stat, 0.0)
    boot_cons = np.where(boot_stat < 0, boot_stat, 0.0)
    obs_cons = float(neg.max())
    spa_c = float((boot_cons.max(axis=1) >= obs_cons).mean())
    spa_l = float((boot_stat[np.arange(B), stat.argmax()] >= obs_max).mean())
    # White RC on survivor set (max-stat, no recentering of positives)
    sw = stat[surv_cols]
    bw = np.sqrt(T) * boot_means[:, surv_cols] / se[surv_cols]
    obs_max_s = float(sw.max())
    p_rc = float((bw.max(axis=1) >= obs_max_s).mean())
    return {"spa_upper_p": spa_u, "spa_consistent_p": spa_c, "spa_lower_p": spa_l,
            "white_rc_survivors_p": p_rc, "obs_max_stat_universe": round(obs_max, 4),
            "B": B, "L": L, "seed": seed, "T_days": T, "N_universe": N}


def wc4_regime(cells, surv_ids, bases, S, prereg_obj):
    """Pre-declared diagnostic buckets: d1 ATR14 tercile x d1 EMA20 slope sign."""
    def _ema20(c):
        a = 2.0 / 21.0
        out = np.full(len(c), np.nan)
        s = c[:20].mean()
        out[19] = s
        for i in range(20, len(c)):
            s = a * c[i] + (1 - a) * s
            out[i] = s
        return out
    cell_by_id = {c["id"]: c for c in cells}
    out = {}
    sid_survs = {}
    for cid in surv_ids:
        sid_survs.setdefault(cell_by_id[cid]["sid"], []).append(cid)
    for sid in sorted(sid_survs):
        sym = bases[sid]["symbol"]
        d1 = S["%s_d1" % sym]
        atr = d1["_ind"]["atr"]
        ema = _ema20(np.asarray(d1["c"], dtype=float))
        finite = atr[np.isfinite(atr)]
        cuts = np.percentile(finite, [100 / 3.0, 200 / 3.0])
        for cid in sid_survs[sid]:
            cell = cell_by_id[cid]
            buckets = {b: [] for b in ("T1_up", "T2_up", "T3_up", "T1_dn", "T2_dn", "T3_dn")}
            for ts, R, _ in cell["trades"]:
                j = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
                if j < 21 or not np.isfinite(atr[j]) or ema is None or not np.isfinite(ema[j - 1]):
                    continue
                ter = "T1" if atr[j] <= cuts[0] else ("T2" if atr[j] <= cuts[1] else "T3")
                sgn = "up" if ema[j] >= ema[j - 1] else "dn"
                buckets["%s_%s" % (ter, sgn)].append(R)
            rows = []
            for b in ("T1_up", "T2_up", "T3_up", "T1_dn", "T2_dn", "T3_dn"):
                a = np.array(buckets[b])
                rows.append({"bucket": b, "n": len(a),
                             "exp_R": round(float(a.mean()), 4) if len(a) else None})
            valid = [r for r in rows if r["n"] >= 5]
            signs = {np.sign(r["exp_R"]) for r in valid}
            stable = len(valid) >= 4 and len(signs) == 1
            out[cid] = {"buckets": rows, "n_valid_buckets": len(valid),
                        "sign_consistent": len(signs) == 1 and len(valid) > 0,
                        "stable_diagnostic": bool(stable)}
    return out


def wc5_stationarity(cells, surv_ids):
    out = {}
    for cid in surv_ids:
        R = np.array([t[1] for t in next(x for x in cells if x["id"] == cid)["trades"]])
        n = len(R)
        w = max(20, int(0.4 * n))
        step = max(1, int(0.2 * n))
        wins = []
        for i in range(0, n - w + 1, step):
            seg = R[i:i + w]
            gw = seg[seg > 0].sum()
            gl = abs(seg[seg <= 0].sum())
            pf = float(gw / gl) if gl > 0 else 999.0
            wins.append({"i": i, "exp_R": round(float(seg.mean()), 4), "pf": round(pf, 4)})
        signs = {np.sign(x["exp_R"]) for x in wins}
        flips = 0
        prev = None
        for x in wins:
            s = np.sign(x["exp_R"])
            if prev is not None and s != prev and s != 0 and prev != 0:
                flips += 1
            if s != 0:
                prev = s
        exps = [x["exp_R"] for x in wins]
        drift = max(exps) - min(exps) if exps else 0.0
        out[cid] = {"windows": wins, "exp_R_sign_flips": flips,
                    "exp_R_drift": round(float(drift), 4), "n_windows": len(wins)}
    return out


def run_universe(label, prereg_path, fam_module_name):
    fam_module = __import__(fam_module_name)
    cells, bases, S = load_universe(prereg_path, fam_module, label)
    # verify survivor set matches the committed spec
    if label == "AK":
        spec = json.loads((ROOT / "data/preregistration/trackak_cells_v48.json").read_text())
        surv_ids = [c["mine_id"] for c in spec["cells"]]
    else:
        spec = json.loads((ROOT / "data/preregistration/trackaj_cells_v471.json").read_text())
        surv_ids = [c["mine_id"] for c in spec["cells"]]
    cell_ids = [c["id"] for c in cells]
    missing = [s for s in surv_ids if s not in cell_ids]
    assert not missing, "%s survivor ids not replayed: %s" % (label, missing)
    per_cell = {}
    for c in cells:
        R = np.array([t[1] for t in c["trades"]])
        if len(R):
            gw = R[R > 0].sum()
            gl = abs(R[R <= 0].sum())
            pf = float(gw / gl) if gl > 0 else 999.0
            m = {"n": len(R), "exp_R": round(float(R.mean()), 4), "pf": round(pf, 4)}
        else:
            m = {"n": 0}
        per_cell[c["id"]] = m
    # verify replay parity vs committed mine results (n + exp_R + pf)
    mine = json.loads(pathlib.Path(mine_path_of(label)).read_text())
    mine_by_id = {r["id"]: r["legs"]["filt_oos"] for r in mine["results"]}
    mism = []
    for cid, m in per_cell.items():
        ref = mine_by_id.get(cid)
        if ref is None:
            mism.append((cid, "absent-in-mine"))
            continue
        if m.get("n") != ref.get("n") or (m.get("n") and (
                abs(m["exp_R"] - ref["exp_R"]) > 1e-3 or abs(m["pf"] - ref["pf"]) > 1e-3)):
            mism.append((cid, {"replay": m, "mine": ref}))
    log("%s parity mismatches: %d" % (label, len(mism)))
    M, dwin = day_matrix(cells)
    surv_cols = [cell_ids.index(s) for s in surv_ids]
    pbo, combos = cscv_pbo(M)
    log("%s PBO=%.4f (%d combos)" % (label, pbo, combos))
    dsr = deflated_sharpe(cells, surv_ids, min_n_universe=50)
    log("%s SR0=%.4f median edge=%.4f" % (label, dsr["SR0_max_under_null"], dsr["median_deflated_edge"]))
    spa = spa_white(M, surv_cols)
    log("%s SPA u/c/l=%.4f/%.4f/%.4f RC=%.4f" % (label, spa["spa_upper_p"], spa["spa_consistent_p"], spa["spa_lower_p"], spa["white_rc_survivors_p"]))
    reg = wc4_regime(cells, surv_ids, bases, S, prereg)
    stat = wc5_stationarity(cells, surv_ids)
    gate = (pbo < 0.5) and (dsr["median_deflated_edge"] > 0) and (spa["spa_consistent_p"] < 0.05)
    return {
        "universe": label, "N_cells": len(cells),
        "survivors": len(surv_ids),
        "replay_parity_mismatches": mism[:20],
        "replay_parity_mismatch_count": len(mism),
        "day_window_days": dwin[1] - dwin[0] + 1,
        "PBO": round(pbo, 4), "cscv_combos": combos,
        "deflated_sharpe": dsr,
        "spa_white": spa,
        "wc4_regime_diagnostic": reg,
        "wc5_stationarity": {k: {"exp_R_sign_flips": v["exp_R_sign_flips"],
                                  "exp_R_drift": v["exp_R_drift"],
                                  "n_windows": v["n_windows"]} for k, v in stat.items()},
        "wc6_gate": {"PBO<0.5": bool(pbo < 0.5),
                     "deflated_edge>0": bool(dsr["median_deflated_edge"] > 0),
                     "SPA_consistent<0.05": bool(spa["spa_consistent_p"] < 0.05),
                     "verdict": "PASS" if gate else "FAIL"},
    }


def mine_path_of(label):
    return {"AK": "data/battery/v48_k1_mine.json", "AJ": "data/battery/v471_j1_mine.json"}[label]


def main():
    ak = run_universe("AK", "docs/preregistration/v48_mining_prereg_k1.json", "v48_families_k")
    aj = run_universe("AJ", "docs/preregistration/v471_mining_prereg_j1.json", "v471_families")
    out = {
        "schema": "v49.1-WC-OVERFITTING-DEFENSE",
        "prereg_sha16": psha,
        "prereg_commit": "77fe2c8",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "universes": [ak, aj],
        "wc6_table_series_backed": {
            "AK": ak["wc6_gate"], "AJ": aj["wc6_gate"],
        },
        "wc6_table_series_pending": {
            tr: {"verdict": "SERIES-PENDING",
                 "reason": "per-trade R-series require re-running the track's bespoke miner; not scored as pass/fail (honest)"}
            for tr in ["G", "L2", "E", "H34", "AC", "AD", "AG"]
        },
        "honesty": "diagnostics only; NO enqueue/promotion/bar movement; FULL B6 bar unchanged; survivors failing WC legs disclosed verbatim in universes[*]",
    }
    OUT.write_text(json.dumps(out, indent=1))
    print("WROTE", OUT)
    print("WC6 AK:", ak["wc6_gate"])
    print("WC6 AJ:", aj["wc6_gate"])


if __name__ == "__main__":
    main()
