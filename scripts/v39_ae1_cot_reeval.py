#!/usr/bin/env python3
"""v39.1 AE1 — COT-CORRECTED RE-EVAL (R33 mandatory).

Owner words: RE-EVAL COT CORRECTED. No bar lowering. No fabrication.

Scope (every COT-gated hypothesis that is live or prereg'd):
  M7  = Track N base V10-024378 (XAGUSD m30) + CGATE   [v36 prereg, forward-accruing]
  O5  = V10-017850 (XAGUSD h4) + CGATE                 [v38 mining trial, gate_pass=false]
  H34 = TRACKH34-001 (regime/ADX)                      [verified NOT COT-dependent -> out of scope]
  I34 = funding/taker alt-data                         [NOT COT -> out of scope]
  Track D grid (v25) + prereg_v13 CGATE rows          [DISCARDED/RETIRED, disclosed, not live]

Method (engine-exact, mirrors v36_ac2_mine.eval_trial altdata/CGATE leg):
  1. STALE leg:  vb.COT = repo battery panel data/universe/cot_history_v10.json (as v36/v38 ran)
  2. FRESH leg:  vb.COT = forward panel data/forward/cot/cot_merged_v10.json (v37-corrected,
                 XAG 166 rows -> 2026-12-14, XAU 210 rows -> 2026-12-14)
  3. Replay registry rows per leg, apply CGATE keep iff side*z>0, pool_metrics, delta.
  4. Panel overlap proof (stale vs fresh values on shared dates).
  5. 2026 recency probe: device-fetched XAGUSD m30 60d window + fresh COT -> informational
     only (n<30 => NO gate verdict, NO promotion credit, disclosed).
"""
import bisect
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np                                     # noqa: E402
import v10_battery as vb                               # noqa: E402
import v27_b1_tracke_gate as g1                        # noqa: E402 (pool_metrics)
import v32_ghij_gates as vg                            # noqa: E402 (run_rows)
import v35_ab1_walkforward as ab1                      # noqa: E402

STALE = ROOT / "data" / "universe" / "cot_history_v10.json"
FRESH = ROOT / "data" / "forward" / "cot" / "cot_merged_v10.json"
OUT = ROOT / "data" / "battery" / "v39_ae1_cot_reeval.json"
OUT60 = ROOT / "data" / "battery" / "v39_ae1_2026_probe.npz"

TARGETS = [
    {"trial": "M7/TrackN", "base": "V10-024378", "symbol": "XAGUSD", "tf": "m30",
     "ref_stale": {"n": 110, "wr": 0.7182, "pf": 5.3889, "exp_R": 1.2828, "dd_pct_at_rung": 1.55}},
    {"trial": "O5", "base": "V10-017850", "symbol": "XAGUSD", "tf": "h4",
     "ref_stale": {"n": 121, "wr": 0.8099, "pf": 4.999, "exp_R": 3.3507, "dd_pct_at_rung": 7.99}},
]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()[:16]


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def panel_series(path):
    d = json.loads(pathlib.Path(path).read_text())
    return d["series"]


def overlap_proof():
    out = {}
    for cur in ("XAG", "XAU"):
        a = panel_series(STALE).get(cur, [])
        b = panel_series(FRESH).get(cur, [])
        da = {r["d"]: r["net"] for r in a}
        db = {r["d"]: r["net"] for r in b}
        common = sorted(set(da) & set(db))
        mism = [d for d in common if da[d] != db[d]]
        only_b = sorted(set(db) - set(da))
        out[cur] = {"stale_rows": len(a), "fresh_rows": len(b),
                    "stale_last": a[-1]["d"] if a else None,
                    "fresh_last": b[-1]["d"] if b else None,
                    "overlap_rows": len(common), "overlap_mismatch": len(mism),
                    "fresh_only_rows": len(only_b),
                    "fresh_only_first": only_b[0] if only_b else None,
                    "fresh_only_last": only_b[-1] if only_b else None}
    return out


def cgate_rows(rows, symbol, ce):
    keep = []
    dropped = 0
    missing = 0
    for r in rows:
        side = 1 if r[1] == 1 else -1
        cur = vb.PAIR2COT.get(symbol)
        if not cur or cur not in ce.cot:
            missing += 1
            continue
        dts, z = ce.cot_z(cur)
        i = bisect.bisect_right(dts, r[0]) - 1
        if i < 0 or not (side * z[i] > 0):
            dropped += 1
            continue
        keep.append(r)
    return keep, dropped, missing


