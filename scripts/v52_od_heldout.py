#!/usr/bin/env python3
"""PHASE 5A (v52) OD0-OD2 — HISTORICAL WALK-FORWARD HELD-OUT for ALL bound tracks.

Sandbox-side (R101/R143): read-only over data/; no counters touch; diagnostic
(R10/R24/R25); never summed with forward or the 8,125,655 historical replays.

Method (frozen BEFORE run, committed in prereg v52_od_prereg.md):
  - universe: DISTINCT base sids of every bound track spec
    (data/preregistration/track*_cells_v*.json) => N sids (mechanical count).
  - engine: EXACT v35 AB1 path (registry_v10 + v10_battery.load_series_cached +
    indicators + v32 run_rows + CostEngine) — engine-exact rows, ts-sorted.
  - R199 split: T = entry-ts at ceil(0.70*N) (train ts<T, eval ts>=T);
    purge=embargo=0 trade-level (declared; sparse-trade cells, disclosed);
    'evaluable' requires N>=30 AND n_eval>=10 else 'insufficient' (honest).
  - metrics per cell: eval wr/pf/exp_R/dd_pct_at_rung (g1.pool_metrics
    conventions, cost-incl).
  - OD2 rank: eval exp_R desc, dd asc; PASS-list = eval pf>=1.5 AND exp_R>0
    AND dd<=15 (B6 bar on held-out window) — expected HONEST ZERO per carried
    state; fail-list verbatim.
  - Special coverage (disclosed, not re-replayed):
      GC (book strategy BKE-div5-AVAXUSDT) — SG1 OOS rows reused verbatim
        (data/battery/v47c_sg1_book_mine.json, sha16-pinned prereg);
      G/K meta cells — v35 AB1 fold artifact reused verbatim
        (data/battery/v35_ab1_walkforward.json);
      BE1/DA/DB/CS/etc spec cells — covered via their base sids here.
Output: data/battery/v52_od_heldout.json
"""
import glob
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb          # noqa: E402
import v32_ghij_gates as vg       # noqa: E402
import v27_b1_tracke_gate as g1   # noqa: E402

OUT = ROOT / "data" / "battery" / "v52_od_heldout.json"
REG = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
FAMS = {f["family_id"]: f for f in REG["families"]}
SCENS = {s["id"]: s for s in REG["scenarios"]}

CACHE = {"series": {}, "rows": {}}
SPLIT_FRAC = 0.70
MIN_N_TOTAL = 30
MIN_N_EVAL = 10


def log(msg):
    print("%s %s" % (time.strftime("%Y-%m-%dT%H:%M:%SZ"), msg), flush=True)


def registry_rows(sid):
    """Engine-exact full-history rows (ts-sorted), cached per sid."""
    if sid in CACHE["rows"]:
        return CACHE["rows"][sid]
    sreg = dict(SCENS[sid])
    fam = FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    s = vb.load_series_cached(sreg["symbol"], sreg["tf"], CACHE["series"])
    if s is None:
        raise RuntimeError("series missing for %s (%s %s)"
                           % (sid, sreg["symbol"], sreg["tf"]))
    ind = vb.indicators(s)
    rows, _d, _sig, _ind = vg.run_rows(s, sreg, vb.CostEngine(), ind)
    rows = sorted(rows, key=lambda r: r[0])
    CACHE["rows"][sid] = rows
    return rows


