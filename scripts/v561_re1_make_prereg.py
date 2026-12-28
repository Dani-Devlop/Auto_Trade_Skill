#!/usr/bin/env python3
"""v56.1 RE1 — PREREG GENERATOR (prereg-FIRST): freeze the Y-series mining
prereg BEFORE any evaluation. Reads the mechanical base-scan artifact,
asserts N=5100 (85 bases x 15 tags x 4 ks), embeds FROZEN gates verbatim
from v51 prereg, writes docs/preregistration/v561_re1_mining_prereg_y1.json
and prints its sha16 (the runner asserts it BEFORE evaluation; R13).
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT / "scripts"))

SCAN = ROOT / "data/battery/v561_re1_base_scan.json"
V51_PREREG = ROOT / "docs/preregistration/v51_yf_research_prereg.json"
OUT = ROOT / "docs/preregistration/v561_re1_mining_prereg_y1.json"

PREDICATES = {
    "YA": "h1 typical-price deviation z-score rolling 48 (EG was session-typed)",
    "YB": "h4 body-to-range percentile rank rolling 20 (EE ranked RANGE not body)",
    "YC": "d1 overnight gap vs prior-day range ratio (ZN was h1 o-c gap/ATR)",
    "YD": "h1 rolling upper/lower wick mean ratio 12 (EO was per-bar difference)",
    "YE": "d1 close-close lag-1 autocorr estimate last 10 (ZE run-length, EF majority)",
    "YG": "h4 close vs typical-price mean20 distance ATR units (EM was hi/lo channel)",
    "YH": "h1 range expansion rng/rng_mean20 buckets (EL was 1-lag ratio)",
    "YI": "d1 Kauffman efficiency ratio 5-day (ZE/ZP are sign-based)",
    "YJ": "h1 bars since 20-bar high/low extreme buckets (EA was since day open)",
    "YK": "d1 atr5/atr20 SLOPE buckets (ZM was ratio LEVEL)",
    "YL": "h4 close position in sma20+/-2sd band percentile (EK was h1 z-score)",
    "YM": "h1 same-color bar streak within UTC day buckets (ZP used c-c[-1] signs)",
    "YN": "h4 typical-MA fast(10)/slow(40) cross distance ATR (BM/EI streak/side)",
    "YO": "h1 median |close-jump| / atr over 12 (ZI was std/mean|ret|)",
    "YP": "d1 range percentile conditioned on UTC weekday (KM was d1 rank raw)"
}


def main():
    scan = json.loads(SCAN.read_text())
    assert scan["n_chosen"] == 85, "base scan incomplete: %d" % scan["n_chosen"]
    gates = json.loads(V51_PREREG.read_text())["gates"]
    gt = (gates["filt_n_min"], gates["filt_pf_min"], gates["filt_pf_vs_base"],
          gates["filt_dd_max"], gates["cost2x_pf_min"], gates["p_t_max"],
          gates["bh_alpha"], gates["shuffle_seed"])
    assert gt == (50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234), "gates drift"

    mod = ROOT / "scripts/v561_families_y.py"
    mod_sha = hashlib.sha256(mod.read_bytes()).hexdigest()[:16]

    import v561_families_y as fy
    ks_grid = {t: list(fy.KS_GRID[t]) for t in fy.TAGS}
    n_decl = len(scan["bases_registry"]) * len(fy.TAGS) * 4
    assert n_decl == 5100, n_decl

    prereg = {
        "schema": "v561-re1-mining-prereg-y1",
        "phase": "6A-FULL-TAKEOVER (v54.3)",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_first": "frozen BEFORE any Y-series evaluation (R13); runner "
                        "asserts sha16 before run",
        "predicates": PREDICATES,
        "predicates_module": "scripts/v561_families_y.py",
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
