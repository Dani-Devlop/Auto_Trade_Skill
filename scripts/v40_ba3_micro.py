#!/usr/bin/env python3
"""v40 BA3 MICROSTRUCTURE — pre-reg frozen inline BEFORE eval (R10/R13).

DECLARED GRID (total 64 tests):
  Stage 1 diagnostics (48, BH-FDR alpha .05 within 48):
    U1 taker-ratio persistence: BTC/ETH x lag {1,2,3,6,12,24} m5 bars, NW(2*lag) t   -> 12
    U2 imbalance -> forward m5 return: BTC/ETH x horizon {12,48,144} bars, NW(horizon) -> 6
    U3 funding slope -> forward return: 10 funding syms x horizon {1d,4d}, NW(6/12)   -> 20
    U4 liquidity quintile premia: BTC/ETH x quintile {1..5} vs rest, 1h fwd, NW(12)    -> 10
  Gates stage 1: |t|>=3 AND shuffle p95 (200 draws, seed 1234) beat AND BH-reject.
  Stage 2 enqueue-mining leg (8, BH-FDR within 8; gate verbatim v36 frozen; NOTE v40-correction: header originally said 16 — arithmetic slip (2 thr x 2 bases = 4 per family, 8 total) corrected at assert time BEFORE any stage-2 result existed (R10-clean, disclosed in commit):
    M-U2 taker-ratio filter on AE4-constructed bases {pullback_ma long BTCUSDT m15, ETHUSDT m15}:
         keep iff ratio > 0.5 + thr, thr in {0, +0.05}                       -> 2 thr x 2 bases = 8
    M-U3 funding-slope filter: keep iff side*slope < 0 (7d vs prior 7d mean), thr in {0, train q30}
         -> 2 thr x 2 bases = 8
    Survivors => Track U queue cells (sandbox queue; lesson-26 UNBOUND; research-crypto disclosed).
Output: data/battery/v40_ba3_microstructure.json. Research only; no orders; no executor changes.
"""
import bisect
import hashlib
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v32_ghij_gates as vg         # noqa: E402 (base_scen_for, run_rows)
import v34_z2_mine as mz            # noqa: E402 (load_crypto, load_taker_ratio)

OUT = ROOT / "data" / "battery" / "v40_ba3_microstructure.json"
SEED = 1234
SHUF = 200


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def load_taker_ohlcv(symbol):
    """Closes from the same monthly taker files (self-consistent 2024-25 price series)."""
    import gzip as _gzip
    ts_all, c_all = [], []
    for y in (2024, 2025):
        for m in range(1, 13):
            p = ROOT / "data" / "altdata" / "taker" / ("%s_m5_%04d-%02d.csv.gz" % (symbol, y, m))
            if not p.exists():
                continue
            with _gzip.open(p, "rt") as fh:
                lines = fh.read().splitlines()[1:]
            for ln in lines:
                if not ln.strip():
                    continue
                f = ln.split(",")
                ts_all.append(int(float(f[0]))); c_all.append(float(f[4]))
    return {"ts": np.array(ts_all, dtype=np.int64), "c": np.array(c_all), "n": len(ts_all)}


def nw_t(x, y, lags):
    n = len(x)
    if n < 100:
        return None, None
    xm, ym = x - x.mean(), y - y.mean()
    vx = float(xm @ xm)
    if vx <= 0:
        return None, None
    b = float(xm @ ym) / vx
    e = ym - b * xm
    s = xm * e
    S = float(s @ s)
    for l in range(1, lags + 1):
        w = 1.0 - l / (lags + 1.0)
        S += 2.0 * w * float(s[l:] @ s[:-l])
    var = S / (vx * vx)
    if var <= 0:
        return None, None
    return b, b / math.sqrt(var)


def shuffle_p95(x, y, lags, rng, draws=SHUF):
    n = len(x)
    ts = []
    for _ in range(draws):
        xp = rng.permutation(x)
        _, t0 = nw_t(xp, y, lags)
        if t0 is not None:
            ts.append(t0)
    return float(np.percentile(ts, 95)) if ts else None


