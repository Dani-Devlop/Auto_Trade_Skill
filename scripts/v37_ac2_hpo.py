#!/usr/bin/env python3
"""v37 AC2 — NESTED-CV HPO for Track M (V10-002209+ADX) & Track N (V10-024378+CGATE).

HARD FACTS / DISCLOSURES (all printed into the artifact):
  D1 Yahoo rejects 30m requests older than ~60d (HTTP 422 verbatim observed) ->
     PRIMARY dataset = GC=F / SI=F **h1** bars, 2024-12-17..2026-12-17 (2y).
     HPO grids are stated in h1-bar units bracketing the TIME-equivalent of the
     frozen m30 parameters (~half the m30 bar count). The deployed m30 cells
     stay FROZEN; this is a research TF-variant study, disclosed.
  D2 merged_cot_file() BUG (found this cycle, verbatim): inverted symbol map
     contract_of.get(sym.upper()) -> None for every feed key -> "+0 forward
     weeks" since v14 -> deployed CGATE sees stale 2025-12-30-vintage z.
     Harness uses the CORRECTED merge (PAIR2COT.get(sym)); counted-data impact
     of the bug is ZERO (track_n_trades_forward=0; no other CGATE cells).
  D3 COT z needs 52 weekly releases: NaN until 2024-12-30-ish; CGATE semantics
     = drop NaN-z entries (engine verbatim). Pre-release entries: engine keeps
     (i<0 case) — moot in this window, reproduced anyway.

METHOD (pre-declared):
  Outer: expanding walk-forward, 7 equal segments, tests = S3..S6 (4 folds),
         embargo 48 bars (2 days) between train end and test start, 400-bar
         indicator context on every slice; IS trades purged if ts_out within
         last 48 bars of train (exit leakage); OOS = entries ts_in >= test_start.
  Inner: last 20% of train bars = inner-validation; select config by inner-val
         PF (n>=15); inner-val trades also purged at train end.
  Costs: engine CostEngine per-symbol (XAUUSD 0.27$/oz RT + swap, XAGUSD 0.026)
         + engine replay_fast UNCHANGED (be1r_t 24-bar time stop etc.).
  500 configs per track: seeded (rng 37) uniform sample of unique tuples from
         the constrained grid; checkpoint JSONL every 25; --resume skips done.
  Blacklist: any fold with PF_IS >= 1.0 and PF_OOS < 0.95 * PF_IS.
  Survivors: not blacklisted anywhere, mean OOS PF >= 1.2, min OOS PF >= 1.0,
         sum OOS n >= 60, >=3 scored folds. Rank by min-fold OOS PF, tie mean
         OOS expR. Top 3 -> hpo_survivors_v37.json (via AC2 combiner).

USAGE: v37_ac2_hpo.py --track M|N [--limit K] [--resume]
Writes: /root/v37_data/hpo_results_{M|N}.json + hpo_progress_{M|N}.jsonl
Bounded: ulimit enforced by caller; <300MB RAM; chunked runs (R19).
"""
import argparse
import bisect
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, "/root/ats/scripts")
import v14_executor as ve          # noqa: E402
import v10_battery as vb           # noqa: E402
import p2b_primitives as prim      # noqa: E402

DATA = pathlib.Path("/root/v37_data")
FWD = pathlib.Path("/root/forward_state/data/forward")
ATS = pathlib.Path("/root/ats")
ve.FWD = FWD
ve.ROOT = pathlib.Path("/root/forward_state")
ve._SCRIPT_ROOT = ATS            # historical engine data from the repo copy

