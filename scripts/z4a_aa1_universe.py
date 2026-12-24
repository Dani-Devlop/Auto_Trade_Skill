#!/usr/bin/env python3
"""v53 AA1: extend the collector universe yahoo mapping for the backfilled
symbols (live tail going forward). Edits BOTH the live store
(/root/forward_state) and the repo mirror (/root/ats). Fail-closed on anchors."""
import json, pathlib, sys, shutil, time

ADD = {
    "GBPJPY=X": {"engine_symbol": "GBPJPY", "tfs": ["15m", "1h", "1d"],
                 "disclosure": "v53 AA1 (R161): FX pair for AS-003/CS cells; backfilled 2025-12-28..now, live tail continues"},
    "USDCAD=X": {"engine_symbol": "USDCAD", "tfs": ["1h", "1d"],
                 "disclosure": "v53 AA1 (R161): FX pair, h1 base for CS-001/002; backfilled, live tail continues"},
    "CADJPY=X": {"engine_symbol": "CADJPY", "tfs": ["15m", "1h", "1d"],
                 "disclosure": "v53 AA1 (R161): FX pair for CS-005..008; backfilled, live tail continues"},
    "USDCHF=X": {"engine_symbol": "USDCHF", "tfs": ["15m", "1h", "1d"],
                 "disclosure": "v53 AA1 (R161): FX pair for CS-014; backfilled, live tail continues"},
    "^N225": {"engine_symbol": "JPXJPY", "tfs": ["15m", "1h", "1d"],
              "disclosure": "v53 AA1 (R161): Nikkei 225 index for JPXJPY (CS-015..018); research series was HistData JPXJPY index M1 — same underlying index, source difference disclosed"},
}
EXTEND = {
    "AUDJPY=X": ["15m", "1h", "1d"],   # m5 already mapped
    "USDJPY=X": ["15m", "1d"],          # h1+m5 already mapped
    "ES=F": ["15m", "1d"],              # h1 already mapped (SPXUSD proxy)
}
for path in ("/root/forward_state/data/forward/v14_universe.json",
             "/root/ats/data/forward/v14_universe.json"):
    p = pathlib.Path(path)
    uni = json.loads(p.read_text())
    mp = uni["yahoo"]["mapping"]
    for tick, spec in ADD.items():
        if tick in mp:
            print("%s: %s already present (skip)" % (path, tick)); continue
        mp[tick] = dict(spec)
    for tick, tfs in EXTEND.items():
        if tick not in mp:
            print("FATAL: %s missing %s" % (path, tick)); sys.exit(3)
        cur = set(mp[tick]["tfs"]) | set(tfs)
        mp[tick]["tfs"] = sorted(cur)
    bak = p.with_suffix(".json.pre_v53aa1_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
    shutil.copy2(p, bak)
    tmp = p.with_suffix(".json.tmp"); tmp.write_text(json.dumps(uni, indent=1) + "\n"); tmp.replace(p)
    print("%s: mapping now %d tickers (backup %s)" % (path, len(mp), bak.name))
print("UNIVERSE_EXTENDED_OK")