def fwd_ret(c, i, h):
    if i + h >= len(c):
        return None
    if c[i] == 0:
        return None
    return float(c[i + h] / c[i] - 1.0)


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    ce = vb.CostEngine()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg_sha16": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()[:16],
           "stage1": [], "stage2": []}

    # ---------------- features ----------------
    taker = {}
    m5 = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        taker[sym] = mz.load_taker_ratio(sym)
        m5[sym] = mz.load_crypto(sym, "m5")
        log("%s taker rows=%d m5 bars=%d" % (sym, len(taker[sym]["ts"]), m5[sym]["n"]))

    fund = {}
    fu = json.loads((ROOT / "data/universe/funding_history_v10.json").read_text())
    h1 = {}
    for sym, d in fu["symbols"].items():
        rows_ = d.get("series", [])
        if not rows_:
            continue
        ts = np.array([r["t"] // 1000 if float(r["t"]) > 1e11 else int(r["t"]) for r in rows_],
                      dtype=np.int64)
        r = np.array([float(x["r"]) for x in rows_])
        fund[sym] = {"ts": ts, "r": r}
        if sym not in h1:
            h1[sym] = mz.load_crypto(sym, "h1") or vb.load_series(sym, "h1")
    log("funding syms=%d" % len(fund))

    # ---------------- U1 persistence ----------------
    for sym in ("BTCUSDT", "ETHUSDT"):
        ratio = taker[sym]["ratio"]
        rr = ratio[np.isfinite(ratio)]
        for lag in (1, 2, 3, 6, 12, 24):
            x = rr[:-lag]
            y = rr[lag:]
            b, t = nw_t(x, y, lags=2 * lag)
            p95 = shuffle_p95(rr[:-lag], rr[lag:], 2 * lag, rng)
            out["stage1"].append({"fam": "U1", "sym": sym, "lag": lag,
                                  "corr": round(b, 5), "t_nw": round(t, 3),
                                  "shuffle_p95_t": round(p95, 3), "shuffle_beats": bool(abs(t) > p95),
                                  "abs_t_ge_3": bool(abs(t) >= 3.0)})
            log("U1 %s lag%02d corr=%s t=%s p95=%s" % (sym, lag, round(b, 5), round(t, 3), round(p95, 3)))

    # ---------------- U2 imbalance -> fwd ret (SELF-CONSISTENT closes from taker files;
    #   v40-correction: data/historical m5 covers 2026 while taker covers 2024-25 — the
    #   original pairing was invalid (feed-mismatch class AF2); disclosed verbatim) ------
    for sym in ("BTCUSDT", "ETHUSDT"):
        oh = load_taker_ohlcv(sym)
        c5 = oh["c"][11:]  # align to load_taker_ratio's ts[11:] (same file set)
        tts = taker[sym]["ts"]
        assert len(c5) == len(tts), "taker ohlcv/ratio misalignment %d vs %d" % (len(c5), len(tts))
        imb = taker[sym]["ratio"] - 0.5
        for H in (12, 48, 144):
            xs, ys = [], []
            for i, tt in enumerate(tts):
                j = i  # 1:1 alignment on the same m5 grid (taker ts == ohlcv ts)
                if j + H >= len(c5) or j < 288:
                    continue
                fr = fwd_ret(c5, j, H)
                if fr is not None and np.isfinite(imb[i]):
                    xs.append(imb[i]); ys.append(fr)
            xs, ys = np.array(xs), np.array(ys)
            b, t = nw_t(xs, ys, lags=H)
            p95 = shuffle_p95(xs, ys, H, rng)
            out["stage1"].append({"fam": "U2", "sym": sym, "horizon_m5": H,
                                  "slope": round(b, 6), "t_nw": round(t, 3),
                                  "shuffle_p95_t": round(p95, 3), "shuffle_beats": bool(abs(t) > p95),
                                  "abs_t_ge_3": bool(abs(t) >= 3.0), "n": len(xs)})
            log("U2 %s H%03d slope=%s t=%s p95=%s n=%d" % (sym, H, round(b, 6), round(t, 3), round(p95, 3), len(xs)))

    # ---------------- U3 funding slope -> fwd ret ----------------
    for sym, d in fund.items():
        c1 = h1[sym]["c"] if h1[sym] is not None else None
        if c1 is None:
            continue
        ts1 = h1[sym]["ts"]
        ft, fr_ = d["ts"], d["r"]
        for H, nwl in (("1d", 6), ("4d", 12)):
            Hb = 24 if H == "1d" else 96
            xs, ys = [], []
            for i in range(42, len(ft)):
                slope = float(fr_[i - 21:i].mean() - fr_[i - 42:i - 21].mean())
                tt = ft[i]
                j = np.searchsorted(ts1, tt)
                fr2 = fwd_ret(c1, j, Hb)
                if fr2 is None:
                    continue
                xs.append(slope); ys.append(fr2)
            xs, ys = np.array(xs), np.array(ys)
            if len(xs) < 100:
                out["stage1"].append({"fam": "U3", "sym": sym, "horizon": H, "error": "insufficient"})
                continue
            b, t = nw_t(xs, ys, lags=nwl)
            p95 = shuffle_p95(xs, ys, nwl, rng)
            out["stage1"].append({"fam": "U3", "sym": sym, "horizon": H,
                                  "slope": round(b, 6), "t_nw": round(t, 3),
                                  "shuffle_p95_t": round(p95, 3), "shuffle_beats": bool(abs(t) > p95),
                                  "abs_t_ge_3": bool(abs(t) >= 3.0), "n": len(xs)})
            log("U3 %s %s slope=%s t=%s p95=%s n=%d" % (sym, H, round(b, 6), round(t, 3), round(p95, 3), len(xs)))

    # ---------------- U4 liquidity quintile premia ----------------
    for sym in ("BTCUSDT", "ETHUSDT"):
        c5, ts5 = m5[sym]["c"], m5[sym]["ts"]
        v5 = m5[sym]["v"]
        cv = np.concatenate([[0.0], np.cumsum(v5)])
        L = len(c5)
        F = np.full(L, np.nan)
        idx = np.arange(288, L)
        F[288:] = cv[idx] - cv[idx - 288]
        qtls = np.nanquantile(F[np.isfinite(F)], [0.2, 0.4, 0.6, 0.8])
        lab = np.digitize(F, qtls)
        for q in range(5):
            xs, ys = [], []
            for j in range(288, len(c5) - 12):
                if lab[j] == q:
                    fr2 = fwd_ret(c5, j, 12)
                    if fr2 is not None:
                        ys.append(fr2)
            ys = np.array(ys)
            mean_r = float(ys.mean())
            e = ys - mean_r
            nq = len(ys)
            S = float(e @ e)
            for l in range(1, 13):
                w = 1.0 - l / 13.0
                S += 2.0 * w * float(e[l:] @ e[:-l])
            t = mean_r / math.sqrt(S / (nq * nq)) if nq and S > 0 else None
            out["stage1"].append({"fam": "U4", "sym": sym, "quintile": q,
                                  "mean_fwd_1h": round(mean_r, 6), "t_nw": round(t, 3),
                                  "abs_t_ge_3": bool(abs(t) >= 3.0), "n": len(ys),
                                  "shuffle_note": "constant-regressor: t is one-sample NW t of mean"})
            log("U4 %s Q%d mean_1h=%s t=%s n=%d" % (sym, q, round(mean_r, 6), round(t, 3), len(ys)))

    # ---------------- BH-FDR stage 1 (within 48) ----------------
    from math import erf
    def p2(tt):
        z = abs(tt)
        if z >= 37:
            return 0.0
        return math.erfc(z / math.sqrt(2.0))  # two-sided upper-tail p (was CDF — bug fix)
    cands = [x for x in out["stage1"] if x.get("t_nw") is not None]
    for x in cands:
        x["p"] = p2(x["t_nw"])
    cands.sort(key=lambda d: d["p"])
    m = len(cands)
    k = 0
    for i, x in enumerate(cands, 1):
        if x["p"] <= 0.05 * i / max(m, 1):
            k = i
    for i, x in enumerate(cands, 1):
        x["bh_reject"] = bool(i <= k)
    surv1 = [x for x in cands if x["bh_reject"] and x.get("abs_t_ge_3") and x.get("shuffle_beats", True)]
    out["stage1_bh"] = {"n_valid": m, "bh_rejected_rank": k, "n_survivors": len(surv1)}
    log("stage1: valid=%d BH k=%d survivors=%d" % (m, k, len(surv1)))

    # ---------------- stage 2: enqueue-mining leg (16 declared) ----------------
    bases = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        s = mz.load_crypto(sym, "m15")
        if s is None or s["n"] < 5000:
            continue
        scen = vg.base_scen_for("pullback_ma__p1__be1r_t__long", sym, "m15")
        ind = vb.indicators(s)
        rows, _, _, _ = vg.run_rows(s, scen, ce, ind)
        oos = [r for r in rows if r[13] == 1]
        bases[sym] = {"rows_oos": oos, "s": s}
        log("stage2 base %s m15: all=%d oos=%d" % (sym, len(rows), len(oos)))

    def ratio_at(sym, ts):
        tts = taker[sym]["ts"]
        j = bisect.bisect_right(tts, ts) - 1
        if j < 0:
            return None
        v = taker[sym]["ratio"][j]
        return None if not np.isfinite(v) else float(v)

    def slope_at(sym, ts):
        d = fund.get(sym)
        if d is None:
            return None
        ft, fr_ = d["ts"], d["r"]
        j = bisect.bisect_right(ft, ts) - 1
        if j < 42:
            return None
        return float(fr_[j - 20:j + 1].mean() - fr_[j - 41:j - 20].mean())

    hyps = []
    for sym in ("BTCUSDT", "ETHUSDT"):
        for thr in (0.0, 0.05):
            hyps.append({"id": "M-U2-%s-thr%s" % (sym, thr), "fam": "M-U2", "base": sym, "thr": thr})
        for thr in ("0", "q30"):
            hyps.append({"id": "M-U3-%s-thr%s" % (sym, thr), "fam": "M-U3", "base": sym, "thr": thr})
    assert len(hyps) == 8
    q30s = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        d = fund.get(sym)
        if d is not None:
            ft, fr_ = d["ts"], d["r"]
            sl = [float(fr_[i - 20:i + 1].mean() - fr_[i - 41:i - 20].mean())
                  for i in range(42, int(len(ft) * 0.75))]
            q30s[sym] = float(np.percentile(sl, 30))
    trials = []
    for hp in hyps:
        b = bases.get(hp["base"])
        if b is None:
            trials.append({"id": hp["id"], "error": "base_missing"}); continue
        base_oos = b["rows_oos"]
        base_m = mm(base_oos)
        keep = []
        for r in base_oos:
            ts = r[0]
            side = 1 if r[1] == 1 else -1
            if hp["fam"] == "M-U2":
                v = ratio_at(hp["base"], ts)
                ok = v is not None and v > 0.5 + hp["thr"]
            else:
                v = slope_at(hp["base"], ts)
                if v is None:
                    ok = False
                elif hp["thr"] == "0":
                    ok = side * v < 0
                else:
                    ok = side * v < q30s[hp["base"]]
            if ok:
                keep.append(r)
        fm = mm(keep)
        t = {"id": hp["id"], "base": hp["base"], "base_oos": base_m, "filt_oos": fm}
        legs = {}
        if fm.get("n"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in keep]
            legs["cost2x"] = mm(rows_2x)
            rng2 = np.random.default_rng(SEED)
            perm = rng2.permutation(len(base_oos))
            fake = np.zeros(len(base_oos), dtype=bool)
            fake[perm[:len(keep)]] = True
            legs["shuffle"] = mm([r for r, f in zip(base_oos, fake) if f])
            pnl = np.array([r[7] for r in keep], dtype=np.float64)
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
        t["legs"] = legs
        f, bs = fm, base_m
        c2x, shuf = legs.get("cost2x", {}), legs.get("shuffle", {})
        gate = False
        if (f.get("n", 0) and bs.get("pf") not in (None, 0)):
            gate = (f["n"] >= 50 and (f.get("pf") or 0) >= 1.5
                    and (f.get("pf") or 0) >= 1.2 * bs["pf"]
                    and (f.get("dd_pct_at_rung") or 99) <= 15.0
                    and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
                    and ((shuf.get("pf") or 9) < (f.get("pf") or 0))
                    and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
        t["gate_pass"] = bool(gate)
        fails = []
        if f.get("n", 0) and bs.get("pf"):
            if f["n"] < 50: fails.append("n<50")
            if (f.get("pf") or 0) < 1.5: fails.append("pf<1.5")
            if (f.get("pf") or 0) < 1.2 * bs["pf"]: fails.append("pf<1.2x_base")
            if (f.get("dd_pct_at_rung") or 99) > 15.0: fails.append("dd>15")
            if (c2x.get("pf") or 0) < 1.5: fails.append("cost2x.pf<1.5")
            if (c2x.get("exp_R") or -9) <= 0: fails.append("cost2x.expR<=0")
            if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)): fails.append("shuffle>=filt")
            if t.get("pvalue_t") is None: fails.append("p_t:none")
            elif t["pvalue_t"] > 0.05: fails.append("p_t>0.05")
        t["failing_legs"] = fails
        trials.append(t)
        log("S2 %-26s filt n=%-4s pf=%-8s base pf=%-8s pass=%s %s"
            % (hp["id"], fm.get("n"), fm.get("pf"), bs.get("pf"), t["gate_pass"], ",".join(fails[:3])))
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    m2 = len(valid)
    k2 = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(m2, 1):
            k2 = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = bool(i <= k2)
    for t in trials:
        t.setdefault("bh_reject", False)
    survivors = [t for t in trials if t["gate_pass"] and t["bh_reject"]]
    near = [t for t in trials if (not t["gate_pass"]) and len(t.get("failing_legs", [])) == 1]
    out["stage2"] = {"n_declared": 16, "n_evaluated": len(trials),
                     "bh": {"n_valid": m2, "bh_rejected_rank": k2},
                     "survivors": survivors, "near_misses_one_leg": near, "trials": trials}
    log("stage2: valid=%d BH k=%d survivors=%d near=%d" % (m2, k2, len(survivors), len(near)))
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()