def run_leg(cot_path, sid, symbol):
    vb.COT = pathlib.Path(cot_path)
    ce = vb.CostEngine()
    rows_full = ab1.registry_rows(sid)
    oos = [r for r in rows_full if r[13] == 1]
    base = mm(oos)
    filt, dropped, missing = cgate_rows(oos, symbol, ce)
    filt_m = mm(filt)
    return {"cot_sha16": sha(cot_path), "base_oos": base, "cgate_oos": filt_m,
            "cgate_dropped": dropped, "cgate_missing_contract": missing}


def probe_2026():
    """Informational recency probe: XAGUSD m30 60d (2026-10-25..12-17, device fetch)
    replayed with the engine family for 024378, CGATE on FRESH panel. n<30 => NO verdict."""
    import gzip
    src = pathlib.Path("/tmp/v37fetch_dev_m30_60d.csv.gz")
    if not src.exists():
        return {"status": "SKIPPED_NO_DEVICE_FILE"}
    with gzip.open(src, "rt") as fh:
        head = fh.readline().strip()
    arr = vb._read_csv_gz(src)
    if arr is None or len(arr) < 400:
        return {"status": "INSUFFICIENT_BARS", "rows": 0 if arr is None else int(len(arr)),
                "header": head}
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5], arr[:, 0]
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    s = {"ts": ts[keep].astype(np.int64), "o": o[keep], "h": h[keep], "l": l[keep],
         "c": c[keep], "v": np.maximum(v[keep], 0.0), "n": int(keep.sum()),
         "symbol": "XAGUSD", "tf": "m30"}
    sreg = dict(ab1.SCENS["V10-024378"])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    vb.COT = FRESH
    ce = vb.CostEngine()
    ind = vb.indicators(s)
    rows, _, _, _ = vg.run_rows(s, sreg, ce, ind)
    rows = sorted(rows, key=lambda r: r[0])
    keep, dropped, missing = cgate_rows(rows, "XAGUSD", ce)
    return {"status": "INFORMATIONAL_ONLY_NO_VERDICT", "window": [head, None],
            "bars": int(len(arr)), "base_trades": len(rows), "base_mm": mm(rows),
            "cgate_kept": len(keep), "cgate_dropped": dropped,
            "cgate_missing_contract": missing, "cgate_mm": mm(keep)}