def metrics(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def r199_split(rows):
    n = len(rows)
    cut = int(np.ceil(n * SPLIT_FRAC))
    T = rows[cut][0] if n > cut else None
    train = rows[:cut]
    ev = rows[cut:]
    return T, train, ev


def main():
    t0 = time.time()
    # 1) enumerate bound-track spec cells
    spec_files = sorted(glob.glob(str(ROOT / "data" / "preregistration" / "track*_cells_v*.json")))
    cells = []
    sid_set = {}
    for p in spec_files:
        try:
            spec = json.loads(pathlib.Path(p).read_text())
        except Exception as e:
            cells.append({"spec": pathlib.Path(p).name, "error": repr(e)[:100]})
            continue
        track = pathlib.Path(p).name.split("_")[0].replace("track", "").upper()
        for c in (spec.get("cells") or []):
            sid = c.get("base_sid") or c.get("sid") or c.get("scenario")
            cells.append({"spec": pathlib.Path(p).name, "track": track,
                          "cell_id": c.get("id"), "base_sid": sid})
            if sid:
                sid_set.setdefault(sid, []).append(track)
    sids = sorted(sid_set)
    log("bound specs=%d cells=%d distinct sids=%d" % (len(spec_files), len(cells), len(sids)))

    out = {"schema": "v52-od-heldout",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "OD0-OD2 historical walk-forward held-out (R199), diagnostic-only",
           "frozen": {"split_frac": SPLIT_FRAC, "purge": 0, "embargo": 0,
                      "min_n_total": MIN_N_TOTAL, "min_n_eval": MIN_N_EVAL,
                      "pass_bar": "eval pf>=1.5 AND exp_R>0 AND dd<=15 (B6 on held-out)"},
           "coverage": {"spec_files": len(spec_files), "cells": len(cells),
                        "distinct_sids": len(sids),
                        "special": ["GC via SG1 OOS rows (BKE-div5-AVAXUSDT)",
                                    "G/K meta via v35 fold artifact"]},
           "sids": [], "cells": [], "special": {}, "rank": [], "fail_list": [],
           "pass_list": [], "summary": {}}

    # 2) replay each sid + R199 split
    for i, sid in enumerate(sids):
        try:
            rows = registry_rows(sid)
            n = len(rows)
            sym = SCENS[sid].get("symbol")
            if n < MIN_N_TOTAL:
                out["sids"].append({"sid": sid, "symbol": sym, "n_total": n,
                                    "status": "insufficient (<30)"})
                continue
            T, train, ev = r199_split(rows)
            mtr = metrics(train)
            mev = metrics(ev)
            row = {"sid": sid, "symbol": sym,
                   "family_id": SCENS[sid].get("family_id"),
                   "tracks": sorted(set(sid_set[sid])),
                   "n_total": n, "n_train": len(train), "n_eval": len(ev),
                   "split_ts_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(T)),
                   "train": mtr, "eval": mev,
                   "status": "evaluable" if len(ev) >= MIN_N_EVAL else
                             ("evaluable-thin" if len(ev) >= 5 else "insufficient-eval")}
            out["sids"].append(row)
        except Exception as e:  # noqa: BLE001
            out["sids"].append({"sid": sid, "error": "%s: %s"
                                % (type(e).__name__, str(e)[:140])})
            log("sid %s ERROR %s" % (sid, str(e)[:80]))
        if (i + 1) % 10 == 0:
            log("progress %d/%d (%.0fs)" % (i + 1, len(sids), time.time() - t0))

    # 3) special coverage (verbatim reuse, no re-replay)
    try:
        sg1 = json.loads((ROOT / "data" / "battery" / "v47c_sg1_book_mine.json").read_text())
        gc = [r for r in sg1["results"] if r["id"] == "BKE-div5-AVAXUSDT"]
        out["special"]["GC_book_BKE-div5-AVAXUSDT"] = {
            "source": "v47c_sg1_book_mine.json (prereg sha16 %s)" % sg1.get("prereg_sha16"),
            "rows": gc,
        }
    except Exception as e:
        out["special"]["GC_book_BKE-div5-AVAXUSDT"] = {"error": repr(e)[:120]}
    try:
        v35 = json.loads((ROOT / "data/battery/v35_ab1_walkforward.json").read_text())
        out["special"]["G_K_meta_v35_folds"] = {
            "source": "v35_ab1_walkforward.json generated %s" % v35.get("generated_utc"),
            "track_summary": v35.get("track_summary"),
        }
    except Exception as e:
        out["special"]["G_K_meta_v35_folds"] = {"error": repr(e)[:120]}

    # 4) OD2 rank + honest pass/fail lists (evaluable rows only)
    ev_rows = [r for r in out["sids"] if r.get("eval")]
    ev_rows.sort(key=lambda r: (-(r["eval"].get("exp_R") or -9),
                                (r["eval"].get("dd_pct_at_rung") or 99)))
    for r in ev_rows:
        e = r["eval"]
        passed = (e.get("pf") or 0) >= 1.5 and (e.get("exp_R") or -1) > 0 \
                 and (e.get("dd_pct_at_rung") or 99) <= 15
        entry = {"sid": r["sid"], "symbol": r["symbol"], "tracks": r["tracks"],
                 "n_eval": e.get("n"), "wr": e.get("wr"), "pf": e.get("pf"),
                 "exp_R": e.get("exp_R"), "dd": e.get("dd_pct_at_rung"),
                 "verdict": "PASS-heldout" if passed else "FAIL-heldout",
                 "fails": [] if passed else
                 [c for c, ok in (("eval.pf<1.5", (e.get("pf") or 0) >= 1.5),
                                  ("eval.expR<=0", (e.get("exp_R") or -1) > 0),
                                  ("eval.dd>15", (e.get("dd_pct_at_rung") or 99) <= 15))
                  if not ok]}
        if passed:
            out["pass_list"].append(entry)
        else:
            out["fail_list"].append(entry)
    out["rank"] = [{"sid": r["sid"], "exp_R": r["eval"].get("exp_R"),
                    "pf": r["eval"].get("pf"), "dd": r["eval"].get("dd_pct_at_rung"),
                    "n_eval": r["eval"].get("n")} for r in ev_rows[:20]]
    out["summary"] = {
        "sids_total": len(sids),
        "evaluable": len(ev_rows),
        "insufficient": len([r for r in out["sids"] if r.get("status", "").startswith("insufficient")]),
        "errors": len([r for r in out["sids"] if r.get("error")]),
        "heldout_pass": len(out["pass_list"]),
        "heldout_fail": len(out["fail_list"]),
        "honest_note": "expected HONEST ZERO on held-out B6 bar per carried pass-set=0; "
                       "any PASS here would contradict forward gates and must be "
                       "reconciled, never celebrated",
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs) evaluable=%d pass=%d fail=%d"
        % (OUT, time.time() - t0, len(ev_rows), len(out["pass_list"]), len(out["fail_list"])))


if __name__ == "__main__":
    main()
