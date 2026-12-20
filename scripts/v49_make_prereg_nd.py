#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_ID MICROSTRUCTURE PREREG GENERATOR (R13: JSON
committed BEFORE run).

NEW microstructure families (novelty vs ALL prior micro preregs 3M IB1 MA-ME,
3L ID NA-ND, 3M MD NE-NJ — no gate re-shop, R10), ALL device-computable (funding
file + klines o/h/l/c/v ONLY; OBI depth + true term-structure NOT computable —
disclosed; taker NEVER staged):
  NK fund_flip    — funding sign FLIP at last obs vs prev (up_flip / dn_flip)
  NL fund_ma30    — funding vs trailing-30-obs mean incl current (above / below)
  NM eff_ratio    — h1 24-bar Kaufman efficiency, tercile of trailing-240 (hi / lo)
  NN shadow_sum12 — 12-bar upper-shadow SUM >= 2x lower (up_dom / dn_dom)
  NO gap_streak   — 3 consecutive h1 gap-ups (o>prev c) / gap-downs (up3 / dn3)
  NP fund_z_delta — funding z-score CHANGE over 3 obs (>=+1 up / <=-1 dn)
Grid: 24 crypto bases (first 12 h1 registry scenarios per symbol by id = 12 BTCUSDT
+ 12 ETHUSDT, 3M IB1/MD mechanical rule) x 6 families x 2 ks = 288.
Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 288 + shuffle seed 1234 + IS 0.75.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "docs" / "preregistration" / "v49_micro_prereg_nd.json"
BASE_CAP = 12

FAMILIES = [
    {"tag": "NK", "ks": ["up_flip", "dn_flip"],
     "desc": "funding sign FLIP event: prev<=0 & cur>0 (up_flip) / prev>=0 & cur<0 (dn_flip) (MB was funding SIGN LEVEL, NB sign-STREAK >=3 same; the TRANSITION event itself is new)"},
    {"tag": "NL", "ks": ["above", "below"],
     "desc": "funding vs its own trailing-30-obs mean INCLUDING current (above/below) (MC was level tercile, NE z-score vs 90; mean-30 cross is a new estimator/window)"},
    {"tag": "NM", "ks": ["hi", "lo"],
     "desc": "h1 24-bar Kaufman efficiency ratio |net|/|path|, tercile of trailing-240 (hi/lo) (UT/UU are the metals h1/h4 efficiency families — crypto asset class + micro prereg is a distinct surface, adjacency DISCLOSED)"},
    {"tag": "NN", "ks": ["up_dom", "dn_dom"],
     "desc": "12-bar cumulative upper-shadow SUM >= 2x lower-sum (up_dom) / inverse (dn_dom) (TK was h1 5-bar cumulative 2x/4x on metals; crypto + 12-bar window is distinct, adjacency disclosed)"},
    {"tag": "NO", "ks": ["up3", "dn3"],
     "desc": "3 consecutive h1 gaps: open > prev close (up3) / open < prev close (dn3) (TT was d1 gap ATR-normalized level; h1 binary gap STREAK is new)"},
    {"tag": "NP", "ks": ["up", "dn"],
     "desc": "funding z-score DELTA over 3 obs: z[j]-z[j-3] >= +1 (up) / <= -1 (dn) (NE was z LEVEL threshold; rate-of-change of z is new)"},
]

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1/MB1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

variants_n = 24 * 6 * 2
assert variants_n == 288

prereg = {
    "schema": "v49-3N-ND-micro-prereg",
    "phase": "PHASE 3N (v39) cycle-1 — 3N_ID DEEP MICROSTRUCTURE RESEARCH (owner word DEEP MICROSTRUCTURE RESEARCH)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T13:00:00Z",
    "n_declared": variants_n,
    "bases_note": "24 crypto h1 registry bases = first 12 by id per symbol (12 BTCUSDT + 12 ETHUSDT, 3M IB1/MD mechanical rule, asserted at run)",
    "families_fixed_order": FAMILIES,
    "grid_note": "mechanical enumeration: bases (id order within symbol, BTC block then ETH block) x families (fixed order above) x ks (declared order); NO selection either direction; survivors = BH-FDR over ALL 288",
    "novelty_disclosure": {f["tag"]: f["desc"] for f in FAMILIES},
    "novelty_rule": "R10 no gate re-shop: every family is a NEW predicate surface vs ALL prior micro preregs (3M IB1 MA-ME, 3L ID NA-ND, 3M MD NE-NJ); table above discloses per-family adjacency; zero tag collisions asserted at run",
    "computability_disclosure": "R45: eligible families use the in-repo funding file + klines o/h/l/c/v ONLY (NK/NL/NP funding; NM/NN/NO klines; crypto bases have REAL volume unlike metals); OBI depth + true term-structure NOT computable (disclosed, carried); taker NEVER staged (research-only descriptive profiles only)",
    "conventions": "C1 completed-bar filters (windows end at C1); IS 0.75 oos split r[13]==1; funding obs = last 8h observation at/before entry ts (predetermined at period start - no lookahead)",
    "gates": GATES,
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True,
                "enqueue": "if BH-FDR survivors exist AND device-computable: Track AE staging SEPARATE commit ONLY (mechanical order, UNBOUND, lesson-26 FWD_START=None)"},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", prereg["n_declared"])
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
