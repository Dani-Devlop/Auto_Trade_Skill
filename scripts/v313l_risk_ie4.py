#!/usr/bin/env python3
"""PHASE 3L (v31) IE4 — ADVANCED RISK v3 RUN (prereg 956daef BEFORE run, R13).

DESCRIPTIVE-ONLY (no gates, no BH-FDR, no candidates, no enqueue).
Pre-declared in docs/preregistration/v313l_risk_prereg_ie4.json:
  - 530 frozen pools EXACT as 3K IA3 (same loader/rows): NEW annualized
    Sharpe/Sortino/Calmar + deterministic stress ladder (S_tail_k 1.5/2/3,
    S_drop_best). 3K VaR/CVaR CIs carried VERBATIM (not re-run).
  - all 15 forward per-trade ledgers data/forward/trades/*.npz: same metrics +
    VaR/CVaR point estimates; block-bootstrap CI only if n>=10 (block
    max(10,n//20), 2000 reps, seed 20261219); n<10 -> point + small_n_flag.
Counters untouched EXACT 8,125,655 fwd_demo=0 never_summed. No orders (R1).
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

import v313k_engine as en  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v313l_risk_prereg_ie4.json"
PREREG3K = ROOT / "docs" / "preregistration" / "v313k_risk_prereg_ia3.json"
OUT = ROOT / "data" / "battery" / "v313l_ie4_risk.json"
FWD_TRADES = ROOT / "data" / "forward" / "trades"
SEED = 20261219
REPS = 2000
RISK = 0.01  # engine-standard per-trade equity fraction (v10_battery equity rule)
K_TAIL = (1.5, 2.0, 3.0)

META_TRACKS = {  # counters.json scenarios_meta attribution
    "track_a": "counted", "track_e": "counted", "track_f": "counted",
    "track_k": "counted", "track_h34": "counted", "track_l2": "counted",
    "track_m": "counted", "track_n": "counted", "track_p": "counted",
    "track_r": "counted", "track_g": "research", "track_c": "research",
}


def equity_curve(r: np.ndarray) -> np.ndarray:
    eq = np.empty(len(r) + 1)
    eq[0] = 1.0
    for i in range(len(r)):
        eq[i + 1] = eq[i] * (1.0 + RISK * r[i])
    return eq


def maxdd_pct(eq: np.ndarray) -> float:
    peak = np.maximum.accumulate(eq)
    dd = ((peak - eq) / peak).max() * 100.0
    return float(dd)


def time_metrics(ts_in: np.ndarray, ts_out: np.ndarray, r: np.ndarray) -> dict:
    n = len(r)
    out = {"n": int(n)}
    sd = float(r.std()) if n > 1 else 0.0
    mean = float(r.mean()) if n else 0.0
    if n >= 2 and len(ts_in) >= 2:
        gaps = np.diff(np.sort(ts_in))
        gaps = gaps[gaps > 0]
        mit = float(gaps.mean()) if len(gaps) else 0.0
        n_ann = 365.25 * 86400.0 / mit if mit > 0 else 0.0
        out["ann_sharpe"] = round(mean / sd * np.sqrt(n_ann), 4) if sd > 0 and n_ann > 0 else None
        dn = r[r < 0]
        dsd = float(dn.std()) if len(dn) > 1 else 0.0
        out["ann_sortino"] = round(mean / dsd * np.sqrt(n_ann), 4) if dsd > 0 and n_ann > 0 else None
    else:
        out["ann_sharpe"] = None
        out["ann_sortino"] = None
    days = float(max(ts_out.max() - ts_in.min(), 0)) / 86400.0 if n else 0.0
    if days > 0 and n >= 2:
        eq = equity_curve(r)
        if eq.min() <= 0:
            out["calmar"] = None  # ruin on 1% equity curve -> undefined (disclosed)
            out["equity_ruined_at_risk_1pct"] = True
        else:
            ann_ret = (eq[-1] / eq[0]) ** (365.25 / days) - 1.0
            dd = maxdd_pct(eq)
            out["calmar"] = round(float(ann_ret / dd), 4) if dd > 0 else None
            out["maxdd_pct_at_risk_1pct"] = round(dd, 4)
    else:
        out["calmar"] = None
    return out


def stress_ladder(r: np.ndarray, var99: float) -> dict:
    out = {}
    for k in K_TAIL:
        rs = np.where(r <= var99, r * k, r)
        g = rs[rs > 0].sum()
        l = abs(rs[rs <= 0].sum())
        out["tail_k%.1f" % k] = {
            "exp_R": round(float(rs.mean()), 4),
            "pf": round(float(g / l), 4) if l > 0 else None,
            "maxdd_pct": round(maxdd_pct(equity_curve(rs)), 4),
        }
    best = int(np.argmax(r))
    rs = np.delete(r, best)
    g = rs[rs > 0].sum()
    l = abs(rs[rs <= 0].sum())
    out["drop_best"] = {
        "exp_R": round(float(rs.mean()), 4) if len(rs) else None,
        "pf": round(float(g / l), 4) if l > 0 and len(rs) else None,
        "maxdd_pct": round(maxdd_pct(equity_curve(rs)), 4) if len(rs) else None,
    }
    return out


def hist_task(args):
    vid, (ts_in, r) = args
    if len(r) < 30:
        return vid, {"n": int(len(r)), "skipped_below_30": True}
    sd = float(r.std())
    mean = float(r.mean())
    gaps = np.diff(np.sort(ts_in))
    gaps = gaps[gaps > 0]
    mit = float(gaps.mean()) if len(gaps) else 0.0
    n_ann = 365.25 * 86400.0 / mit if mit > 0 else 0.0
    dn = r[r < 0]
    dsd = float(dn.std()) if len(dn) > 1 else 0.0
    eq = equity_curve(r)
    ruined = bool(eq.min() <= 0)
    days = float(ts_in.max() - ts_in.min()) / 86400.0  # historical rows npz carries ts only
    m = {
        "n": int(len(r)),
        "ann_sharpe": round(mean / sd * np.sqrt(n_ann), 4) if sd > 0 and n_ann > 0 else None,
        "ann_sortino": round(mean / dsd * np.sqrt(n_ann), 4) if dsd > 0 and n_ann > 0 else None,
        "calmar": None,
        "equity_ruined_at_risk_1pct": ruined,
        "maxdd_pct_at_risk_1pct": round(maxdd_pct(eq), 4),
    }
    if not ruined and days > 0:
        ann_ret = (eq[-1] / eq[0]) ** (365.25 / days) - 1.0
        dd = maxdd_pct(eq)
        m["calmar"] = round(float(ann_ret / dd), 4) if dd > 0 else None
    var99 = float(np.percentile(r, 1))
    m["stress"] = stress_ladder(r, var99)
    return vid, m


def fwd_ledger_task(args):
    name, ts_in, ts_out, r = args
    n = len(r)
    m = time_metrics(ts_in, ts_out, r)
    m["var95"] = round(float(np.percentile(r, 5)), 4)
    m["var99"] = round(float(np.percentile(r, 1)), 4)
    m["cvar95"] = round(float(r[r <= np.percentile(r, 5)].mean()), 4)
    m["cvar99"] = round(float(r[r <= np.percentile(r, 1)].mean()), 4)
    m["stress"] = stress_ladder(r, m["var99"]) if n >= 2 else None
    if n >= 10:
        b = max(10, n // 20)
        nb = int(np.ceil(n / b))
        rng = np.random.RandomState((SEED + zlib.crc32(name.encode())) % (2**31))
        sh = np.empty(REPS); so = np.empty(REPS)
        for i in range(REPS):
            starts = rng.randint(0, n - b, size=nb)
            idx = np.concatenate([np.arange(s, s + b) for s in starts])[:n]
            rr = r[idx]
            s_ = rr.std()
            d_ = rr[rr < 0]
            dstd = d_.std() if len(d_) > 1 else 0.0
            sh[i] = rr.mean() / s_ if s_ > 0 else 0.0
            so[i] = rr.mean() / dstd if dstd > 0 else 0.0
        m["ci95_sharpe_per_trade"] = [round(float(np.percentile(sh, 2.5)), 4),
                                      round(float(np.percentile(sh, 97.5)), 4)]
        m["ci95_sortino_per_trade"] = [round(float(np.percentile(so, 2.5)), 4),
                                       round(float(np.percentile(so, 97.5)), 4)]
    else:
        m["small_n_flag"] = True
        m["disclosure"] = "point estimates at n<10 are noise-dominated; completeness only"
    return name, m


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["descriptive_only"] and prereg["no_gates_no_bh_no_enqueue"]
    p3k = json.loads(PREREG3K.read_text())
    pools = dict(p3k["universe_frozen"]["pools"])  # frozen 530 [id, n] pairs, EXACT

    rows_by_id: dict = {}
    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        z = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = z["ids"], z["ts"], z["net_r"]
        for i in range(len(ids)):
            vid = str(ids[i])
            if vid in pools:
                rows_by_id.setdefault(vid, ([], []))
                rows_by_id[vid][0].append(float(ts_[i]))
                rows_by_id[vid][1].append(float(rs_[i]))
    assert set(rows_by_id) == set(pools.keys()), \
        "universe drift: %d vs %d" % (len(rows_by_id), len(pools))
    tasks = [(vid, (np.array(v[0]), np.array(v[1]))) for vid, v in sorted(rows_by_id.items())]
    print("historical pools: %d (rows %d)" % (len(tasks), sum(len(t[1][1]) for t in tasks)))
    hist = dict(en.parallel_map(hist_task, tasks, workers=2))

    # forward per-trade ledgers (mechanical enumeration, frozen at prereg)
    fwd_tasks = []
    manifest = []
    for f in sorted(FWD_TRADES.glob("*.npz")):
        z = np.load(f, allow_pickle=True)
        t = z["trades"]
        ts_in, r = t[:, 0], t[:, 7]
        ts_out = t[:, 10] if t.shape[1] > 10 else t[:, 0]
        fwd_tasks.append((f.stem, ts_in, ts_out, r))
        manifest.append({"name": f.stem, "size": f.stat().st_size, "n": int(len(r))})
    man_sha = zlib.crc32(json.dumps(manifest, sort_keys=True).encode()) & 0xFFFFFFFF
    print("forward ledgers: %d (crc32 manifest %08x)" % (len(fwd_tasks), man_sha))
    fwd = dict(en.parallel_map(fwd_ledger_task,
                               [(n, a, b, c) for n, a, b, c in fwd_tasks], workers=2))

    counters = json.loads((ROOT / "data" / "forward" / "counters.json").read_text())
    smeta = counters.get("scenarios_meta", {})
    attr = {}
    for name in fwd:
        a = "research"
        for tk, ids in smeta.items():
            if name in ids:
                a = META_TRACKS.get(tk, "research")
                break
        attr[name] = a

    out = {
        "schema": "v313l-IE4-risk-v3",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v313l_risk_prereg_ie4.json",
        "prereg_commit": "956daef",
        "descriptive_only": True,
        "no_gates_no_bh_no_enqueue": True,
        "historical": {
            "n_pools": len(hist),
            "rows": sum(h.get("n", 0) for h in hist.values() if isinstance(h.get("n"), int)),
            "metrics": hist,
            "note": "VaR/CVaR CIs carried VERBATIM from 3K IA3 (v313k_ia3_risk_cis.json sha16 a0913dbfe5f9a6fa); NOT re-run",
        },
        "forward_ledgers": {
            "manifest": manifest,
            "manifest_crc32": "%08x" % man_sha,
            "attribution": attr,
            "metrics": fwd,
        },
        "stress_rule": "S_tail_k: net_r<=var99 rescored *k (k=1.5/2/3) + S_drop_best; deterministic, pre-declared",
        "carried_verbatim": p3k["carried_verbatim"],
        "disclosures": prereg["disclosures_pre_committed"],
        "honesty": {"no_enqueue": True, "counters_untouched": True, "no_orders": True},
    }
    OUT.write_text(json.dumps(out, indent=1))
    hs = [h["ann_sharpe"] for h in hist.values() if h.get("ann_sharpe") is not None]
    cl = [h["calmar"] for h in hist.values() if h.get("calmar") is not None]
    ru = sum(1 for h in hist.values() if h.get("equity_ruined_at_risk_1pct"))
    print("ann_sharpe n=%d median %.3f | calmar n=%d median %.3f | ruined@1%% pools %d/%d"
          % (len(hs), float(np.median(hs)) if hs else -1,
             len(cl), float(np.median(cl)) if cl else -1, ru, len(hist)))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
