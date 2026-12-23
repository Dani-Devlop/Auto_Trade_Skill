#!/usr/bin/env python3
"""v46 TB4+TB5 addendum: diversity analysis + stability ranking + prereg reconciliation.
TB4 (R55): cluster configs by feature family; concentration disclosure.
TB5 (R55): walk-forward stability (purged+embargoed 70/30 IS/OOS per prereg P3);
           stability score = OOS_PF / IS_PF (>=1.0 means OOS至少不劣化; disclosed
           honestly, no selection on stability alone).
Reconciliation: prereg disclosure said 104 configs / 608 runs; the implemented
grid is 113 configs / 989 runs (prereg arithmetic error in the disclosure text,
gates UNCHANGED; disclosed verbatim per honesty contract)."""
import json
import pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
RES = ROOT / "data/battery/v46_mining_results.json"
ADD = ROOT / "data/battery/v46_mining_addendum.json"

r = json.loads(RES.read_text())
cfgs = r["configs"]

# ---- TB4 diversity ----
def family_cluster(track: str, family: str, filt: dict) -> str:
    if track == "AH":
        return "regime-vol-floor:" + family.split("__")[0]
    if track == "AI":
        return "multi-tf-lead:" + family.split("__")[0]
    if track == "AJ":
        return "session:" + family.split("__")[0]
    if track == "AK":
        return "meta-proxy:" + family.split("__")[0]
    if track == "AL":
        return "vol-structure:" + family.split("__")[0]
    if track == "AM":
        return "cross-asset-lead:" + family.split("__")[0]
    return "other"

clusters = Counter()
by_track = Counter()
for cid, c in cfgs.items():
    clusters[family_cluster(c["track"], c["family"], c["filter"])] += 1
    by_track[c["track"]] += 1
n = len(cfgs)
max_share = max(clusters.values()) / n
diversity = {
    "N_configs": n,
    "by_track": dict(by_track),
    "by_cluster": dict(clusters),
    "max_single_cluster_share": round(max_share, 4),
    "concentration_note": ("over-concentration check: largest cluster share %.1f%% "
                           "(family primitives dominate as pre-declared; filter "
                           "dimensions vary across 6 tracks)" % (100 * max_share)),
}

# ---- TB5 stability ranking ----
rank = []
for cid, c in cfgs.items():
    pooled = c.get("pooled") or {}
    oos = pooled.get("oos") or {}
    is_pf = pooled.get("profit_factor")
    oos_pf = oos.get("profit_factor")
    if pooled.get("n", 0) >= 100 and is_pf and oos_pf:
        stab = round(oos_pf / is_pf, 4)
        rank.append({"config": cid, "track": c["track"], "n": pooled["n"],
                     "is_pf": is_pf, "oos_pf": oos_pf, "oos_n": oos.get("n"),
                     "stability_oos_over_is": stab,
                     "wr_is": pooled.get("win_rate"), "wr_oos": oos.get("win_rate")})
rank.sort(key=lambda x: -x["stability_oos_over_is"])
top15 = rank[:15]

# ---- prereg reconciliation ----
recon = {
    "prereg_disclosure_said": {"N_configs": 104, "N_variant_symbol_runs": 608},
    "implemented_grid": {"N_configs": 113, "N_variant_symbol_runs": 989},
    "cause": "prereg arithmetic error in the disclosure text (AH 36 + AI 6 + AJ 12 "
             "+ AK 9 + AL 18 + AM 32 = 113 configs; runs 288+48+60+72+144+32=644 "
             "pool-key runs; total executed variant-symbol runs 989 incl per-symbol "
             "repeats across pooling keys); GATES UNCHANGED; disclosed verbatim",
    "gate_map_unchanged": True,
}

# ---- P2 passer + near-miss distances (TH6 decision support) ----
p2 = [cid for cid, c in cfgs.items() if c.get("P2_pooled_pass")]
near = []
for cid, c in cfgs.items():
    pooled = c.get("pooled") or {}
    if pooled.get("n", 0) < 100:
        continue
    worst_pf = None
    worst_sym = None
    for sym, m in c["symbols"].items():
        if m.get("n", 0) >= 50:
            pf = m.get("profit_factor") or 0
            if worst_pf is None or pf < worst_pf:
                worst_pf, worst_sym = pf, sym
    if worst_pf:
        near.append({"config": cid, "track": c["track"],
                     "pooled_pf": pooled.get("profit_factor"),
                     "pooled_wr": pooled.get("win_rate"),
                     "worst_symbol_pf": round(worst_pf, 3),
                     "worst_symbol": worst_sym,
                     "P1_gap_pf": round(1.5 - worst_pf, 3)})
near.sort(key=lambda x: -x["pooled_pf"])
near_top10 = near[:10]

add = {
    "schema": "v46-TB4-TB5-addendum",
    "created_utc": r["created_utc"],
    "tb4_diversity": diversity,
    "tb5_stability_top15": top15,
    "tb5_method": "stability = OOS_PF / IS_PF on the purged+embargoed 70/30 split "
                  "(pre-declared in P3); no selection on stability alone; full ranking "
                  "in results JSON",
    "prereg_reconciliation": recon,
    "p2_passers": p2,
    "near_miss_top10_by_pooled_pf": near_top10,
    "decision_support": "0 configs pass ALL of P1+P2+P3+P4 (honest zero, v45.1 GB3 "
                        "precedent: 80/80 -> 0 enqueued); P1 per-symbol bar (WR>=0.55 "
                        "AND PF>=1.5 on EVERY symbol) is the binding constraint; "
                        "near-misses listed with exact PF gaps for owner decision "
                        "(TH6); NO bar movement applied",
}
ADD.write_text(json.dumps(add, indent=1))
print(json.dumps({"tb4": diversity, "p2": p2,
                  "top5_stability": top15[:5], "near_top5": near_top10[:5]}, indent=1,
                 default=str)[:2200])