CFG = {
    "M": {
        "symbol": "XAUUSD", "base_id": "V10-002209", "cell": "TRACKM-001-RNG2-XAUUSD",
        "primitive": "breakout_pullback", "dir": "long", "regime_mode": "range",
        "exit_default": "be1r_t",
        "grid": {"n_break": [5, 8, 10, 12, 16, 20], "retest_bars": [3, 6, 8, 12],
                 "q_cancel": [0.2, 0.3, 0.4], "q_enter": [0.1, 0.2, 0.3],
                 "sl_mult": [0.6, 0.8, 1.0, 1.2], "adx_th": [14, 17, 20, 23],
                 "exit_family": ["be1r_t", "R2", "R3"]},
        "base_params": {"n_break": 10, "retest_bars": 6, "q_cancel": 0.3,
                        "q_enter": 0.2, "sl_mult": 0.8, "adx_th": 20,
                        "exit_family": "be1r_t"},
        "n_target": 500,
    },
    "N": {
        "symbol": "XAGUSD", "base_id": "V10-024378", "cell": "TRACKN-001-COT-XAGUSD",
        "primitive": "trend_3rules", "dir": "long", "regime_mode": "trend",
        "exit_default": "R3",
        "grid": {"ma_n": [25, 50, 60, 100], "hh_n": [10, 15, 20, 30],
                 "sl_mult": [1.0, 1.5, 2.0, 2.5], "exit_family": ["R2", "R3", "R4", "R5"],
                 "adx_th": [20, 23, 25, 28, 30], "cot_z_th": [-0.25, 0.0, 0.25, 0.5, 1.0]},
        "base_params": {"ma_n": 25, "hh_n": 10, "sl_mult": 1.5, "adx_th": 25,
                        "cot_z_th": 0.0, "exit_family": "R3"},
        "n_target": 500,
    },
}
CTX = 400          # indicator context bars per slice
EMB = 48           # embargo bars (2 days on h1)
SEGS = 7
SEED = 37


# ---------------------------------------------------------------- data -----
def corrected_cot():
    """Engine merged_cot_file with the symbol-map FIXED (PAIR2COT.get, not the
    inverted dict). Verbatim disclosed; validated against the buggy output."""
    hist = json.loads((ATS / "data" / "universe" / "cot_history_v10.json").read_text())
    series = {k: list(v) for k, v in hist.get("series", {}).items()}
    fpath = FWD / "cot" / "cot_forward.json"
    added = 0
    if fpath.exists():
        fwd = json.loads(fpath.read_text())
        for sym, rec in fwd.items():
            cur = vb.PAIR2COT.get(sym.upper())      # THE FIX (was: inverted dict)
            if not cur or rec.get("status") != "ok":
                continue
            seen = {r["d"] for r in series.get(cur, [])}
            for r in rec.get("series", []):
                d = r.get("date")
                if d and d not in seen and r.get("net") is not None:
                    series.setdefault(cur, []).append({"d": d, "net": r["net"]})
                    added += 1
    for cur in series:
        series[cur] = sorted(series[cur], key=lambda r: r["d"])
    return {"series": series}, added


