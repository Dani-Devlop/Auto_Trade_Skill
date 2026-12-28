#!/usr/bin/env python3
"""v54.3 TE1 — PREREG GENERATOR (prereg-FIRST): freeze the Z-series mining
prereg BEFORE any evaluation. Reads the mechanical base-scan artifact,
asserts N=5120 (80 bases x 16 tags x 4 ks), embeds FROZEN gates verbatim
from v51 prereg, writes docs/preregistration/v543_te1_mining_prereg_z1.json
and prints its sha16 (the runner asserts it BEFORE evaluation; R13).
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT / "scripts"))

SCAN = ROOT / "data/battery/v543_te1_base_scan.json"
V51_PREREG = ROOT / "docs/preregistration/v51_yf_research_prereg.json"
OUT = ROOT / "docs/preregistration/v543_te1_mining_prereg_z1.json"

PREDICATES = {
    "ZA": "h1 atr[j]/atr[j-6] temporal slope buckets (KH was cross-TF ratio; distinct)",
    "ZB": "d1 body fraction (c-o)/(h-l) (wick ratios prior; body fraction unused)",
    "ZC": "outside-bar count last 24 h1 (0/1/2-3/4+; outside anatomy unused)",
    "ZD": "inside-bar count last 24 h1 (0/1/2-3/4+; inside anatomy unused)",
    "ZE": "d1 close-sign RUN length (1/2-3/4-5/6+; EF majority-of-3, OD h1 streak)",
    "ZF": "h1 range / mean(range[-96:]) (OC median, OE pct, EH cross-TF, EL 1-lag)",
    "ZG": "h4 body energy sum|c-o|/sum(h-l) over 6 h4 bars (window energy unused)",
    "ZH": "d1 range overlap cur/prev ratio (gap/overlap anatomy unused)",
    "ZI": "h1 return dispersion std12/mean|ret|12 (ED was range vol-of-vol)",
    "ZJ": "d1 close vs prior-3-day high-low midpoint, d1-ATR units (midpoint unused)",
    "ZK": "h1 close position in TODAY developing range (OO was distance to day high)",
    "ZL": "h4 ret-vol std12/h4-atr (h4 returns distinct from ED h1 ranges, ZI h1)",
    "ZM": "d1 atr / mean20 d1 atr (d1 vol regime mean-ratio; ED h1)",
    "ZN": "h1 gap |open-close[-1]|/atr (gap anatomy unused)",
    "ZO": "d1 close in prior-3-day envelope position (EM h4 channel, EC d10 high)",
    "ZP": "h1 net direction consistency |sum sign(c-c[-1])|/12 (OD streak distinct)",
}


def main():
    scan = json.loads(SCAN.read_text())
    assert scan["n_chosen"] == 80, "base scan incomplete: %d" % scan["n_chosen"]
    gates = json.loads(V51_PREREG.read_text())["gates"]
    gt = (gates["filt_n_min"], gates["filt_pf_min"], gates["filt_pf_vs_base"],
          gates["filt_dd_max"], gates["cost2x_pf_min"], gates["p_t_max"],
          gates["bh_alpha"], gates["shuffle_seed"])
    assert gt == (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234), "gates drift"

    mod = ROOT / "scripts/v543_families_z.py"
    mod_sha = hashlib.sha256(mod.read_bytes()).hexdigest()[:16]

    import v543_families_z as fz
    ks_grid = {t: list(fz.TAG2KS[t]) for t in fz.TAGS}
    n_decl = len(scan["bases_registry"]) * len(fz.TAGS) * 4
    assert n_decl == 5120, n_decl

    prereg = {
        "schema": "v543-te1-mining-prereg-z1",
        "phase": "6A-FULL-TAKEOVER (v54.3)",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_first": "frozen BEFORE any Z-series evaluation (R13); runner "
                        "asserts sha16 before run",
        "predicates": PREDICATES,
        "predicates_module": "scripts/v543_families_z.py",
        "predicates_module_sha16": mod_sha,
        "zero_overlap": "TAGS ZA..ZP mechanically free: 13 family modules / 195 "
                        "prior tags scanned (B*/E*/H*/J*/K*/L*/M*/N*/O*/T*/U*), "
                        'grep corpus "ZA".."ZP" over scripts/ + prereg = no hits',
        "base_selection": scan["method"],
        "bases_registry": scan["bases_registry"],
        "bases_detail": scan["bases_detail"],
        "excluded_bases": scan["excluded_bases"],
        "ks_grid": ks_grid,
        "n_declared": n_decl,
        "gates": gates,
        "gates_tuple": {"filt_n_min": gt[0], "filt_pf_min": gt[1],
                        "filt_pf_vs_base": gt[2], "filt_dd_max": gt[3],
                        "cost2x_pf_min": gt[4], "p_t_max": gt[5],
                        "bh_alpha": gt[6], "shuffle_seed": gt[7]},
        "seed": 1234,
        "volume_free": "all 16 constructions volume-free (metals volume ABSENT, R45)",
        "enqueue": "gate+BH passers: staged INERT + registered as FORWARD-ONLY "
                   "shadow cells (rc=7, no orders) per v54.3 owner word "
                   "'MASSIVE RESEARCH ... bind immediately'; disclosed "
                   "resolution: bind = shadow-forward registration ONLY; "
                   "demo/live remain owner-word gated; R158 superseded by "
                   "v54.3 explicit instruction, resolution documented",
        "excluded_count": scan["n_excluded"],
        "used_tag_count": 195,
    }
    OUT.write_text(json.dumps(prereg, indent=1))
    sha = hashlib.sha256(OUT.read_bytes()).hexdigest()[:16]
    print("WROTE", OUT.name, "sha16", sha, "n_declared", n_decl)


if __name__ == "__main__":
    main()