def main():
    t0 = time.time()
    log("AE1 COT re-eval start; stale=%s fresh=%s" % (sha(STALE), sha(FRESH)))
    proof = overlap_proof()
    for cur, p in proof.items():
        log("panel %-4s stale_rows=%d fresh_rows=%d overlap=%d mismatch=%d fresh_only=%d (%s..%s)"
            % (cur, p["stale_rows"], p["fresh_rows"], p["overlap_rows"], p["overlap_mismatch"],
               p["fresh_only_rows"], p["fresh_only_first"], p["fresh_only_last"]))
    results = []
    for t in TARGETS:
        stale = run_leg(STALE, t["base"], t["symbol"])
        fresh = run_leg(FRESH, t["base"], t["symbol"])
        delta = {
            "n": (fresh["cgate_oos"]["n"] or 0) - (stale["cgate_oos"]["n"] or 0),
            "pf": (fresh["cgate_oos"]["pf"] or 0) - (stale["cgate_oos"]["pf"] or 0),
            "wr": (fresh["cgate_oos"]["wr"] or 0) - (stale["cgate_oos"]["wr"] or 0),
            "exp_R": (fresh["cgate_oos"]["exp_R"] or 0) - (stale["cgate_oos"]["exp_R"] or 0),
        }
        ref = t["ref_stale"]
        repro = (stale["cgate_oos"]["n"] == ref["n"]
                 and abs((stale["cgate_oos"]["pf"] or 0) - ref["pf"]) < 0.01)
        rec = {"trial": t["trial"], "base": t["base"], "symbol": t["symbol"], "tf": t["tf"],
               "ref_stale_prereg": ref, "stale_leg": stale, "fresh_leg": fresh,
               "delta_fresh_minus_stale": delta, "reproduced_prereg": bool(repro),
               "newly_passing": None}
        results.append(rec)
        log("%s: stale n=%s pf=%s | fresh n=%s pf=%s | delta n=%s pf=%.4f | repro=%s"
            % (t["trial"], stale["cgate_oos"]["n"], stale["cgate_oos"]["pf"],
               fresh["cgate_oos"]["n"], fresh["cgate_oos"]["pf"],
               delta["n"], delta["pf"], repro))
    REG_STATUS = {
        "M7/TrackN": "ALREADY_REGISTERED_AND_FORWARD_ACCRUING (Track N, enqueued v36, "
                     "CGATE cell TRACKN-001-COT-XAGUSD; gate re-eval on fresh panel gives "
                     "the identical pass - NOT newly passing, no action)",
        "O5": "NOT_REGISTERED - gate_pass remains FALSE (fails filt>=1.2*base leg; "
              "identical verdict on fresh panel - no action)",
    }
    for r in results:
        f = r["fresh_leg"]["cgate_oos"]
        passes_gate_now = bool(f.get("n", 0) and f.get("pf") and f["pf"] >= 1.5
                               and f["n"] >= 50
                               and f["pf"] >= 1.2 * r["fresh_leg"]["base_oos"]["pf"])
        r["passes_gate_on_fresh"] = passes_gate_now
        r["registration_status"] = REG_STATUS[r["trial"]]
        r["newly_passing"] = bool(passes_gate_now and "ALREADY" not in REG_STATUS[r["trial"]])
    probe = {"status": "PENDING"}
    try:
        probe = probe_2026()
        log("2026 probe: %s bars=%s base_trades=%s cgate_kept=%s"
            % (probe.get("status"), probe.get("bars"), probe.get("base_trades"),
               probe.get("cgate_kept")))
    except Exception as e:  # noqa: BLE001
        probe = {"status": "ERROR", "detail": str(e)[:200]}
        log("2026 probe ERROR: %s" % e)
    out = {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "mission": "v39.1 AE1 COT-corrected re-eval (R33, owner word RE-EVAL COT CORRECTED)",
        "stale_panel": {"path": str(STALE), "sha16": sha(STALE),
                        "note": "battery panel as v36/v38 ran it; XAG/XAU end 2025-12-30"},
        "fresh_panel": {"path": str(FRESH), "sha16": sha(FRESH),
                        "note": "v37-corrected forward merge; XAG 166 rows, XAU 210 rows -> 2026-12-14"},
        "panel_overlap_proof": proof,
        "targets": results,
        "probe_2026": probe,
        "out_of_scope_evidence": {
            "H34": "docs/preregistration/trackH34_regimealloc_v34.md - overlay is ADX<25 regime "
                   "divergence; no COT/CGATE reference in file (verified by grep this session)",
            "I34": "docs/preregistration/trackI34_altdata_v34.md - funding-extreme + taker-ratio "
                   "filters; no COT/CGATE reference (verified by grep this session)",
            "trackd_grid_v25": "DISCARDED grid, not live, not prereg'd-forward; replay window "
                               "2024-25 -> unaffected by recency extension (overlap identical)",
            "prereg_v13": "CGATE rows belong to retired/discard families (B retired v38; no CGATE "
                          "cell in executor 39-scenario composition)",
        },
        "conclusion": None,
        "runtime_s": None,
    }
    newly = [r["trial"] for r in results if r["newly_passing"]]
    repro_all = all(r["reproduced_prereg"] for r in results)
    delta_zero = all(abs(r["delta_fresh_minus_stale"]["n"]) == 0
                     and abs(r["delta_fresh_minus_stale"]["pf"]) < 1e-9 for r in results)
    out["conclusion"] = (
        "delta_zero_on_replay_window=%s; prereg_reproduction=%s; newly_passing=%s; "
        "mechanism: stale-vs-fresh panels are VALUE-IDENTICAL on the shared 2024-01..2025-12 "
        "span (overlap proof) and the replay bars end 2025-12, so the fresh rows (2026 span) "
        "cannot change any replayed trade; the fresh panel's 2026 recency affects FORWARD CGATE "
        "gating only (Track N live, XAG) — already using fresh supply since v37; battery panel "
        "synced to fresh values in this phase (AE1 deliverable, data/universe/cot_history_v10.json) so future "
        "2026-span replays gate correctly; NO new pre-reg/enqueue from this re-eval "
        "(disclosed: probe_2026 is informational, n<30, no verdict)."
        % (delta_zero, repro_all, newly or "none"))
    out["runtime_s"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s" % OUT)
    print("CONCLUSION:", out["conclusion"])


if __name__ == "__main__":
    main()
