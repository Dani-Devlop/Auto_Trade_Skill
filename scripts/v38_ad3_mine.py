#!/usr/bin/env python3
"""v38 AD3 — NEW MINING (owner words: NEW MINING / FOCUS ON G/L2 context).

NEW hypothesis family N=8, DECLARED AND FROZEN BEFORE EVALUATION (R13: family +
selection rules committed in this file before any result is computed; survivors get
NEW pre-reg docs Track O/P/Q... ranked by filt PF; enqueue ONLY if gate+BH pass,
owner word NEW MINING — enqueue = forward accrual PAPER, pass-set=0, NO promotion,
R25 unchanged).

GATE-LEG -> P-SERIES MAP (for the mission's 'P1-P5' language; same frozen gate as
v36 d-AC2 / AB2 d806332):
  P1 sample        : filt.n >= 50
  P2 edge          : filt.pf >= 1.5 AND filt.pf >= 1.2 * base.pf
  P3 costs         : cost2x.pf >= 1.5 AND cost2x.expR > 0
  P4 attribution   : shuffle.pf < filt.pf AND pvalue_t <= 0.05
  P5 multiplicity  : BH-FDR alpha 0.05 within THIS declared family
Battery-class trials (O1/O2) have no filter overlay -> P2 base-relative leg is
replaced (pre-declared) by the committed-table bar: n>=200 AND pf>=1.5 AND
dd_pct<=15 AND symbols>=1 AND regimes>=2 (battery-class P2b).

Classes (mission: battery + alt-data + regime-conditional + meta-label + multi-TF):
  O1/O2 battery       : mechanical top-2 by committed-table PF among families with
                        n>=200, pass_bar False, family NEVER used in any track or
                        prior trial family (rule frozen, zero agent judgment).
  O3 regime           : V10-002209 keep ONLY reg==1 (trend) — complement of M3
                        (kept reg==2); same base, different cell, disclosed.
  O4 regime           : V10-024378 keep ONLY reg==0 (quiet ADX) — complements M4
                        (reg==1) and N (CGATE) on the same base; disclosed.
  O5 altdata CGATE    : V10-017850 (XAU) side*COT_z>0 — M7 was XAG on 024378; XAU
                        contract + A-family base never CGATE-tested; disclosed.
  O6 altdata FGATE    : V10-005713 funding contra-crowd block — M8 was XAGUSD
                        023912; different symbol/base; disclosed.
  O7 metalabel TRANSFER: v32_trackG PINNED XAUUSD weights (theta 0.55, mu/sd/w
                        verbatim, NO refit — zero new fitted params) applied to the
                        V10-002209 feature frame (transfer test; disclosed mismatch
                        risk: params fit on pullback_ma m15 rows).
  O8 multi-TF LEVEL   : h1 close vs EMA50(h1) level alignment (side-aligned) on
                        V10-002209. AB2 tested SLOPE only; level class is NEW
                        (near-neighbor disclosed; ONE trial, honest negative OK).
  (G/K/H34-style regime classes on THEIR bases not re-mined; session class not
   re-mined beyond v36 M5/M6; L2 slope overlay not re-tested.)

FROZEN GATE (ALL of) : P1-P5 as mapped above. shuffle leg: keep-mask PERMUTATION
among base OOS rows (same keep count, numpy default_rng(1234)); shuffled PF < filt PF.
BH-FDR: alpha 0.05 across the N=8 declared family (BH step-up, v36 verbatim).
Survivor->track map (pre-declared): survivors ranked by filt_oos.pf desc get
Track O, P, Q, R, S, T, U, V in that order; each = NEW pre-reg doc + executor cell
with frozen overlay + own lesson-26 bind.
Output: data/battery/v38_ad3_mine.json
"""
from __future__ import annotations
import bisect, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb          # noqa: E402
import v27_b1_tracke_gate as g1   # noqa: E402
import v32_ghij_gates as vg       # noqa: E402
import v34_z2_mine as mz          # noqa: E402
import v35_ab1_walkforward as ab1 # noqa: E402
import v34_z1_trackg_attribution as z1  # noqa: E402 (pinned G params)