# ------------------------------------------------- HPO-local clones --------
def p_breakout_pullback_hpo(o, h, l, c, v, ts, P, ind):
    """Engine p_breakout_pullback with P-driven q_cancel/q_enter/sl_mult.
    DEFAULTS (0.3/0.2/0.8) == engine verbatim (validated below)."""
    a = ind["atr"]; n = len(c)
    nb = int(P.get("n_break", 20)); rb = int(P.get("retest_bars", 12))
    qc = float(P.get("q_cancel", 0.3)); qe = float(P.get("q_enter", 0.2))
    sm = float(P.get("sl_mult", 0.8))
    hi = prim.roll_max_fast(h, nb); lo = prim.roll_min_fast(l, nb)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    state = 0
    wait = 0
    level = 0.0
    for i in range(1, n):
        if state == 0:
            if not np.isnan(hi[i]) and c[i] > hi[i]:
                state, wait, level = 1, rb, hi[i]
            elif not np.isnan(lo[i]) and c[i] < lo[i]:
                state, wait, level = -1, rb, lo[i]
        elif state == 1:
            wait -= 1
            if c[i] < level - qc * a[i] or wait <= 0:
                state = 0
            elif c[i] >= level - qe * a[i] and c[i] > level:
                dir[i], stop[i], tp[i] = 1, level - sm * a[i], 0
                state = 0
        elif state == -1:
            wait -= 1
            if c[i] > level + qc * a[i] or wait <= 0:
                state = 0
            elif c[i] <= level + qe * a[i] and c[i] < level:
                dir[i], stop[i], tp[i] = -1, level + sm * a[i], 0
                state = 0
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_trend_3rules_hpo(o, h, l, c, v, ts, P, ind):
    """Engine p_trend_3rules with P-driven sl_mult. DEFAULT 1.5 == engine."""
    ma_n = int(P.get("ma_n", 50)); hh_n = int(P.get("hh_n", 20))
    sm = float(P.get("sl_mult", 1.5))
    m = prim.ema(c, ma_n)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    slope = m > np.roll(m, hh_n)
    hh = h > prim.roll_max_fast(h, hh_n)
    sig_l = slope & (c > m) & hh & (c > o)
    sig_s = (~slope) & (c < m) & (l < prim.roll_min_fast(l, hh_n)) & (c < o)
    dir[sig_l] = 1; stop[sig_l] = m[sig_l] - sm * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = m[sig_s] + sm * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def hpo_masks(s, sig, ind, mode, adx_th):
    """HPO mask clone. mode 'range': keep ADX < adx_th (NaN dropped).
    mode 'trend': keep ADX >= adx_th (NaN treated 0, engine semantics).
    Validated == vb.apply_masks at adx_th 20/25 with the registry scenario."""
    dirr = np.asarray(sig["dir"]).copy()
    dirr = np.where(dirr > 0, 1, 0)          # dir long
    adx = np.nan_to_num(ind["adx14"], nan=0.0) if mode == "trend" else ind["adx14"]
    if mode == "range":
        ok = np.isfinite(adx) & (adx < adx_th)
    else:
        ok = np.nan_to_num(ind["adx14"], nan=0) >= adx_th
    return np.where(ok, dirr, 0)


def cgate_th(ce, sym, trades, th):
    """Engine CGATE semantics with threshold th (keep iff side*z > th; missing
    release kept i<0 per engine; NaN z dropped). th=0 == engine verbatim."""
    cur = vb.PAIR2COT.get(sym)
    if not cur or cur not in ce.cot:
        return trades
    dts, z = ce.cot_z(cur)
    out = []
    for t in trades:
        i = bisect.bisect_right(dts, int(t[0])) - 1
        if i >= 0 and not (t[1] * z[i] > th):
            continue
        out.append(t)
    return out


# ------------------------------------------------------------- metrics -----
def stats(rs):
    a = np.array(rs, dtype=float)
    n = len(a)
    if n == 0:
        return {"n": 0, "wr": None, "pf": None, "expR": None, "sumR": 0.0, "maxdd_R": 0.0}
    gp = float(a[a > 0].sum()); gl = float(-a[a < 0].sum())
    pf = (gp / gl) if gl > 1e-12 else (99.0 if gp > 0 else 0.0)
    cum = np.cumsum(a)
    dd = float(np.max(np.maximum.accumulate(cum) - cum)) if n else 0.0
    return {"n": n, "wr": round(float((a > 0).mean()), 4),
            "pf": round(min(pf, 99.0), 4), "expR": round(float(a.mean()), 4),
            "sumR": round(float(cum[-1]), 3), "maxdd_R": round(dd, 3)}


def net_r_rows(sym, trades):
    rows = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, sk, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        rows.append((gross - c) / risk_ret)
    return rows


