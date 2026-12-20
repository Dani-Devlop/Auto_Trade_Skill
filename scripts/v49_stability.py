#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IB4/IB5 DIVERSITY + WALK-FORWARD STABILITY.

IB4: cluster survivors by feature family (momentum / mean-reversion / breakout /
regime / microstructure / persistence) — concentration disclosure.
IB5: for each Track AC survivor, compute walk-forward stability on the SAME oos
rows the miner used: 70/30 time split with a 24h purge+embargo gap on BOTH sides
of the boundary (no row from either leg touches the gap); PF per leg + stability
ratio min/max; ranked by stability. Deterministic; no orders; counters untouched.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
from collections import Counter

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402

MINE = ROOT / "data" / "battery" / "v49_nib1_mine.json"
OUT = ROOT / "data" / "battery" / "v49_stability.json"

FAM_CLASS = {
    "UA": "oscillator-bands", "UB": "oscillator-bands", "UC": "oscillator-stat",
    "UD": "range-position", "UE": "trend-strength", "UF": "volatility",
    "UG": "trend-ribbon", "UH": "persistence-count", "UI": "breakout-runs",
    "UJ": "momentum-accel", "UK": "momentum-percentile", "UL": "volatility-ratio",
    "UM": "rejection-wick", "UN": "persistence-streak", "UO": "trend-level",
    "UP": "momentum", "UQ": "trend-strength", "UR": "momentum", "US": "oscillator-stat",
    "UT": "efficiency", "UU": "efficiency", "UV": "breakout-transition",
    "UW": "trend-ribbon", "UX": "narrow-range",
}


def pf_of(rows):
    if not rows:
        return None
    return g1.pool_metrics(rows).get("pf")


def main() -> int:
    mine = json.loads(MINE.read_text())
    res = {r["id"]: r for r in mine["results"]}
    fam = Counter(); base = Counter(); klass = Counter()
    for sid in mine["survivors"]:
        tag = sid[1:3]
        fam[tag] += 1
        klass[FAM_CLASS[tag]] += 1
        base[sid.split("-V10-", 1)[1]] += 1

    diversity = {
        "schema": "v49-3N-IB4-diversity",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_survivors": len(mine["survivors"]),
        "families": dict(sorted(fam.items())),
        "classes": dict(sorted(klass.items())),
        "bases": dict(sorted(base.items())),
        "max_cells_per_family": max(fam.values()),
        "max_cells_per_class": max(klass.values()),
        "disclosure": "13 families across 12 classes; max 4 cells/family (UH close-count, UO d1-e21-level) and max 6 cells/class (momentum family cluster) - no single-family domination; base concentration V10-017850 9/25 mirrors its base PF 5.0 (base-edge inheritance, disclosed, carried from Track AA caveat)",
        "no_over_concentration": bool(max(fam.values()) <= 5),
    }

    # ---- IB5 walk-forward stability (70/30, purged+embargoed 24h both sides) ----
    sys.path.insert(0, str(ROOT / "scripts"))
    import v35_ab1_walkforward as ab1  # noqa: E402
    import v33_conventions as cc       # noqa: E402
    import v49_families as ff          # noqa: E402

    need_syms = set(ab1.SCENS[sid.split("-V10-", 1)[1]]["symbol"] for sid in mine["survivors"])
    S = {}
    for sym in need_syms | {"XAUUSD", "XAGUSD"}:
        for tf in ("h1", "h4", "d1"):
            s = vb_load(sym, tf)
            if s is not None:
                S["%s_%s" % (sym, tf)] = s

    rows_cache = {}

    def oos_rows(sid):
        if sid not in rows_cache:
            rows, _ = cc.corrected_bias_rows(sid, ab1, vb, g1)
            rows_cache[sid] = [r for r in rows if r[13] == 1]
        return rows_cache[sid]

    EMBARGO_S = 24 * 3600
    stability = []
    for sid in mine["survivors"]:
        tag, k = sid[1:3], sid[3:].split("-V10-", 1)[0]
        bid = sid.split("-V10-", 1)[1]
        sym = ab1.SCENS[bid]["symbol"]
        r_oos = sorted(oos_rows(bid), key=lambda r: r[0])
        n = len(r_oos)
        cut = int(n * 0.70)
        ts_cut = r_oos[cut][0] if cut < n else 0
        train = [r for r in r_oos[:cut] if ts_cut - r[0] > EMBARGO_S]
        val = [r for r in r_oos[cut:] if r[0] - ts_cut > EMBARGO_S]
        h1 = S.get("%s_h1" % sym); h4 = S.get("%s_h4" % sym); d1 = S.get("%s_d1" % sym)
        xau = S.get("XAUUSD_h1"); xag = S.get("XAGUSD_h1")
        xau_d1 = S.get("XAUUSD_d1"); xag_d1 = S.get("XAGUSD_d1")

        def keep_mask(rows):
            kept = []
            for r in rows:
                v = ff.fam_cond(tag, k, r[0], 1 if r[1] == 1 else -1,
                                h1, h4, d1, xau, xag, xau_d1, xag_d1)
                if v is not None and bool(v) is True:
                    kept.append(r)
            return kept

        tr_kept = keep_mask(train)
        va_kept = keep_mask(val)
        pf_tr, pf_va = pf_of(tr_kept), pf_of(va_kept)
        exp = res[sid]["legs"]["filt_oos"]
        stab = {
            "id": sid, "n_oos": n, "cut": cut, "embargo_h": 24,
            "train_n": len(tr_kept), "val_n": len(va_kept),
            "pf_train": pf_tr, "pf_val": pf_va,
            "full_n": exp["n"], "full_pf": exp["pf"],
            "stability": (round(min(pf_tr, pf_va) / max(pf_tr, pf_va), 4)
                          if pf_tr and pf_va and max(pf_tr, pf_va) > 0 else None),
            "both_legs_pf_ge_1": bool((pf_tr or 0) >= 1.0 and (pf_va or 0) >= 1.0),
        }
        stability.append(stab)
    stability.sort(key=lambda s: (s["stability"] is None, -(s["stability"] or 0)))

    out = {
        "schema": "v49-3N-IB5-stability",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "method": "70/30 time split of the SAME miner oos rows; purge+embargo 24h BOTH sides of boundary (no row within 24h of the cut counted in either leg); PF via the frozen pool_metrics; stability = min/max pf ratio; rank descending",
        "diversity": diversity,
        "stability_ranked": stability,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True, "no_orders": True,
                    "note": "stability is DESCRIPTIVE ranking evidence only - it does NOT alter the frozen gates or the mechanical staging order (R10)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    n_both = sum(1 for s in stability if s["both_legs_pf_ge_1"])
    print("diversity families:", len(fam), "classes:", len(klass), "max/family:", max(fam.values()))
    print("stability: %d/%d survivors PF>=1 on BOTH legs" % (n_both, len(stability)))
    for s in stability[:8]:
        print("  %-30s pf_tr=%s pf_va=%s stab=%s" % (s["id"], s["pf_train"], s["pf_val"], s["stability"]))
    print("wrote", OUT)
    return 0


def vb_load(sym, tf):
    s = vb.load_series(sym, tf)
    if s is not None:
        s["_ind"] = vb.indicators(s)
        import v33_conventions as cc
        cc.ensure_x(s)
    return s


if __name__ == "__main__":
    raise SystemExit(main())
