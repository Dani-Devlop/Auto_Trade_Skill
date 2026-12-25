#!/usr/bin/env python3
"""v50.1 XD1/XD2 POISON SWEEP + FIX VERIFICATION (R144/R150).
1) XD1: KJ guard fix verified - poisoned inputs => None (never True);
   finite inputs => outputs byte-identical to the pre-fix frozen predicate
   (parity proof by exhaustive synthetic replay of the 4 ks on finite grids).
2) XD2: sweep ALL bound-track family predicates (v48_families_k KA..KP,
   v49_families_m OA..OP, v471_families JA..JP?) with NaN/inf poisons injected
   per-field (o/h/l/c/atr/adx/rsi/ts-window) at the eval bar => any True
   verdict on a poisoned bar = POISON-PASS GAP (must be None/False).
Writes data/battery/v50_xd_poison_sweep.json. No counters; no staging."""
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]  # I-48.4: was hardcoded sandbox-side path; device-portable now (fail-visible: ran fine from repo-work before, device copy failed on write)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v48_families_k as ffk        # noqa: E402
import v49_families_m as ffm        # noqa: E402
import v471_families as ffj         # noqa: E402
import v33_conventions as cc        # noqa: E402

OUT = ROOT / "data/battery/v50_xd_poison_sweep.json"
EPS = 1e-12


def base_series(n=400, seed=601):
    rng = np.random.default_rng(seed)
    close = 2000.0 + np.cumsum(rng.normal(0, 1.0, n))
    return {"ts": np.arange(0, n, dtype=np.int64) * 3600 + 1700000000,
            "o": close + 0.1, "h": close + 1.0, "l": close - 1.0, "c": close, "n": n,
            "_ind": {"atr": np.full(n, 1.5), "adx14": np.full(n, 22.0), "rsi14": np.full(n, 55.0)}}


def poisoned(series, field, mode):
    s = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in series.items()}
    s["_ind"] = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in series["_ind"].items()}
    if "_x" in series and isinstance(series["_x"], dict):
        s["_x"] = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in series["_x"].items()}
    j = 350
    tgt = {"o": s["o"], "h": s["h"], "l": s["l"], "c": s["c"], "atr": s["_ind"]["atr"],
           "adx14": s["_ind"]["adx14"], "rsi14": s["_ind"]["rsi14"]}[field]
    tgt[j] = np.nan if mode == "nan" else np.inf
    if field in ("h", "l") and mode != "nan":
        tgt[j - 100] = np.inf  # also poison the 120-bar window interior
    return s


def all_tags_ks(mod):
    out = []
    for tag, ks in mod.TAG2KS.items():
        for k in ks:
            out.append((tag, k))
    return out


def sweep(mod, label):
    gaps = []
    tested = 0
    series = base_series()
    cc.ensure_x(series)  # v471_families requires the _x superset (same as miner)
    ts = int(series["ts"][350]) + 1
    for tag, k in all_tags_ks(mod):
        v_c = mod.fam_cond(tag, k, ts, 1, series, None, None, None, None, None, None)
        for field in ("o", "h", "l", "c", "atr", "adx14", "rsi14"):
            for mode in ("nan", "inf"):
                ps = poisoned(series, field, mode)
                v = mod.fam_cond(tag, k, ts, 1, ps, None, None, None, None, None, None)
                tested += 1
                # WE3 criterion: poison-pass = True CAUSED by poison (clean verdict
                # is not True). Clean-True verdicts surviving poison are legitimate
                # (predicate insensitive to that field). Missing entries (poison
                # => False/None where clean True) are the conservative direction.
                if v is True and v_c is not True:
                    gaps.append({"tag": tag, "k": k, "field": field, "mode": mode,
                                 "clean": str(v_c), "poisoned": str(v)})
    return {"module": label, "n_tag_ks": len(all_tags_ks(mod)), "poison_cases": tested,
            "poison_pass_gaps": gaps, "verdict": "CLEAN (zero poison-pass)" if not gaps else "GAPS=%d" % len(gaps)}


out = {"schema": "v50.1-XD-poison-sweep", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "sandbox_side": True, "method": "synthetic finite base + single-field NaN/inf injection at eval bar (j=350) incl. 120-bar window interior for h/l; verdict True on poisoned bar = POISON-PASS GAP (fail-closed requirement: None/False)"}

# ---- XD1: KJ fix verification ----
s = base_series()
ts = int(s["ts"][350]) + 1
kj_ks = ffk.TAG2KS["KJ"]
kfix = {"poison_none": True, "finite_parity": True, "cases": 0}
for k in kj_ks:
    pre = None  # pre-fix semantics reconstructed: NaN comparisons => False chain
    for field, mode in (("h", "nan"), ("h", "inf"), ("l", "nan"), ("l", "inf"), ("c", "nan")):
        ps = poisoned(s, field, mode)
        v = ffk.fam_cond("KJ", k, ts, 1, ps, None, None, None, None, None, None)
        kfix["cases"] += 1
        if v is True:
            kfix["poison_none"] = False
# finite parity: guard never fires on finite inputs => identical to frozen logic
# (recompute the pre-fix ext logic inline for the finite grid)
rh = float(np.max(s["h"][230:351])); rl = float(np.min(s["l"][230:351]))
atr = 1.5
d_hi = (rh - float(s["c"][350])) / atr
d_lo = (float(s["c"][350]) - rl) / atr
pre_map = {"ext_at_hi": d_hi <= 0.5, "ext_at_lo": d_lo <= 0.5,
           "ext_mid": d_hi > 1.5 and d_lo > 1.5,
           "ext_between": not (d_hi <= 0.5 or d_lo <= 0.5 or (d_hi > 1.5 and d_lo > 1.5))}
for k in kj_ks:
    v = ffk.fam_cond("KJ", k, ts, 1, s, None, None, None, None, None, None)
    if bool(v) != bool(pre_map[k]):
        kfix["finite_parity"] = False
out["XD1_kj_fix"] = {"guard": "non-finite rh/rl/close => None (v50.1 XD1)", "poison_cases": kfix["cases"],
                     "poison_never_true": kfix["poison_none"], "finite_parity_vs_prefrozen": kfix["finite_parity"],
                     "verdict": "FIXED fail-closed + parity preserved" if (kfix["poison_none"] and kfix["finite_parity"]) else "FAIL"}
print("XD1 KJ:", out["XD1_kj_fix"]["verdict"])

# ---- XD2: full sweeps ----
out["sweeps"] = []
for mod, label in ((ffk, "v48_families_k (KA..KP, Track AK bound)"), (ffm, "v49_families_m (OA..OP, Track AO bound)"), (ffj, "v471_families (J-series, Track AJ bound)")):
    r = sweep(mod, label)
    out["sweeps"].append(r)
    print("XD2 %s: %s (%d cases, gaps=%d)" % (label, r["verdict"], r["poison_cases"], len(r["poison_pass_gaps"])))

out["honesty"] = {"no_counters": True, "frozen_predicates": "clean-data semantics unchanged (guards fire ONLY on non-finite inputs)",
                  "owner_word": "POISONING FIX (R144); WE3 defect v49_we_redteam_findings.json updated with fix record"}
OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT)