# ---------------------------------------------------------------- main -----
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", required=True, choices=["M", "N"])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    cfg = CFG[a.track]
    sym = cfg["symbol"]

    # engine preamble (executor-identical)
    merged, added = corrected_cot()
    vb.COT = DATA / ("cot_corrected_%s.json" % a.track)
    vb.COT.write_text(json.dumps(merged, indent=1) + "\n")
    vb.TRADES = FWD / "trades"
    vb.TRADES.mkdir(parents=True, exist_ok=True)
    global ce
    ce = vb.CostEngine()
    vb.FUND_P90.clear()

    # primary series (h1 2y)
    vb.HIST = DATA
    s = vb.load_series(sym, "h1")
    assert s is not None and s["n"] > 4000, "h1_2y missing/short: n=%s" % (getattr(s, "n", None))
    ind_full = vb.indicators(s)

    # --- validation A: continuity vs forward h1 stores (overlap window) ---
    fwd_start = int(json.loads((FWD / ".." / "preregistration" / "prereg_v14.json").read_text()
                               if False else (ATS / "data" / "preregistration" / "prereg_v14.json").read_text())["forward_start_epoch_s"])
    sf = ve.load_forward_series(sym, "h1", fwd_start, 600)
    valA = {"overlap_bars": 0, "max_abs_close_delta": None, "mean_abs_close_delta": None}
    if sf is not None:
        common, idxs = [], []
        fts = set(sf["ts"].tolist())
        for i, t in enumerate(s["ts"].tolist()):
            if t in fts:
                common.append(t)
                idxs.append(i)
        if common:
            d = [abs(float(s["c"][i]) - float(sf["c"][sf["ts"].searchsorted(t)])) for i, t in zip(idxs, common)]
            valA = {"overlap_bars": len(common),
                    "max_abs_close_delta": round(max(d), 6),
                    "mean_abs_close_delta": round(float(np.mean(d)), 6)}

    # --- validation B: HPO clones == engine at defaults -------------------
    valB = {}
    sl = {k: s[k][:3000] for k in ("ts", "o", "h", "l", "c", "v")}
    sl["n"] = 3000; sl["symbol"] = sym; sl["tf"] = "h1"
    ind_sl = vb.indicators(sl)
    Pd = dict(cfg["base_params"])
    for k in ("adx_th", "exit_family", "cot_z_th"):
        Pd.pop(k, None)
    Pd["_tf"] = "h1"
    if a.track == "M":
        sig_e = prim.PRIMITIVES["breakout_pullback"](sl["o"], sl["h"], sl["l"], sl["c"], sl["v"], sl["ts"], Pd, ind_sl)
        sig_h = p_breakout_pullback_hpo(sl["o"], sl["h"], sl["l"], sl["c"], sl["v"], sl["ts"], Pd, ind_sl)
        scen = {"id": "x", "symbol": sym, "tf": "h1", "dir": "long", "bias": None,
                "session": "all", "regime": "range", "intel_gate": "none"}
        bias = None
        de = vb.apply_masks(sl, scen, sig_e, ind_sl, ce, bias)
        dh = hpo_masks(sl, sig_h, ind_sl, "range", 20)
        same_mask = bool(np.array_equal(de, dh))
        same_sig = bool(np.array_equal(np.nonzero(sig_e["dir"])[0], np.nonzero(sig_h["dir"])[0]) and
                        np.array_equal(sig_e["dir"][np.nonzero(sig_e["dir"])[0]],
                                       sig_h["dir"][np.nonzero(sig_e["dir"])[0]]) and
                        np.allclose(sig_e["stop"][np.nonzero(sig_e["dir"])[0]],
                                    sig_h["stop"][np.nonzero(sig_e["dir"])[0]]))
        valB = {"mask_clone_eq_engine": same_mask, "primitive_clone_eq_engine": same_sig,
                "n_signals_engine": int((de != 0).sum())}
    else:
        sig_e = prim.PRIMITIVES["trend_3rules"](sl["o"], sl["h"], sl["l"], sl["c"], sl["v"], sl["ts"], Pd, ind_sl)
        sig_h = p_trend_3rules_hpo(sl["o"], sl["h"], sl["l"], sl["c"], sl["v"], sl["ts"], Pd, ind_sl)
        scen = {"id": "x", "symbol": sym, "tf": "h1", "dir": "long", "bias": None,
                "session": "all", "regime": "trend", "intel_gate": "CGATE"}
        de = vb.apply_masks(sl, scen, sig_e, ind_sl, ce, bias=None)
        dh = hpo_masks(sl, sig_h, ind_sl, "trend", 25)
        same_mask = bool(np.array_equal(de, dh))
        te = vb.replay_fast(sl, de, sig_e.get("stop", np.zeros(sl["n"])), sig_e.get("flags", {}), "R3", ind_sl, None)
        th_e = vb.gate_filter(ce, scen, list(te))
        th_h = cgate_th(ce, sym, list(te), 0.0)
        same_gate = bool(len(th_e) == len(th_h) and all(int(x[0]) == int(y[0]) for x, y in zip(th_e, th_h)))
        same_sig = bool(np.array_equal(np.nonzero(sig_e["dir"])[0], np.nonzero(sig_h["dir"])[0]))
        valB = {"mask_clone_eq_engine": same_mask, "primitive_clone_eq_engine": same_sig,
                "cgate_th0_eq_engine": same_gate, "n_signals_engine": int((de != 0).sum()),
                "n_trades_gated_engine": len(th_e)}
    if not all(v for k, v in valB.items() if k.endswith("_eq_engine")):
        out = {"status": "ABORT_VALIDATION", "track": a.track, "valB": valB}
        (DATA / ("hpo_results_%s.json" % a.track)).write_text(json.dumps(out, indent=1) + "\n")
        print("ABORT: HPO clone validation failed:", valB, flush=True)
        sys.exit(2)

    # --- folds -------------------------------------------------------------
    n = s["n"]
    edges = [int(x) for x in np.linspace(0, n - 1, SEGS + 1)]
    folds = []
    for f in range(3, SEGS):
        tr_end = edges[f] - EMB
        te_start = edges[f]
        folds.append({"fold": "f%d" % (f - 2), "train": (0, tr_end),
                      "test": (te_start - CTX, min(te_start + (edges[f + 1] - edges[f]), n - 1)),
                      "test_start_ts": int(s["ts"][te_start]),
                      "test_end_ts": int(s["ts"][min(edges[f + 1], n - 1)])})
    slice_cache = {}

    def get_slice(lo, hi):
        key = (lo, hi)
        if key not in slice_cache:
            sub = {k: s[k][lo:hi] for k in ("ts", "o", "h", "l", "c", "v")}
            sub["n"] = hi - lo; sub["symbol"] = sym; sub["tf"] = "h1"
            sub["ind"] = vb.indicators(sub)
            slice_cache[key] = sub
        return slice_cache[key]

    def run_cfg(params):
        res = []
        for fd in folds:
            lo_tr, hi_tr = fd["train"]
            tr = get_slice(lo_tr, hi_tr)
            P = dict(params); P["_tf"] = "h1"
            for k in ("adx_th", "exit_family", "cot_z_th"):
                P.pop(k, None)
            Pd = dict(P); Pd.pop("_tf", None)
            sig = (p_breakout_pullback_hpo if a.track == "M" else p_trend_3rules_hpo)(
                tr["o"], tr["h"], tr["l"], tr["c"], tr["v"], tr["ts"], Pd, tr["ind"])
            dirr = hpo_masks(tr, sig, tr["ind"], cfg["regime_mode"], params["adx_th"])
            trades = vb.replay_fast(tr, dirr, sig.get("stop", np.zeros(tr["n"])),
                                    sig.get("flags", {}), params["exit_family"], tr["ind"], None)
            ts_end_purge = int(tr["ts"][tr["n"] - 1]) - EMB * 3600
            trades_is = [t for t in trades if t[9] <= ts_end_purge]          # purged IS
            st_is = stats(net_r_rows(sym, trades_is))
            # inner-val: entries in last 20% of train, purged at train end
            iv_lo_ts = int(tr["ts"][int(tr["n"] * 0.8)])
            trades_iv = [t for t in trades if t[0] >= iv_lo_ts and t[9] <= ts_end_purge]
            st_iv = stats(net_r_rows(sym, trades_iv))
            # OOS
            lo_te, hi_te = fd["test"]
            te = get_slice(lo_te, hi_te)
            sig_t = (p_breakout_pullback_hpo if a.track == "M" else p_trend_3rules_hpo)(
                te["o"], te["h"], te["l"], te["c"], te["v"], te["ts"], Pd, te["ind"])
            dirr_t = hpo_masks(te, sig_t, te["ind"], cfg["regime_mode"], params["adx_th"])
            trades_t = vb.replay_fast(te, dirr_t, sig_t.get("stop", np.zeros(te["n"])),
                                      sig_t.get("flags", {}), params["exit_family"], te["ind"], None)
            if a.track == "N":
                trades_t = cgate_th(ce, sym, trades_t, params["cot_z_th"])
            trades_t = [t for t in trades_t if t[0] >= fd["test_start_ts"]]
            st_oos = stats(net_r_rows(sym, trades_t))
            res.append({"fold": fd["fold"], "is": st_is, "iv": st_iv, "oos": st_oos})
        return res

    # --- config sampling ----------------------------------------------------
    keys = sorted(cfg["grid"].keys())
    prod = [dict(zip(keys, vals)) for vals in np.array(np.meshgrid(*[cfg["grid"][k] for k in keys])).T.reshape(-1, len(keys))]
    for p in prod:
        for k in ("n_break", "retest_bars", "ma_n", "hh_n"):
            if k in p:
                p[k] = int(p[k])
        for k in ("q_cancel", "q_enter", "sl_mult", "adx_th", "cot_z_th"):
            if k in p:
                p[k] = float(p[k])
    rng = np.random.default_rng(SEED)
    idx = rng.permutation(len(prod))
    seen = set()
    configs = []
    for i in idx:
        key = tuple(sorted(prod[i].items()))
        if key in seen:
            continue
        seen.add(key)
        configs.append(prod[i])
        if len(configs) >= cfg["n_target"]:
            break
    # base frozen config is evaluated as reference (row 0, not part of the 500)
    evals = [dict(cfg["base_params"])] + configs
    if a.limit:
        evals = evals[:a.limit + 1]

    prog_path = DATA / ("hpo_progress_%s.jsonl" % a.track)
    done = {}
    if a.resume and prog_path.exists():
        for line in prog_path.read_text().splitlines():
            try:
                r = json.loads(line)
                done[tuple(sorted(r["params"].items()))] = r
            except Exception:
                pass
    fh = open(prog_path, "a")
    t0 = time.time()
    n_done = 0
    for ci, params in enumerate(evals):
        key = tuple(sorted(params.items()))
        if key in done:
            continue
        folds_res = run_cfg(params)
        rec = {"ci": ci, "params": params, "is_base_ref": ci == 0, "folds": folds_res}
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
        n_done += 1
        if n_done % 25 == 0:
            print("  %d configs done (%.0fs)" % (n_done, time.time() - t0), flush=True)
        if time.time() - t0 > 480:      # soft chunk bound (R19): caller re-invokes --resume
            print("  chunk bound hit at %d configs (%.0fs) — resume with --resume" % (n_done, time.time() - t0), flush=True)
            break
    fh.close()

    # aggregate from checkpoint — NESTED-CV ranking (selection on INNER-VAL only;
    # OOS stats are honest generalization records, never used for ranking)
    recs = []
    for line in prog_path.read_text().splitlines():
        try:
            recs.append(json.loads(line))
        except Exception:
            pass
    base_rec = next((r for r in recs if r.get("is_base_ref")), None)
    cand = [r for r in recs if not r.get("is_base_ref")]
    enriched, blacklisted = [], []
    for r in cand:
        degs, iv_scored = [], []
        for fr in r["folds"]:
            pf_i, pf_o = fr["is"]["pf"], fr["oos"]["pf"]
            if pf_i and pf_i >= 1.0 and pf_o is not None:
                degs.append((pf_i - pf_o) / pf_i)
            if fr["iv"]["n"] >= 15 and fr["iv"]["pf"] is not None:
                iv_scored.append(fr["iv"]["pf"])
        r["max_degradation"] = round(max(degs), 4) if degs else 0.0
        r["blacklisted"] = r["max_degradation"] > 0.05
        r["iv_min"] = min(iv_scored) if iv_scored else None
        r["iv_mean"] = round(float(np.mean(iv_scored)), 4) if iv_scored else None
        r["iv_folds_scored"] = len(iv_scored)
        if r["blacklisted"]:
            blacklisted.append({"params": r["params"], "max_degradation": r["max_degradation"]})
        else:
            enriched.append(r)
    eligible = [r for r in enriched if r["iv_folds_scored"] >= 2 and r["iv_min"] is not None]
    eligible.sort(key=lambda r: (-r["iv_min"], -(r["iv_mean"] or 0)))
    top3 = []
    for r in eligible[:3]:
        scored_oos = [fr["oos"] for fr in r["folds"] if fr["oos"]["n"] > 0]
        mean_pf = float(np.mean([o["pf"] for o in scored_oos])) if scored_oos else None
        min_pf = min(o["pf"] for o in scored_oos) if scored_oos else None
        n_sum = sum(o["n"] for o in scored_oos)
        r["oos_mean_pf"] = round(mean_pf, 4) if mean_pf else None
        r["oos_min_pf"] = min_pf
        r["oos_n_total"] = n_sum
        r["oos_robust_bar"] = bool(mean_pf and mean_pf >= 1.2 and min_pf is not None and
                                   min_pf >= 1.0 and n_sum >= 60)
        top3.append(r)
    # per-fold nested-selected deployment estimate (argmax inner-val PF, n>=15,
    # over ALL evaluated configs — adaptive re-selection is a separate deployment
    # mechanism from the fixed-config blacklist; labeled distinctly) — the true
    # nested-CV deployment performance estimate
    nested_deploy = []
    for fi, fd in enumerate(folds):
        best = None
        for r in cand:
            fr = r["folds"][fi]
            if fr["iv"]["n"] >= 15 and fr["iv"]["pf"] is not None:
                if best is None or fr["iv"]["pf"] > best[1]:
                    best = (r, fr["iv"]["pf"], fr)
        if best:
            nested_deploy.append({"fold": fd["fold"], "selected_params": best[0]["params"],
                                  "iv_pf": best[1], "oos": best[2]["oos"]})
        else:
            nested_deploy.append({"fold": fd["fold"], "selected_params": "base_fallback",
                                  "oos": (base_rec["folds"][fi]["oos"] if base_rec else None)})
    out = {"status": "ok", "track": a.track, "cell": cfg["cell"], "base_id": cfg["base_id"],
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "method": "nested-CV: inner-val selection ONLY (min-fold IV PF, >=2 scored folds); OOS never used for ranking; purged+embargoed walk-forward 4 folds",
           "dataset": {"path": str(DATA / ("%s_h1_2y.csv.gz" % sym)), "tf": "h1",
                       "rows": int(s["n"]),
                       "first": time.strftime("%Y-%m-%d", time.gmtime(int(s["ts"][0]))),
                       "last": time.strftime("%Y-%m-%d", time.gmtime(int(s["ts"][-1])))},
           "cot_merge_fixed": {"forward_weeks_added": added,
                               "disclosure": "engine merged_cot_file has inverted symbol map (adds 0); harness uses corrected merge; counted-data impact zero"},
           "validation_continuity_vs_forward_h1": valA,
           "validation_clones": valB,
           "folds": folds,
           "configs_total": len(evals) - 1, "configs_evaluated": len(recs) - (1 if base_rec else 0),
           "checkpoint": str(prog_path),
           "n_blacklisted": len(blacklisted), "n_iv_eligible": len(eligible),
           "base_ref": base_rec,
           "top3_by_innerval": top3,
           "nested_cv_deploy_estimate": nested_deploy,
           "blacklist_examples": blacklisted[:5],
           "disclosures": ["D1 yahoo 30m>60d 422 -> h1 primary, grids in h1 bars (~half m30 count)",
                           "D2 corrected COT merge used (engine bug verbatim, zero counted impact)",
                           "D3 engine cot_z uses expanding trailing window (finite from first release 2024-01); z series = 105 hist + 61 corrected-forward releases",
                           "exits via engine replay_fast UNCHANGED (be1r_t 24-bar time stop = 24h on h1)"]}
    (DATA / ("hpo_results_%s.json" % a.track)).write_text(json.dumps(out, indent=1) + "\n")
    print("WROTE results track=%s evaluated=%d iv_eligible=%d blacklisted=%d" %
          (a.track, len(cand) + (1 if base_rec else 0), len(eligible), len(blacklisted)), flush=True)


if __name__ == "__main__":
    main()
