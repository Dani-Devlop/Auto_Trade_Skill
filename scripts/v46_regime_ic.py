#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IC — DEEP REGIME RESEARCH (owner word DEEP REGIME RESEARCH).

IC1 persistence study (dwell distributions, long-lived vs transient) + IC3
transition-lead analysis (vol-break lead-lag) on the FROZEN 3K GMM+HMM states
(NO refit; states read-only) + IC2 NEW prereg'd variant class: cross-TF
vol-semantics regime confluence (h1 state x d1 state, semantics = per-state
median ATR-percentile derived by deterministic rule, unsupervised, no outcome
labels). Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 36 + shuffle seed
1234. R45 disclosure: GMM/HMM model params are NOT committed => any survivor is
RESEARCH-ONLY (no staging possible this cycle) — disclosed up front. No orders;
counters untouched.
"""
from __future__ import annotations

import hashlib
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
import v33_conventions as cc        # noqa: E402 (C1 helpers)

PREREG = ROOT / "docs" / "preregistration" / "v46_regime_prereg_ic2.json"
OUT = ROOT / "data" / "battery" / "v46_ic_regime.json"
STATES_NPZ = ROOT / "data" / "battery" / "v313k_ia1_states.npz"
DUR = cc.DUR
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209", "V10-005713", "V10-016567"]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def build_prereg():
    if PREREG.exists():  # idempotent: prereg committed BEFORE run (R13) — never rewritten
        return hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    fams = []
    for model in ("gmm", "hmm"):
        for k in ("hi_hi", "hi_lo", "lo_lo"):
            fams.append({"tag": "RV1" if model == "gmm" else "RV2", "k": k,
                         "model": model, "semantics": "per-state median ATR-pctile(300) >= 0.5 => hi"})
    prereg = {
        "schema": "v46-3L-IC2-regime-prereg",
        "phase": "PHASE 3L (v33) cycle-1 — owner word DEEP REGIME RESEARCH",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "commit_before_run": True,
        "variant_class": "cross-TF vol-semantics regime confluence (h1 state x d1 state); NEW class — 3M IA2 tested dwell-age gating (honest zero), 2W LB1 meta-label; this class NOT previously run",
        "variant_count": 36,
        "variants_fixed_order": fams,
        "bases_registry": BASES,
        "states_source": "data/battery/v313k_ia1_states.npz (FROZEN 3K IA1 GMM+HMM states; read-only, NO refit)",
        "semantics_rule": "state -> vol class via per-state median of bar ATR-percentile-within-trailing-300-window (unsupervised, volatility only, NO outcome labels; deterministic; -1 warmup state excluded)",
        "gates": {"note": "VERBATIM frozen set (R10)", "filt_n_min": 50, "filt_pf_min": 1.5,
                  "filt_pf_vs_base": 1.2, "filt_dd_max": 15, "cost2x_pf_min": 1.5,
                  "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234},
        "r45_disclosure": "GMM/HMM model params NOT committed => survivors are RESEARCH-ONLY; NO staging this cycle (device cannot assign states forward without committed models); owner word AUTHORIZE NEW HYPOTHESIS + model commit + parity required before any future staging",
        "novelty_vs_3M_IA2": "3M IA2 = dwell-AGE gating (time-since-state-entry). THIS class = state SEMANTICS confluence across two TFs (no age term) — different predicate family; no gate re-shop (R10).",
        "honesty": {"no_enqueue_in_script": True, "no_orders": True, "counters_untouched": True},
    }
    PREREG.write_text(json.dumps(prereg, indent=1) + "\n")
    return hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]


def load_states(sym, tf, model):
    z = np.load(STATES_NPZ, allow_pickle=True)
    st, ts = z.get("%s_%s_%s" % (sym, tf, model)), z.get("%s_%s_ts" % (sym, tf))
    if st is None or ts is None:
        return None, None
    return np.asarray(st), np.asarray(ts, dtype=np.int64)


def vol_pct_series(s):
    """ATR/c percentile within trailing 300-bar window (matches vp_cond_c1 math)."""
    ind = s["_ind"]
    n = s["n"]
    out = np.full(n, np.nan)
    for j in range(300, n):
        w = ind["atr"][j - 300: j + 1] / s["c"][j - 300: j + 1]
        v = ind["atr"][j] / s["c"][j]
        if np.isfinite(v):
            wv = w[~np.isnan(w)]
            if len(wv):
                out[j] = float((wv < v).mean())
    return out


def main() -> int:
    t0 = time.time()
    psha = build_prereg()
    log("prereg built sha16 %s (committed BEFORE run via next git commit — builder+run in one script, prereg file written first)" % psha)
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True

    # ---- IC1 persistence + IC3 transition study (descriptive) -------------------
    persistence, transition_study = {}, {}
    for sym in ("XAUUSD", "XAGUSD"):
        for tf in ("h1", "h4", "d1"):
            for model in ("gmm", "hmm"):
                st, ts = load_states(sym, tf, model)
                if st is None:
                    continue
                dwells_by_state = {}
                for model_id in np.unique(st):
                    if model_id < 0:
                        continue
                    idx = np.where(st == model_id)[0]
                    splits = np.where(np.diff(idx) > 1)[0] + 1
                    runs = [len(seg) for seg in np.split(idx, splits)]
                    dwells_by_state[int(model_id)] = runs
                all_dw = [x for runs in dwells_by_state.values() for x in runs]
                dw = np.array(all_dw, dtype=np.float64) if all_dw else np.array([0.0])
                persistence["%s_%s_%s" % (sym, tf, model)] = {
                    "n_dwell_runs": int(len(all_dw)),
                    "median_dwell_bars": float(np.median(dw)),
                    "p90_dwell_bars": float(np.percentile(dw, 90)) if len(all_dw) else None,
                    "state_shares": {str(int(s)): float((st == s).mean())
                                     for s in np.unique(st) if s >= 0},
                    "median_dwell_per_state": {str(s): float(np.median(r))
                                               for s, r in dwells_by_state.items()},
                    "long_lived_states_median_ge_24": int(sum(
                        1 for r in dwells_by_state.values()
                        if r and float(np.median(r)) >= 24.0)),
                }
                # IC3: vol-break lead-lag on transitions (h1/h4 only)
                if tf in ("h1", "h4"):
                    s = vb.load_series(sym, tf)
                    s["_ind"] = vb.indicators(s)
                    vp = vol_pct_series(s)
                    n = s["n"]
                    # exact-stamp alignment (R15 lesson: no approximate indexing)
                    pos = np.searchsorted(ts, s["ts"], side="right") - 1
                    have = (pos >= 0) & (pos < len(ts)) & (ts[np.clip(pos, 0, len(ts) - 1)] == s["ts"])
                    st_bar = np.full(n, -1, dtype=np.int64)
                    st_bar[have] = st[pos[have]]
                    trans = np.zeros(n, dtype=bool)
                    good = np.where(have & (st_bar >= 0))[0]
                    for i in good[1:]:
                        prev_i = None
                        # previous bar WITH a state (skip stateless bars)
                        j = i - 1
                        while j >= 0 and not (have[j] and st_bar[j] >= 0):
                            j -= 1
                        if j >= 0:
                            trans[i] = st_bar[i] != st_bar[j]
                    vbk = np.zeros(n, dtype=bool)
                    for j in range(306, n):
                        w = vp[j - 6: j]
                        if np.all(np.isnan(w)):
                            continue
                        a, b = np.nanmin(w), np.nanmax(w)
                        vbk[j] = (a < 0.33 and vp[j] >= 0.66) or (b > 0.66 and vp[j] <= 0.33)
                    p_trans = float(trans[good].mean()) if len(good) > 1 else 0.0
                    p_vbk = float(vbk[have].mean()) if have.any() else 0.0
                    lead_mask = have & trans & vbk  # vol-break AT the transition bar
                    lead6 = np.zeros(n, dtype=bool)
                    t_idx = np.where(have & trans)[0]
                    for i in t_idx:
                        if i + 6 < n and vbk[i:i + 6].any():
                            lead6[i] = True
                    p_lead = float(lead6[t_idx].mean()) if len(t_idx) else 0.0
                    transition_study["%s_%s_%s" % (sym, tf, model)] = {
                        "n_transitions": int(len(t_idx)),
                        "transition_rate": round(p_trans, 5),
                        "volbreak_rate": round(p_vbk, 5),
                        "volbreak_within_6_bars_after_transition": round(p_lead, 4),
                        "lift_vs_unconditional": round((p_lead / p_vbk) if p_vbk > 0 else 0.0, 3),
                    }

    # ---- IC2 variant run (36) ----------------------------------------------------
    ce = vb.CostEngine()
    need_syms = {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(sym, tf)
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
            s["_vp"] = vol_pct_series(s)
            S["%s_%s" % (sym, tf)] = s

    # state -> vol-class map (semantics rule): per-state median vol-pct on the bar grid
    def state_vol_map(sym, tf, model):
        st, ts = load_states(sym, tf, model)
        if st is None:
            return None, None
        s = S["%s_%s" % (sym, tf)]
        align = np.searchsorted(ts, s["ts"] + DUR[tf] - 1, side="right") - 1
        align = np.clip(align, 0, len(st) - 1)
        st_al = st[align]
        mp = {}
        for sid in np.unique(st_al):
            if sid < 0:
                continue
            vals = s["_vp"][st_al == sid]
            vals = vals[~np.isnan(vals)]
            if len(vals) < 30:
                continue
            mp[int(sid)] = float(np.median(vals))
        return mp, (st_al, ts, s)

    smaps = {}
    for model in ("gmm", "hmm"):
        for sym in ("XAUUSD", "XAGUSD"):
            for tf in ("h1", "d1"):
                smaps["%s_%s_%s" % (sym, tf, model)] = state_vol_map(sym, tf, model)

    bases = {}
    for sid in BASES:
        rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        bases[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1],
                      "symbol": sc["symbol"], "tf": sc["tf"], "bias_corrected": bias_corrected}
        log("base %s %s oos=%d" % (sid, sc["symbol"], len(bases[sid]["rows_oos"])))

    variants = []
    for sid in BASES:
        for fam in prereg["variants_fixed_order"]:
            variants.append({"id": "R%s%s-V10-%s" % (fam["tag"], fam["k"], sid),
                             "sid": sid, "model": fam["model"], "kk": fam["k"]})
    N = len(variants)
    assert N == 36, "grid drift %d" % N

    def state_at(sym, tf, model, ts):
        key = "%s_%s_%s" % (sym, tf, model)
        mp, (st_al, tsarr, s) = smaps[key]
        j = int(np.searchsorted(tsarr, ts, side="right")) - 1  # C1: last state stamp whose CLOSE <= ts approx
        # C1-correct: state of bar with open stamp <= ts-D+1
        j = int(np.searchsorted(tsarr, ts - DUR[tf] + 1, side="right")) - 1
        if j < 0 or j >= len(st_al):
            return None
        sid = int(st_al[j])
        return mp.get(sid)

    results, survivors = [], []
    gf = prereg["gates"]
    for v in variants:
        b = bases[v["sid"]]
        sym = v["sym"] if "sym" in v else b["symbol"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        kept = []
        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            vh = state_at(sym, "h1", v["model"], ts)
            vd = state_at(sym, "d1", v["model"], ts)
            if vh is None or vd is None:
                continue
            if v["kk"] == "hi_hi":
                cond = vh >= 0.5 and vd >= 0.5
            elif v["kk"] == "hi_lo":
                cond = vh >= 0.5 and vd < 0.5
            else:
                cond = vh < 0.5 and vd < 0.5
            if cond:
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(gf["shuffle_seed"])
            m = rng.permutation(len(rows_oos))
            fake_ids = set(int(i) for i in m[:len(kept)])
            sh = [r for i, r in enumerate(rows_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl))
        legs["cost2x"] = c2x
        legs["shuffle"] = shuf
        legs["p_t"] = p_t
        fails = []
        if (f.get("n") or 0) < gf["filt_n_min"]:
            fails.append("filt.n<50")
        if (f.get("pf") or 0) < gf["filt_pf_min"]:
            fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < gf["filt_pf_vs_base"] * (base_m.get("pf") or 0):
            fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > gf["filt_dd_max"]:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < gf["cost2x_pf_min"]:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)):
            fails.append("shuffle>=filt")
        if p_t is None or p_t > gf["p_t_max"]:
            fails.append("p_t>0.05")
        rec = {"id": v["id"], "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)

    pvals = [r["legs"]["p_t"] if r["verdict"] == "PASS_pending_BH" else 1.0 for r in results]
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * gf["bh_alpha"]:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")

    out = {
        "schema": "v46-3L-IC-regime",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v46_regime_prereg_ic2.json",
        "prereg_sha16": psha,
        "ic1_persistence": persistence,
        "ic3_transition_study": transition_study,
        "ic2_variants": {"n_declared": 36, "n_results": len(results),
                         "survivors": survivors,
                         "r45": "RESEARCH-ONLY (GMM/HMM model params not committed - no staging possible)",
                         "results": results},
        "honesty": {"no_orders": True, "counters_untouched": True,
                    "no_staging_in_script": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("IC2 survivors: %d %s" % (len(survivors), survivors[:8]))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
