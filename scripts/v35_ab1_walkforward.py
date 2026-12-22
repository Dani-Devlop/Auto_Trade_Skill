#!/usr/bin/env python3
"""v35.1 (2Z.1) AB1 — WALK-FORWARD PARAMETER STABILITY per counted track.

MISSION (owner words: WALK-FORWARD): for each counted track (A/B/E/G/K/H34),
rolling-window optimization (train 60% / test 40%, roll forward by test length);
measure parameter stability across folds; fragile vs robust flag.
DIAGNOSTIC ONLY: no gate change, no promotion, no forward-count impact (R10/R24/R25).
Engine-exact: registry_v10 scenarios + v10 battery engine + CostEngine (v32/v34 path).
Forward counters NEVER touched; historical rows only; never summed with forward.

PRE-DECLARED FROZEN CHOICES (committed BEFORE evaluation, in this file + method doc):
  cells            : A=3 registry cells, B=10 registry cells (battery n>=30 filter),
                     E=5 registry cells, G=2 pinned meta cells, K=2 pinned meta cells,
                     H34=1 regime-allocation cell  => 24 cells total (N disclosed).
  window           : W=400 trades if cell rows>=800 else max(150, int(0.6*N));
                     test = 40% of W; step = test length; max 12 folds (anchored roll).
  rule-cell grid   : registered sibling presets of the SAME primitive + exit_family +
                     dir (p0/p1 as present in registry_v10 families); train objective
                     = mean net R (cost-incl) on train window, tie -> lower preset id.
  meta-cell refit  : logistic refit on fold-train (v34_z2.meta_design features),
                     theta grid (0.45, 0.50, 0.55, 0.60), pick by train expR.
  H34 grid         : keep_regs in {(1,), (0,2), (0,), (2,), (0,1,2)}, pick by train
                     expR with n>=15 per kept regime in train window.
  verdict per cell : robust   = choice_mode_freq>=0.6 AND test_edge_pos_frac>=0.6
                     fragile  = choice_mode_freq<=0.4 OR  test_edge_pos_frac<=0.3
                     mixed    = otherwise; 'insufficient' if folds<3 or N<150.
Output: data/battery/v35_ab1_walkforward.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]  # dynamic: sandbox==repo root, device==/root/ats (3P v42 PA4 fix)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z2_mine as mz  # noqa: E402

OUT = ROOT / "data" / "battery" / "v35_ab1_walkforward.json"
G_PARAMS = json.loads((ROOT / "data" / "battery" / "v32_trackG_model_params.json").read_text())
K_MINE = json.loads((ROOT / "data" / "battery" / "v34_z2_mining.json").read_text())
REG = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
FAMS = {f["family_id"]: f for f in REG["families"]}
SCENS = {s["id"]: s for s in REG["scenarios"]}

CELLS = {
    "A": ["V10-017850", "V10-017900", "V10-017853"],
    "B": ["V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
          "V10-022226", "V10-022227", "V10-026133", "V10-026134", "V10-026168"],
    "E": ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"],
    "G": ["TRACKG-001-ML-XAUUSD", "TRACKG-002-ML-XAGUSD"],
    "K": ["TRACKK-001-ML-SHORT-XAUUSD", "TRACKK-002-ML-XAUUSD"],
    "H34": ["TRACKH34-001-REGDIV-XAGUSD"],
}
META_DEF = {
    "TRACKG-001-ML-XAUUSD": ("XAUUSD", "pullback_ma__p1__be1r_t__long", 1, G_PARAMS["XAUUSD"]),
    "TRACKG-002-ML-XAGUSD": ("XAGUSD", "pullback_ma__p1__be1r_t__long", 1, G_PARAMS["XAGUSD"]),
    "TRACKK-001-ML-SHORT-XAUUSD": ("XAUUSD", "pullback_ma__p1__be1r_t__short", -1,
                                   K_MINE["trackK"]["trials"][0]["pinned"]),
    "TRACKK-002-ML-XAUUSD": ("XAUUSD", "pullback_ma__p0__be1r_t__long", 1,
                             [t for t in K_MINE["trackK"]["trials"] if t["id"] == "K3"][0]["pinned"]),
}
H34_DEF = {"TRACKH34-001-REGDIV-XAGUSD": ("XAGUSD", "divergence__p0__be1r_t__long")}
THETA_GRID = (0.45, 0.50, 0.55, 0.60)
H34_GRID = ((1,), (0, 2), (0,), (2,), (0, 1, 2))
W_BIG, W_MIN, TEST_FRAC, MAX_FOLDS = 400, 150, 0.40, 12

_cache = {"series": {}, "rows": {}}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def sibling_grid(fam_id):
    """Registered sibling presets: same primitive + exit_family + dir."""
    f = FAMS[fam_id]
    sibs = [fid for fid, g in FAMS.items()
            if g["primitive"] == f["primitive"] and g["exit_family"] == f["exit_family"]
            and g["dir"] == f["dir"]]
    return sorted(sibs)


def registry_rows(sid):
    """Engine-exact full-history rows for a registry scenario (IS+OOS, ts-sorted)."""
    if sid in _cache["rows"]:
        return _cache["rows"][sid]
    sreg = dict(SCENS[sid])
    fam = FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    s = vb.load_series_cached(sreg["symbol"], sreg["tf"], _cache["series"])
    if s is None:
        raise RuntimeError("series missing for %s" % sid)
    ind = vb.indicators(s)
    rows, dirr, sig, ind = vg.run_rows(s, sreg, vb.CostEngine(), ind)
    rows = sorted(rows, key=lambda r: r[0])
    _cache["rows"][sid] = rows
    return rows


def meta_frame(sym, fam_id, side):
    """Full-history base rows + meta features for one meta cell (v34_z2 arch)."""
    key = ("meta", sym, fam_id, side)
    if key in _cache["rows"]:
        return _cache["rows"][key]
    s = vb.load_series_cached(sym, "m15", _cache["series"])
    ind = vb.indicators(s)
    scen = vg.base_scen_for(fam_id, sym, "m15")
    rows, dirr, sig, ind = vg.run_rows(s, scen, vb.CostEngine(), ind)
    h1 = vb.load_series_cached(sym, "h1", _cache["series"])
    X, y, tsa, rows_sorted = mz.meta_design(rows, s, ind, side, h1)
    _cache["rows"][key] = (X, y, tsa, rows_sorted)
    return _cache["rows"][key]


def h34_rows(sym, fam_id):
    key = ("h34", sym, fam_id)
    if key in _cache["rows"]:
        return _cache["rows"][key]
    s = vb.load_series_cached(sym, "m15", _cache["series"])
    ind = vb.indicators(s)
    scen = vg.base_scen_for(fam_id, sym, "m15")
    rows, dirr, sig, ind = vg.run_rows(s, scen, vb.CostEngine(), ind)
    rows = sorted(rows, key=lambda r: r[0])
    _cache["rows"][key] = rows
    return rows


def slices_for(tss, n_total, w, test):
    """Anchored rolling windows: [start, start+w) trade indices."""
    out = []
    start = 0
    while start + w <= n_total and len(out) < MAX_FOLDS:
        out.append((start, start + w - test, start + w))
        start += test
    return out


def mrow(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def wf_rule_cell(track, sid):
    rows = registry_rows(sid)
    sreg = SCENS[sid]
    grid = sibling_grid(sreg["family_id"])
    # build every grid option once over full history (same engine, same masks)
    opts = {}
    for fid in grid:
        fam = FAMS[fid]
        s2 = dict(SCENS[sid]); s2["family_id"] = fid
        s2.update({"primitive": fam["primitive"], "params": fam["params"],
                   "exit_family": fam["exit_family"], "dir": fam["dir"],
                   "bias": fam["bias"], "klass": fam["klass"]})
        s = vb.load_series_cached(s2["symbol"], s2["tf"], _cache["series"])
        ind = vb.indicators(s)
        r2, _, _, _ = vg.run_rows(s, s2, vb.CostEngine(), ind)
        opts[fid] = sorted(r2, key=lambda r: r[0])
    N = len(rows)
    w = W_BIG if N >= 800 else max(W_MIN, int(0.6 * N))
    test = max(10, int(w * TEST_FRAC))
    folds_idx = slices_for(None, N, w, test)
    folds = []
    for (a, b, c) in folds_idx:
        ts_a, ts_c = rows[a][0], rows[c - 1][0]
        scored = []
        for fid, orows in opts.items():
            tr = [r for r in orows if ts_a <= r[0] <= rows[b - 1][0]]
            if len(tr) < 20:
                continue
            scored.append((float(np.mean([r[7] for r in tr])), fid, len(tr)))
        if not scored:
            folds.append({"fold": len(folds), "error": "no grid option with train n>=20"})
            continue
        scored.sort(key=lambda t: (-t[0], t[1]))
        best_expR, best_fid, best_trn = scored[0]
        te = [r for r in opts[best_fid] if ts_a <= r[0] <= ts_c and r[0] > rows[b - 1][0]]
        mt = mrow(te)
        folds.append({"fold": len(folds), "chosen": best_fid, "train_n": best_trn,
                      "train_expR": round(best_expR, 4), "test_n": mt.get("n", 0),
                      "test_expR": mt.get("exp_R"), "test_pf": mt.get("pf"),
                      "test_wr": mt.get("wr")})
    return finish_cell(track, sid, "rule", {"grid": grid}, folds, N, w, test, len(folds_idx))


def wf_meta_cell(track, cid):
    sym, fam_id, side, pinned = META_DEF[cid]
    X, y, tsa, rows_sorted = meta_frame(sym, fam_id, side)
    N = len(tsa)
    w = W_BIG if N >= 800 else max(W_MIN, int(0.6 * N))
    test = max(10, int(w * TEST_FRAC))
    folds_idx = slices_for(None, N, w, test)
    folds, weight_signs = [], []
    for (a, b, c) in folds_idx:
        Xtr, ytr = X[a:b], y[a:b]
        if len(ytr) < 40 or ytr.sum() < 8:
            folds.append({"fold": len(folds), "error": "train positives<8"})
            continue
        mu, sd = Xtr.mean(0), np.where(Xtr.std(0) > 1e-9, Xtr.std(0), 1.0)
        wt = vg.logistic_fit((Xtr - mu) / sd, ytr)
        weight_signs.append([int(np.sign(x)) for x in wt])
        pv_tr = 1 / (1 + np.exp(-np.clip(((X[a:b] - mu) / sd) @ wt, -30, 30)))
        scored = []
        for th in THETA_GRID:
            sel = [rows_sorted[i] for i in range(a, b) if pv_tr[i - a] >= th]
            if len(sel) < 15:
                continue
            scored.append((float(np.mean([r[7] for r in sel])), th, len(sel)))
        if not scored:
            folds.append({"fold": len(folds), "error": "no theta with train n>=15"})
            continue
        scored.sort(key=lambda t: (-t[0], t[1]))
        best_expR, best_th, best_trn = scored[0]
        pv_te = 1 / (1 + np.exp(-np.clip(((X[b:c] - mu) / sd) @ wt, -30, 30)))
        te = [rows_sorted[i] for i in range(b, c) if pv_te[i - b] >= best_th]
        mt = mrow(te)
        folds.append({"fold": len(folds), "chosen_theta": best_th, "train_n": best_trn,
                      "train_expR": round(best_expR, 4), "test_n": mt.get("n", 0),
                      "test_expR": mt.get("exp_R"), "test_pf": mt.get("pf"),
                      "test_wr": mt.get("wr")})
    return finish_cell(track, cid, "meta_refit",
                       {"theta_grid": list(THETA_GRID), "pinned_theta": pinned["theta"],
                        "weight_signs_folds": weight_signs[:12]},
                       folds, N, w, test, len(folds_idx))


def wf_h34_cell(track, cid):
    sym, fam_id = H34_DEF[cid]
    rows = h34_rows(sym, fam_id)
    N = len(rows)
    w = W_BIG if N >= 800 else max(W_MIN, int(0.6 * N))
    test = max(10, int(w * TEST_FRAC))
    folds_idx = slices_for(None, N, w, test)
    folds = []
    for (a, b, c) in folds_idx:
        tr = rows[a:b]
        scored = []
        for regs in H34_GRID:
            sel = [r for r in tr if r[12] in regs]
            if len(sel) < 15:
                continue
            scored.append((float(np.mean([r[7] for r in sel])), regs, len(sel)))
        if not scored:
            folds.append({"fold": len(folds), "error": "no regime subset with train n>=15"})
            continue
        scored.sort(key=lambda t: (-t[0], t[1]))
        best_expR, best_regs, best_trn = scored[0]
        te = [r for r in rows[b:c] if r[12] in best_regs]
        mt = mrow(te)
        folds.append({"fold": len(folds), "chosen_regs": list(best_regs), "train_n": best_trn,
                      "train_expR": round(best_expR, 4), "test_n": mt.get("n", 0),
                      "test_expR": mt.get("exp_R"), "test_pf": mt.get("pf"),
                      "test_wr": mt.get("wr")})
    return finish_cell(track, cid, "regime_alloc", {"grid_regs": [list(g) for g in H34_GRID]},
                       folds, N, w, test, len(folds_idx))


def finish_cell(track, cid, kind, gridinfo, folds, N, w, test, n_windows):
    ok_folds = [f for f in folds if "error" not in f]
    verdict = "insufficient"
    mode_freq = None
    edge_frac = None
    pf_med = None
    if len(ok_folds) >= 3:
        if kind == "rule":
            choices = [f["chosen"] for f in ok_folds]
        elif kind == "meta_refit":
            choices = [f["chosen_theta"] for f in ok_folds]
        else:
            choices = [tuple(f["chosen_regs"]) for f in ok_folds]
        mode_freq = max([choices.count(c) for c in set(choices)]) / len(choices)
        edges = [f["test_expR"] or 0.0 for f in ok_folds]
        edge_frac = float(np.mean([e > 0 for e in edges]))
        pfs = [f["test_pf"] or 0.0 for f in ok_folds]
        pf_med = float(np.median(pfs))
        if mode_freq >= 0.6 and edge_frac >= 0.6:
            verdict = "robust"
        elif mode_freq <= 0.4 or edge_frac <= 0.3:
            verdict = "fragile"
        else:
            verdict = "mixed"
    cell = {"track": track, "cell": cid, "kind": kind, "n_rows_full": N,
            "window_w": w, "test_len": test, "windows_possible": n_windows,
            "folds": folds, "folds_ok": len(ok_folds),
            "choice_mode_freq": round(mode_freq, 3) if mode_freq is not None else None,
            "test_edge_pos_frac": round(edge_frac, 3) if edge_frac is not None else None,
            "test_pf_median": round(pf_med, 3) if pf_med is not None else None,
            "verdict": verdict, **({"grid": gridinfo} if gridinfo else {})}
    log("%-4s %-26s kind=%-12s folds=%s verdict=%s mode=%s edge=%s" % (
        track, cid, kind, len(ok_folds), verdict, cell["choice_mode_freq"], cell["test_edge_pos_frac"]))
    return cell


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB1 walk-forward parameter stability (v35.1 2Z.1)",
           "frozen": {"W_big": W_BIG, "W_min": W_MIN, "test_frac": TEST_FRAC,
                      "max_folds": MAX_FOLDS, "theta_grid": list(THETA_GRID),
                      "h34_grid": [list(g) for g in H34_GRID],
                      "verdicts": {"robust": "mode>=0.6 AND edge>=0.6",
                                   "fragile": "mode<=0.4 OR edge<=0.3"}},
           "cells_declared": {k: len(v) for k, v in CELLS.items()},
           "n_cells_declared": sum(len(v) for v in CELLS.values()),
           "counts_forward": False, "informational_only": True,
           "engine": "registry_v10 + v10 battery engine + CostEngine (v32/v34 path)",
           "cells": [], "track_summary": {}}
    for track in ("A", "B", "E"):
        for sid in CELLS[track]:
            try:
                out["cells"].append(wf_rule_cell(track, sid))
            except Exception as e:  # noqa: BLE001
                out["cells"].append({"track": track, "cell": sid, "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
                log("%s %s ERROR %s" % (track, sid, str(e)[:80]))
    for cid in CELLS["G"] + CELLS["K"]:
        try:
            out["cells"].append(wf_meta_cell("G" if cid.startswith("TRACKG") else "K", cid))
        except Exception as e:  # noqa: BLE001
            out["cells"].append({"cell": cid, "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
    for cid in CELLS["H34"]:
        try:
            out["cells"].append(wf_h34_cell("H34", cid))
        except Exception as e:  # noqa: BLE001
            out["cells"].append({"cell": cid, "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
    for tr in ("A", "B", "E", "G", "K", "H34"):
        cs = [c for c in out["cells"] if c.get("track") == tr and "verdict" in c]
        vs = [c["verdict"] for c in cs]
        out["track_summary"][tr] = {
            "cells": len(cs), "robust": vs.count("robust"), "mixed": vs.count("mixed"),
            "fragile": vs.count("fragile"), "insufficient": vs.count("insufficient"),
            "flag": "fragile" if vs.count("fragile") > max(vs.count("robust"), 1) else
                    ("robust" if vs.count("robust") >= max(1, len(cs) // 2) else "mixed")}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs)" % (OUT, time.time() - t0))
    print(json.dumps(out["track_summary"], indent=1))


if __name__ == "__main__":
    main()
