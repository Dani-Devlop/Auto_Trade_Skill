#!/usr/bin/env python3
"""v70.1 NB2 — DROUGHT A/B PER SILENT KLASS ON THE LIVE WINDOW (R251).

Classifies, per registry cell, WHY a cell has not produced forward signals in
the live window — A/B by stage (honest, no fabricated signals):

  STAGE0 primitive-only:   raw entry-condition bars in the window
  STAGE1 +masks(+cost):    dirr != 0 after vb.apply_masks (session/regime/d1)
  STAGE2 emitted:          FORWARD_SIGNAL lines actually written by the engine

Verdict per cell:
  SETUP_RARITY      STAGE0 == 0 (no raw setup bars in window — engine inert by
                    design; feeds repair ladder as occurrence-starved)
  FILTER_GATED      STAGE0 > 0 and STAGE1 == 0 (masks/cost kill every setup —
                    feeds repair: mask variant / session widening candidates)
  EMITTING          STAGE1 > 0 (engine emits; downstream = dispatcher gates)
  DATA_STALE        series static-only (hist_end old) — data gap, not strategy
  D1_MISSING        bias_d1 cell without a usable d1 series (skipped honestly)

Usage (device):
  python3 scripts/v701_drought_ab.py [--window-days 7]
Output: /root/forward_state/v70_dispatch/drought_ab.json + stdout table.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v701_forward_engine as eng  # noqa: E402

OUT = eng.DISP / "drought_ab.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--window-days", type=int, default=7)
    a = ap.parse_args()
    al = eng.load_json(eng.ALLOW_V2, {})
    entries = al.get("entries") or []
    if not entries:
        print(json.dumps({"fatal": "allowlist_v2_missing_or_empty"}))
        return 1
    now = int(time.time())
    win_start = now - a.window_days * 86400
    rows = []
    agg = {}
    src_report = {}
    for e in entries:
        rec = {"klass": e["klass"], "symbol": e["symbol"], "rung": e["rung"],
               "source": e["source"]}
        try:
            import v68_repair_ladder as rl
            sreg = rl.scen_of(e["base"], e["symbol"])
            if sreg is None:
                rec.update({"verdict": "SCEN_ERR", "err": "base_missing"})
                rows.append(rec)
                continue
            rung = e.get("rung") or "base"
            scen = sreg
            if rung != "base":
                for name, _d, v in rl.variants(sreg):
                    if name == rung:
                        scen = v
                        break
            s, why = eng.build_series(e["symbol"], scen["tf"], src_report)
            if s is None or not s.get("n"):
                rec.update({"verdict": "DATA_MISSING", "err": why})
                rows.append(rec)
                continue
            ts = s["ts"]
            wmask = ts >= win_start
            nw = int(wmask.sum())
            if nw == 0:
                rec.update({"verdict": "DATA_STALE",
                            "hist_end": int(ts[-1]), "window_bars": 0})
                rows.append(rec)
                continue
            ind = eng.vb.indicators(s)
            P = dict(scen["params"]); P["_tf"] = scen["tf"]
            fn = eng.prim.PRIMITIVES[scen["primitive"]]
            sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
            if sig is None:
                rec.update({"verdict": "PRIMITIVE_NONE", "window_bars": nw})
                rows.append(rec)
                continue
            sig.setdefault("flags", {})["primitive"] = scen["primitive"]
            # STAGE0: raw entry bars in window (side from sig convention:
            # apply_masks decides direction; primitive signal presence = any
            # nonzero entry structure; use dirr w/ neutral masks for raw side)
            raw = np.zeros(s["n"], dtype=np.int8)
            for k in ("long", "short"):
                arr = sig.get(k)
                if arr is not None:
                    raw[np.nonzero(arr)[0]] = 1 if k == "long" else -1
            if not raw.any():
                # fallback: mask stage is the arbiter (primitive emits via
                # stop/bias structures) -> STAGE0 == STAGE1 by construction
                raw = None
            bias, bwhy = eng.d1_bias(s, scen, ind, src_report)
            if bias is None:
                rec.update({"verdict": "D1_MISSING", "err": bwhy,
                            "window_bars": nw})
                rows.append(rec)
                continue
            dirr = eng.vb.apply_masks(s, scen, sig, ind, eng.vb.CostEngine(),
                                      bias).astype(np.int8)
            n1 = int((dirr[wmask] != 0).sum())
            if raw is not None:
                n0 = int((raw[wmask] != 0).sum())
            else:
                n0 = n1
            emitted = eng.load_json(eng.EMITTED, {"keys": []})
            prefix = "%s|%s|" % (e["klass"], e["symbol"])
            n2 = sum(1 for k in emitted.get("keys", []) if k.startswith(prefix))
            if n0 == 0:
                verdict = "SETUP_RARITY"
            elif n1 == 0:
                verdict = "FILTER_GATED"
            else:
                verdict = "EMITTING"
            rec.update({"verdict": verdict, "window_bars": nw,
                        "stage0_raw": n0, "stage1_masks": n1,
                        "stage2_emitted_keys": n2, "freshest": int(ts[-1])})
        except Exception as ex:  # noqa: BLE001
            rec.update({"verdict": "EXC_%s" % type(ex).__name__,
                        "err": str(ex)[:120]})
        rows.append(rec)
    for r in rows:
        v = r["verdict"]
        agg[v] = agg.get(v, 0) + 1
    out = {
        "schema": "v70-drought-ab",
        "utc": time.strftime("%FT%TZ", time.gmtime()),
        "window_days": a.window_days,
        "window_start_utc": time.strftime("%FT%TZ", time.gmtime(win_start)),
        "aggregate": agg,
        "rows": rows,
        "note": "R251: honest per-stage attribution; SETUP_RARITY/FILTER_GATED "
                "feed the repair ladder (R242) and mask-variant candidates; "
                "EMITTING cells are downstream of the engine (dispatcher gates); "
                "no fabricated signals anywhere",
    }
    eng.DISP.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"aggregate": agg, "out": str(OUT)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
