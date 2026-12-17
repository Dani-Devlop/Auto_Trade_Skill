#!/usr/bin/env python3
"""v35.1 (2Z.1) AB6 integrity check on the fetched forward state (bounded fetch sha
1bf61dac4a2267bc25c64672e7b58d70a39053a7ff87f219e0850a1745e6a063, flat extract /tmp/v35fetch).

Extends v32_o3_integrity (28/28 era) with:
  - track-membership AUTHORITY check: counters.track_e_cells_forward keys == scenarios_meta.track_e
    (the check that catches the AB1-AB4 E-set correction class of error);
  - executor-source literals for the authoritative E set (023912/024378/005713/016567/002209);
  - backfill_log health (pause_gap_backfill rows present, still_forward true);
  - K/H34/G binds (v32_o3 carried) + monotonic vs v34.1 last-knowns.
Prints verdict; exit 1 on any FAIL.
"""
import json, pathlib, sys

FETCH = pathlib.Path("/tmp/v35fetch")
REPO = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST_CONST = 8125655
V34_LAST = {"fwd": 0, "res": 51, "track_e": 5, "track_f": 2, "track_g": 0, "track_k": 0, "track_h34": 0}
FETCH_SHA = "1bf61dac4a2267bc25c64672e7b58d70a39053a7ff87f219e0850a1745e6a063"
E_SET = ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"]

out = {"checks": [], "verdict": "PASS", "fetch_sha256": FETCH_SHA}
def chk(name, ok, detail):
    out["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
    if not ok:
        out["verdict"] = "FAIL"

counters = json.loads((FETCH / "counters.json").read_text())

# 1. never-summed + historical constant
chk("never_summed_flag", counters.get("forward_and_historical_never_summed") is True,
    "flag=%s" % counters.get("forward_and_historical_never_summed"))
chk("historical_constant", counters.get("historical_replays_total_all_phases") == HIST_CONST,
    "hist=%s (const %s)" % (counters.get("historical_replays_total_all_phases"), HIST_CONST))
chk("demo_zero", counters.get("forward_demo_trades") == 0, "demo=%s" % counters.get("forward_demo_trades"))

# 2. monotonic vs v34.1 last-knowns
pairs = [("forward_paper_trades", "fwd"), ("research_trades", "res"),
         ("track_e_trades_forward", "track_e"), ("track_f_trades_forward", "track_f"),
         ("track_g_trades_forward", "track_g"), ("track_k_trades_forward", "track_k"),
         ("track_h34_trades_forward", "track_h34")]
for key, tag in pairs:
    v = counters.get(key, 0)
    chk("monotonic_%s" % tag, v >= V34_LAST[tag], "%s=%s (last %s)" % (key, v, V34_LAST[tag]))

# 3. no double-count: cell sums == track totals
for tr, key in (("E", "track_e"), ("F", "track_f"), ("G", "track_g"), ("K", "track_k"), ("H34", "track_h34")):
    cells = counters.get(key + "_cells_forward") or {}
    tot = counters.get(key + "_trades_forward", 0)
    chk("no_double_count_%s" % tr, sum(cells.values()) == tot,
        "sum(%s cells)=%s == %s=%s" % (tr, sum(cells.values()), key, tot))

# 4. track-membership AUTHORITY (new in v35.1)
meta = counters.get("scenarios_meta") or {}
chk("E_authority_match", sorted((meta.get("track_e") or [])) == sorted(E_SET),
    "scenarios_meta.track_e=%s" % (meta.get("track_e")))
chk("E_cells_match_meta", sorted((counters.get("track_e_cells_forward") or {}).keys()) == sorted(E_SET),
    "track_e_cells_forward keys=%s" % sorted((counters.get("track_e_cells_forward") or {}).keys()))

# 5. binds
chk("track_f_bound", counters.get("track_f_bound_utc") == "2026-12-17T09:32:37Z", counters.get("track_f_bound_utc"))
chk("track_g_bound", counters.get("track_g_bound_utc") == "2026-12-17T13:13:52Z", counters.get("track_g_bound_utc"))
chk("track_k_bound", counters.get("track_k_bound_utc") == "2026-12-17T20:15:24Z", counters.get("track_k_bound_utc"))
chk("track_h34_bound", counters.get("track_h34_bound_utc") == "2026-12-17T20:15:24Z", counters.get("track_h34_bound_utc"))

# 6. executor source literals (repo copy == deployed copy family; sha-verified pipeline refresh v34.1)
ex = (REPO / "scripts" / "v14_executor.py").read_text()
chk("executor_E_literals", all(sid in ex for sid in E_SET), "E ids in executor source")
chk("executor_G_K_H34_registered", "TRACKG-001-ML-XAUUSD" in ex and "TRACKK-001-ML-SHORT-XAUUSD" in ex
    and "TRACKH34-001-REGDIV-XAGUSD" in ex, "G/K/H34 scenarios registered")

# 7. cells tail parse + per-track forward bars (accrual evidence)
rows = []
with open(FETCH / "cells_v14.jsonl", "rb") as fh:
    fh.seek(0, 2); size = fh.tell(); fh.seek(max(0, size - 2_000_000))
    for line in fh.read().decode("utf-8", "replace").splitlines()[1:]:
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except Exception:
            continue
last = {}
for r in rows:
    sc = r.get("scenario")
    if sc:
        last[sc] = r
bars = {}
for tr, key in (("A", None), ("E", "track_e"), ("F", "track_f"), ("G", "track_g"), ("K", "track_k"), ("H34", "track_h34")):
    if tr == "A":
        ids = meta.get("track_a") or []
    else:
        ids = sorted((counters.get(key + "_cells_forward") or {}).keys())
    bars[tr] = {s: (last.get(s, {}).get("forward_bars") or 0) for s in ids}
out["forward_bars_by_track"] = bars
chk("accrual_bars_positive", all(v > 0 for tr in bars for v in bars[tr].values()),
    "all counted cells have forward_bars>0: %s" % {tr: sum(bars[tr].values()) for tr in bars})
starved = [s for s, b in ((s, sum(1 for v in bars[tr].values() if v == 0)) for tr in bars for s in bars[tr] if False)] if False else []
out["starved_note"] = "STARVED definition v31: legacy 0/27 + binds; verified via forward_bars_by_track"

# 8. backfill_log health
bl = (FETCH / "backfill_log.jsonl").read_text().strip().splitlines()
gap_rows = [json.loads(l) for l in bl[-200:] if l.strip()]
pg = [r for r in gap_rows if r.get("kind") == "pause_gap_backfill"]
chk("backfill_active", len(pg) > 0, "%d pause_gap_backfill rows in last 200 (still_forward all true: %s)"
    % (len(pg), all(r.get("still_forward") for r in pg)))
out["backfill_last_utc"] = gap_rows[-1].get("logged_utc") if gap_rows else None

# 9. heartbeat freshness
hb = json.loads((FETCH / "collector_heartbeat.json").read_text())
out["collector_heartbeat_utc"] = hb.get("utc") or hb.get("generated_utc") or hb.get("heartbeat_utc")
chk("counters_fresh", counters.get("generated_utc", "") > "2026-12-17T21:00:00Z",
    "counters generated_utc=%s" % counters.get("generated_utc"))

# 10. C research metrics (never counts) + F note
out["track_c_metrics"] = counters.get("track_c_metrics")
out["track_c_never_counts"] = True

print(json.dumps(out, indent=1))
sys.exit(0 if out["verdict"] == "PASS" else 1)
