#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MD MICROSTRUCTURE PREREG GENERATOR (R13: JSON
committed BEFORE run).

NEW microstructure families (novelty vs ALL prior micro preregs 3M IB1 MA-ME and
3L ID NA-ND — no gate re-shop, R10), ALL device-computable (funding file + klines
o/h/l/c/v ONLY; OBI depth + true term-structure NOT computable — disclosed; taker
NEVER staged):
  NE fund_z      — funding z-score vs trailing 90 obs (pos_ext z>=+1.5 / neg_ext z<=-1.5)
  NF fund_accel  — funding 2nd difference sign at last obs (up / dn)
  NG wick_streak — >=3 consecutive h1 bars upper-wick-dominant / lower-wick-dominant
  NH hlc3_trend  — close vs rolling 24-bar hlc3 mean (above / below)
  NI voldir_spike— volume >=2.5x rolling 24-bar median WITH/AGAINST side
  NJ cs_spread   — Corwin-Schultz(2-bar) spread proxy tercile of trailing-240 dist (hi / lo)
Grid: 24 crypto bases (first 12 h1 registry scenarios per symbol by id = 12 BTCUSDT
+ 12 ETHUSDT, 3M IB1 mechanical rule) x 6 families x 2 ks = 288.
Gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 288 + shuffle seed 1234 + IS 0.75.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "docs" / "preregistration" / "v48_micro_prereg_md.json"
BASE_CAP = 12

FAMILIES = [
    {"tag": "NE", "ks": ["pos_ext", "neg_ext"],
     "desc": "funding z-score vs trailing-90 obs: z>=+1.5 pos_ext / z<=-1.5 neg_ext (3M MB was funding SIGN, MC funding LEVEL tercile, NA funding-VOL tercile — z-score is new)"},
    {"tag": "NF", "ks": ["up", "dn"],
     "desc": "funding acceleration: (r[j]-r[j-1])-(r[j-1]-r[j-2]) >0 up / <0 dn (3M MD was 2-obs SLOPE; acceleration 2nd-difference is new)"},
    {"tag": "NG", "ks": ["up3", "dn3"],
     "desc": "wick-dominance streak: >=3 consecutive h1 bars upper wick >=2x lower (up3) / inverse (dn3); 3L RI was single-bar 2x — cumulative streak is new"},
    {"tag": "NH", "ks": ["above", "below"],
     "desc": "close vs rolling 24-bar hlc3 mean (typical-price trend, volume-free VWAP proxy — new surface)"},
    {"tag": "NI", "ks": ["with", "against"],
     "desc": "volume spike >=2.5x rolling 24-bar median with/against trade side (3M ME liq-vol MIX was amihud-level x vol; plain directional volume spike is new)"},
    {"tag": "NJ", "ks": ["hi", "lo"],
     "desc": "Corwin-Schultz 2-bar high-low spread proxy, tercile of trailing-240-bar distribution (hi / lo); OHLC spread estimator — NEW surface, distinct from Amihud (MA/NC/ND) and liq-vol (ME)"},
]

GATES = {"note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1 identity asserted at run time, R10)",
         "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
         "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
         "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_oos_row_flag": 1,
         "is_fraction": 0.75}

variants_n = 24 * 6 * 2
assert variants_n == 288

prereg = {
    "schema": "v48-3M-MD-micro-prereg",
    "phase": "PHASE 3M (v38) cycle-1 — 3M_MD DEEP MICROSTRUCTURE RESEARCH (owner word DEEP MICROSTRUCTURE RESEARCH)",
    "commit_before_run": True,
    "generated_utc": "2026-12-20T12:02:00Z",
    "n_declared": 288,
    "base_rule": "first 12 h1 registry scenarios per symbol by id (3M IB1 mechanical rule): BTCUSDT + ETHUSDT",
    "families_fixed_order": FAMILIES,
    "novelty_disclosure": "6 NEW predicate families — zero overlap vs 3M IB1 (MA amihud-PCT / MB fund-sign / MC fund-tercile / MD fund-slope / ME liq-vol mix) and 3L ID (NA fund-vol / NB fund-streak / NC amihud-slope / ND amihud-asymmetry); no gate re-shop (R10); per-family novelty in desc",
    "computability_disclosure": "R45: eligible families use ONLY the in-repo funding file + klines o/h/l/c/v (device-computable from collector stores); OBI depth and TRUE funding term-structure are NOT computable (research-only disclosures carried); taker store is sandbox-only (never staged); Corwin-Schultz uses OHLC only; any negative-alpha CS window => None (fail-closed, disclosed)",
    "gates": GATES,
    "grid_note": "mechanical enumeration: bases (sorted sid) x families (NE..NJ order) x ks; NO selection either direction; survivors = BH-FDR over ALL 288; if survivors: Track AC staging SEPARATE commit ONLY (UNBOUND lesson-26)",
    "honesty": {"no_enqueue_in_prereg": True, "counters_untouched": True, "no_orders": True},
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("prereg written:", OUT)
print("n_declared:", variants_n)
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
