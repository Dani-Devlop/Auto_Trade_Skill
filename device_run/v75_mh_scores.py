#!/usr/bin/env python3
"""v75 MH2/MH3 — score the 28 od0 gate-passers with the v75 confluence layer
(advisory; G8 inline enforcement unchanged). Bounded."""
import json, pathlib, sys, time
import numpy as np
ROOT = pathlib.Path("/root/ats")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb
import v573_wa1_engine as wa
import v68_grid as gridmod
import v32_ghij_gates as vg
import entry_quality_v68 as eq
import v75_entry_quality as v75
from v70_dispatcher import adx14, ema, wilder_smooth, true_ranges, pct_rank_past

cache = json.loads((ROOT / "data/research/v75_pooled_rows.json").read_text())
ids = sorted(cache["rows"].keys())
cands = {}
for l in (ROOT / "data/knowledge/knowledge_candidates_v70.jsonl").read_text().splitlines():
    c = json.loads(l); cands[c["candidate_id"]] = c
out = []
for cid in ids:
    c = cands.get(cid)
    if c is None:
        continue
    sreg = gridmod.scen_of(c)
    s = wa._wa_load_series(c["symbol"], sreg["tf"])
    if s is None:
        continue
    # build tf bars from stored series (engine-exact resample already applied in s)
    bars = [[s["ts"][i], s["l"][i], s["h"][i], s["o"][i], s["c"][i]]
            for i in range(s["n"])]
    closes = [b[4] for b in bars]
    e50 = ema(closes, 50)[-1]
    adxs = adx14(bars)
    adx = adxs[-1] if adxs and adxs[-1] is not None else float("nan")
    adx_prev = adxs[-2] if len(adxs) > 1 and adxs[-2] is not None else float("nan")
    trs = true_ranges(bars)
    atrs = wilder_smooth(trs, 14) if trs else []
    atr = atrs[-1] if atrs else float("nan")
    ap = pct_rank_past(atrs, 250)
    for side in (1, -1):
        base = eq.score_entry(side=side, close=closes[-1], ema50=float(e50), adx=float(adx),
                              adx_prev=float(adx_prev), atr=float(atr),
                              atr_pctl=float(ap) if np.isfinite(ap) else 0.5,
                              session_q=0.6, d1_bias=0, is_fade=False)
        ref = v75.score_v75(base, bars, side, atr)
        out.append({"candidate_id": cid, "side": side, "eq_base": round(base, 4),
                    "eq_v75": round(ref, 4),
                    "demo_gate_045": ref >= 0.45, "live_gate_065": ref >= 0.65})
res = {"schema": "v75-mh-scores", "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "thresholds": {"demo": 0.45, "live": 0.65}, "advisory_only": True,
       "scores": sorted(out, key=lambda x: -x["eq_v75"])}
(ROOT / "data/research/v75_entry_scores.json").write_text(json.dumps(res, indent=1))
d = pathlib.Path("/root/forward_state/v70_dispatch"); d.mkdir(exist_ok=True)
(d / "entry_quality_v75.json").write_text(json.dumps(res, indent=1))
print("MH scores: cells=%d demo_pass=%d live_pass=%d" % (
    len(out), sum(1 for x in out if x["demo_gate_045"]), sum(1 for x in out if x["live_gate_065"])))