OUT = ROOT / "data" / "battery" / "v38_ad3_mine.json"
SHUF_SEED = 1234
TF_SEC = {"m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}

USED_SCEN_IDS = {
    # A (3)
    "V10-017850", "V10-017900", "V10-017853",
    # B retired (14)
    "V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
    "V10-022226", "V10-022227", "V10-026129", "V10-026130", "V10-026133",
    "V10-026134", "V10-026168", "V10-026169", "V10-026179",
    # E (5)
    "V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209",
    # C canary (18)
    "V10-022762", "V10-022771", "V10-022775", "V10-022785", "V10-022786",
    "V10-022790", "V10-022791", "V10-017311", "V10-017315", "V10-017316",
    "V10-017320", "V10-017321", "V10-019282", "V10-019283", "V10-019296",
    "V10-019305", "V10-019306", "V10-019311",
    # v36 trial bases (M5/M6 sessions on A/B bases already covered; F/G/K/H34/L2/M/N ids below)
    "TRACKF-001-EWMAC-EURJPY", "TRACKF-002-PEF-AUDJPY", "TRACKF-003-PEF-CHFJPY",
    "TRACKF-004-PEF-GBPCHF", "TRACKF-005-PEF-USDJPY",
    "TRACKG-001-ML-XAUUSD", "TRACKG-002-ML-XAGUSD",
    "TRACKK-001-ML-SHORT-XAUUSD", "TRACKK-002-ML-XAUUSD",
    "TRACKH34-001-REGDIV-XAGUSD", "TRACKL2-001-HTF-XAUUSD",
    "TRACKM-001-RNG2-XAUUSD", "TRACKN-001-COT-XAGUSD",
}

FAMILY_STATIC = [
    {"id": "O3", "cls": "regime", "base": "V10-002209", "keep_reg": 1},
    {"id": "O4", "cls": "regime", "base": "V10-024378", "keep_reg": 0},
    {"id": "O5", "cls": "altdata", "base": "V10-017850", "gate": "CGATE"},
    {"id": "O6", "cls": "altdata", "base": "V10-005713", "gate": "FGATE"},
    {"id": "O7", "cls": "metalabel_transfer", "base": "V10-002209", "side": 1,
     "model": "v32_trackG pinned XAUUSD theta 0.55 (NO refit)"},
    {"id": "O8", "cls": "multitf_level", "base": "V10-002209",
     "rule": "h1 close vs EMA50 level, side-aligned"},
]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def oos_rows(sid):
    return [r for r in ab1.registry_rows(sid) if r[13] == 1]


def scen_to_family():
    m = {}
    for s in ab1.REG["scenarios"]:
        m[s["id"]] = s["family_id"]
    return m


def battery_top2():
    """Mechanical top-2 by committed-table PF (n>=200, pass_bar False, family unused)."""
    s2f = scen_to_family()
    used_fams = {s2f[sid] for sid in USED_SCEN_IDS if sid in s2f}
    rows = []
    for r in json.loads((ROOT / "data" / "battery" / "v10_stage3.json").read_text())["candidates_all"]:
        if (r.get("n", 0) >= 200 and r.get("pass_bar") is False
                and r.get("pf") is not None and r["family_id"] not in used_fams):
            sids = [s for s in r.get("scen_ids", []) if s in ab1.SCENS]
            if sids:
                rows.append({"family_id": r["family_id"], "pf": r["pf"], "n": r["n"],
                             "exp_R": r.get("exp_R"), "dd_pct": r.get("dd_pct"),
                             "regimes": r.get("regimes"), "symbols": r.get("symbols"),
                             "scen_id": sids[0]})
    rows.sort(key=lambda x: (-x["pf"], -(x["exp_R"] or 0)))
    return rows


def gate(t, battery=False):
    f, b = t.get("filt_oos", {}), t.get("base_oos", {})
    legs = t.get("legs", {})
    c2x = legs.get("cost2x", {}); sh = legs.get("shuffle", {})
    if not f.get("n"):
        return False
    if battery:
        ok = (f.get("n", 0) >= 200 and (f.get("pf") or 0) >= 1.5
              and (f.get("dd_pct_at_rung") or 99) <= 15.0
              and t.get("battery_row", {}).get("symbols", 0) >= 1
              and t.get("battery_row", {}).get("regimes", 0) >= 2
              and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
              and ((sh.get("pf") or 9) < (f.get("pf") or 0))
              and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
    else:
        if b.get("pf") in (None, 0):
            return False
        ok = (f.get("n", 0) >= 50 and (f.get("pf") or 0) >= 1.5
              and (f.get("pf") or 0) >= 1.2 * (b.get("pf") or 9e9)
              and (f.get("dd_pct_at_rung") or 99) <= 15.0
              and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
              and ((sh.get("pf") or 9) < (f.get("pf") or 0))
              and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
    return bool(ok)


def bh_assign(trials):
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = (i <= k)
    return {"n_tests": len(valid), "bh_rejected_rank": k}


def shuffle_leg(rows, filt_mask):
    idx = np.nonzero(filt_mask)[0]
    rng = np.random.default_rng(SHUF_SEED)
    perm = rng.permutation(len(rows))
    fake = np.zeros(len(rows), dtype=bool)
    fake[perm[:len(idx)]] = True
    return [r for r, f in zip(rows, fake) if f]


def level_overlay(base, sym):
    h1 = vb.load_series_cached(sym, "h1", ab1._cache["series"])
    if h1 is None:
        return []
    eh = vg.prim.ema(h1["c"], 50)
    hts = h1["ts"]
    keep = []
    for r in base:
        side = 1 if r[1] == 1 else -1
        j = int(np.searchsorted(hts, r[0]))
        if not (0 <= j < len(eh)):
            continue
        if (side > 0 and h1["c"][j] > eh[j]) or (side < 0 and h1["c"][j] < eh[j]):
            keep.append(r)
    return keep


def eval_trial(tr):
    base = oos_rows(tr["base"])
    t = {"id": tr["id"], "class": tr["cls"], "base": tr["base"],
         "base_symbol": ab1.SCENS[tr["base"]]["symbol"], "base_tf": ab1.SCENS[tr["base"]]["tf"],
         "base_oos": mm(base)}
    if not base:
        t["error"] = "base_oos_empty"; return t
    ce = vb.CostEngine()
    vb.FUND_P90.clear()
    for sym, d in ce.funding.items():
        rates = d[1]
        vb.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    mask = None
    if tr["cls"] == "battery":
        filt = base
        t["battery_row"] = {k: tr.get(k) for k in ("family_id", "pf", "n", "regimes", "symbols")}
    elif tr["cls"] == "regime":
        mask = np.array([r[12] == tr["keep_reg"] for r in base])
        filt = [r for r, f in zip(base, mask) if f]
    elif tr["cls"] == "altdata":
        sym = t["base_symbol"]
        keep = []
        for r in base:
            side = 1 if r[1] == 1 else -1
            if tr["gate"] == "CGATE":
                cur = vb.PAIR2COT.get(sym)
                if not cur or cur not in ce.cot:
                    continue
                dts, z = ce.cot_z(cur)
                i = bisect.bisect_right(dts, r[0]) - 1
                if i < 0 or not (side * z[i] > 0):
                    continue
            else:  # FGATE
                if sym not in ce.funding:
                    continue
                fts, rs = ce.funding[sym]
                i = bisect.bisect_right(fts, r[0]) - 1
                if i >= 0:
                    rate = rs[i]
                    if abs(rate) >= vb.FUND_P90[sym] and side * rate > 0:
                        continue
            keep.append(r)
        filt = keep
    elif tr["cls"] == "metalabel_transfer":
        sym, tf = t["base_symbol"], t["base_tf"]
        side = int(tr["side"])
        rows_all = ab1.registry_rows(tr["base"])
        s = vb.load_series_cached(sym, tf, ab1._cache["series"])
        ind = vb.indicators(s)
        h1 = vb.load_series_cached(sym, "h1", ab1._cache["series"])
        X, y, tsa, rows_sorted = mz.meta_design(rows_all, s, ind, side, h1)
        pinned = z1.PARAMS["XAUUSD"]
        mu = np.array(pinned["mu"]); sd = np.array(pinned["sd"]); theta = pinned["theta"]
        oos_pos = [i for i, r in enumerate(rows_sorted) if r[13] == 1]
        Xo = X[oos_pos]
        pv = 1 / (1 + np.exp(-np.clip(((Xo - mu) / sd) @ np.array(pinned["w"]), -30, 30)))
        rows_o = [rows_sorted[i] for i in oos_pos]
        filt = [r for r, p in zip(rows_o, pv) if p >= theta]
        t["theta_pinned"] = theta
        t["transfer_note"] = "mu/sd/w fit on pullback_ma m15 XAUUSD train rows (v32); applied verbatim to %s %s frame; NO refit (zero new params)" % (sym, tf)
    elif tr["cls"] == "multitf_level":
        filt = level_overlay(base, t["base_symbol"])
    else:
        t["error"] = "unknown class"; return t

    t["filt_oos"] = mm(filt)
    legs = {}
    if filt and len(filt) >= 10:
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt]
        legs["cost2x"] = mm(rows_2x)
        if mask is None:
            keep_ts = {r[0] for r in filt}
            mask = np.array([r[0] in keep_ts for r in base], dtype=bool)
        legs["shuffle"] = mm(shuffle_leg(base, mask))
        pnl = np.array([r[7] for r in filt])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
    t["legs"] = legs
    t["gate_pass"] = gate(t, battery=(tr["cls"] == "battery"))
    return t


def main():
    t0 = time.time()
    # battery class: mechanical selection FIRST (committed table only, no eval results)
    bsel = battery_top2()
    log("battery candidates eligible: %d" % len(bsel))
    family = [{"id": "O1", "cls": "battery", "base": bsel[0]["scen_id"], **{k: bsel[0][k] for k in ("family_id", "pf", "n", "regimes", "symbols")}},
              {"id": "O2", "cls": "battery", "base": bsel[1]["scen_id"], **{k: bsel[1][k] for k in ("family_id", "pf", "n", "regimes", "symbols")}}] if len(bsel) >= 2 else []
    family += FAMILY_STATIC
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AD3 NEW MINING (owner words NEW MINING)",
           "n_declared": len(family),
           "family_frozen_before_eval": True,
           "battery_selection_rule": "top-2 by committed v10_stage3 PF among n>=200, "
                                     "pass_bar==False, family not used in any track or "
                                     "prior trial family; scen = first registered id",
           "battery_eligible_rows": bsel[:10],
           "gate_frozen": "P1 n>=50 | P2 pf>=1.5 AND pf>=1.2*base | P3 cost2x pf>=1.5 "
                          "AND expR>0 | P4 shuffle.pf<filt.pf AND p_t<=0.05 | P5 BH "
                          "(alpha .05, this family); battery class: n>=200 AND pf>=1.5 "
                          "AND dd<=15 AND regimes>=2 (P2b) instead of P2-relative",
           "shuffle_seed": SHUF_SEED,
           "used_scen_exclusion_n": len(USED_SCEN_IDS),
           "trials": [], "survivors": [], "track_map": {}}
    letters = ["O", "P", "Q", "R", "S", "T", "U", "V"]
    for tr in family:
        log("trial %s base=%s cls=%s" % (tr["id"], tr.get("base"), tr["cls"]))
        try:
            t = eval_trial(tr)
        except Exception as exc:  # noqa: BLE001
            t = {"id": tr["id"], "class": tr["cls"], "base": tr.get("base"),
                 "error": "%s: %s" % (type(exc).__name__, exc)}
        out["trials"].append(t)
        log("  base n=%s pf=%s | filt n=%s pf=%s | p_t=%s | gate=%s"
            % (t.get("base_oos", {}).get("n"), t.get("base_oos", {}).get("pf"),
               t.get("filt_oos", {}).get("n"), t.get("filt_oos", {}).get("pf"),
               t.get("pvalue_t"), t.get("gate_pass")))
    bh = bh_assign(out["trials"])
    out["bh"] = bh
    surv = [t for t in out["trials"] if t.get("gate_pass") and t.get("bh_reject")]
    surv.sort(key=lambda t: -(t.get("filt_oos", {}).get("pf") or 0))
    for i, t in enumerate(surv):
        out["survivors"].append(t["id"])
        out["track_map"][t["id"]] = "Track %s" % letters[i] if i < len(letters) else "Track X%d" % i
    out["n_survivors"] = len(surv)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %s -> %s" % (out["survivors"], out["track_map"]))
    log("written %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()
