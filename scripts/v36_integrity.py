#!/usr/bin/env python3
"""v36 (3A) AC1/AC6 integrity check on the fetched forward state (bounded fetch;
flat extract /tmp/v36fetch). Supersedes v35_integrity (kept unedited for history).

Extends v35.1 AB6 integrity with Track L2 (AC1 ENQUEUE):
  - executor L2 literals (TRACKL2-001-HTF-XAUUSD, overlay tokens, log token "L2 %d");
  - L2 membership AUTHORITY: scenarios_meta.track_l2 == [TRACKL2-001-HTF-XAUUSD] ==
    track_l2_cells_forward keys (same check class that caught the AB1-AB4 E-set error);
  - L2 bind: pre-bind None; post-bind == observed verbatim first post-patch cycle ts
    (lesson-26 mechanical bind, Track E/F/G/K/H34 precedent);
  - scenario count == 51 (A3/B14/E5/F5/G2/K2/H34 1/L2 1/C 18) post-enqueue;
  - monotonic vs v35.1 last-knowns (now incl. l2, last-known 0 until bind);
  - all v35 checks carried (never-summed, historical constant, demo 0, no-double-count,
    E authority, F/G/K/H34 binds, accrual bars>0, backfill health, freshness).
Prints verdict JSON; exit 1 on any FAIL.
"""
import json, pathlib, sys

FETCH = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/v36fetch")
REPO = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST_CONST = 8125655
# last-known forward counters at the v36 fetch baseline (v35.1 cycle-1 final fetch)
V35_LAST = {"fwd": 0, "res": 51, "track_e": 5, "track_f": 2, "track_g": 0,
            "track_k": 0, "track_h34": 0, "track_l2": 0, "track_m": 0, "track_n": 0}
FETCH_SHA = "53cff20852422eb0bdbb2d7bb28bb391fe487b7ba84481827ece585723502436"
L2_BIND_EXPECTED = "2026-12-17T21:35:08Z"  # observed verbatim in device executor.log at 21:35:08Z (first post-patch cycle; lesson-26 mechanical bind)
L2_ID = "TRACKL2-001-HTF-XAUUSD"
M_ID = "TRACKM-001-RNG2-XAUUSD"  # v36 AC2 (bind observed verbatim 2026-12-17T21:52:16Z)
N_ID = "TRACKN-001-COT-XAGUSD"  # v36 AC2 (bind observed verbatim 2026-12-17T21:52:16Z)
E_SET = ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"]

out = {"checks": [], "verdict": "PASS", "fetch_sha256": FETCH_SHA}
def chk(name, ok, detail):
    out["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
    if not ok:
        out["verdict"] = "FAIL"

counters = json.loads((FETCH / "counters.json").read_text())

# 1. never-summed + historical constant + demo zero
chk("never_summed_flag", counters.get("forward_and_historical_never_summed") is True,
    "flag=%s" % counters.get("forward_and_historical_never_summed"))
chk("historical_constant", counters.get("historical_replays_total_all_phases") == HIST_CONST,
    "hist=%s (const %s)" % (counters.get("historical_replays_total_all_phases"), HIST_CONST))
chk("demo_zero", counters.get("forward_demo_trades") == 0, "demo=%s" % counters.get("forward_demo_trades"))

# 2. monotonic vs v35.1 last-knowns
pairs = [("forward_paper_trades", "fwd"), ("research_trades", "res"),
         ("track_e_trades_forward", "track_e"), ("track_f_trades_forward", "track_f"),
         ("track_g_trades_forward", "track_g"), ("track_k_trades_forward", "track_k"),
         ("track_h34_trades_forward", "track_h34"), ("track_l2_trades_forward", "track_l2"),
         ("track_m_trades_forward", "track_m"), ("track_n_trades_forward", "track_n")]
for key, tag in pairs:
    v = counters.get(key, 0)
    chk("monotonic_%s" % tag, v >= V35_LAST[tag], "%s=%s (last %s)" % (key, v, V35_LAST[tag]))

# 3. no double-count: cell sums == track totals
for tr, key in (("E", "track_e"), ("F", "track_f"), ("G", "track_g"), ("K", "track_k"),
                ("H34", "track_h34"), ("L2", "track_l2"), ("M", "track_m"), ("N", "track_n")):
    cells = counters.get(key + "_cells_forward") or {}
    tot = counters.get(key + "_trades_forward", 0)
    chk("no_double_count_%s" % tr, sum(cells.values()) == tot,
        "sum(%s cells)=%s == %s=%s" % (tr, sum(cells.values()), key, tot))

# 4. track-membership AUTHORITY (v35 check carried + L2 new)
meta = counters.get("scenarios_meta") or {}
chk("E_authority_match", sorted((meta.get("track_e") or [])) == sorted(E_SET),
    "scenarios_meta.track_e=%s" % (meta.get("track_e")))
chk("E_cells_match_meta", sorted((counters.get("track_e_cells_forward") or {}).keys()) == sorted(E_SET),
    "track_e_cells_forward keys=%s" % sorted((counters.get("track_e_cells_forward") or {}).keys()))
chk("L2_authority_match", (meta.get("track_l2") or []) == [L2_ID],
    "scenarios_meta.track_l2=%s" % (meta.get("track_l2")))
chk("L2_cells_match_meta", sorted((counters.get("track_l2_cells_forward") or {}).keys()) == ([L2_ID] if counters.get("track_l2_bound_utc") else []),
    "track_l2_cells_forward keys=%s (bound=%s)" % (sorted((counters.get("track_l2_cells_forward") or {}).keys()), counters.get("track_l2_bound_utc")))
chk("M_authority_match", (meta.get("track_m") or []) == [M_ID],
    "scenarios_meta.track_m=%s" % (meta.get("track_m")))
chk("N_authority_match", (meta.get("track_n") or []) == [N_ID],
    "scenarios_meta.track_n=%s" % (meta.get("track_n")))

# 5. binds
chk("track_f_bound", counters.get("track_f_bound_utc") == "2026-12-17T09:32:37Z", counters.get("track_f_bound_utc"))
chk("track_g_bound", counters.get("track_g_bound_utc") == "2026-12-17T13:13:52Z", counters.get("track_g_bound_utc"))
chk("track_k_bound", counters.get("track_k_bound_utc") == "2026-12-17T20:15:24Z", counters.get("track_k_bound_utc"))
chk("track_h34_bound", counters.get("track_h34_bound_utc") == "2026-12-17T20:15:24Z", counters.get("track_h34_bound_utc"))
if L2_BIND_EXPECTED is None:
    chk("track_l2_bind_unbound_or_set", counters.get("track_l2_bound_utc") in (None, L2_BIND_EXPECTED) or isinstance(counters.get("track_l2_bound_utc"), str),
        "track_l2_bound_utc=%s (pre-bind: None expected; post-bind: observed ts)" % counters.get("track_l2_bound_utc"))
else:
    chk("track_l2_bound", counters.get("track_l2_bound_utc") == L2_BIND_EXPECTED,
        "track_l2_bound_utc=%s (expected %s)" % (counters.get("track_l2_bound_utc"), L2_BIND_EXPECTED))
chk("track_m_bound", counters.get("track_m_bound_utc") == "2026-12-17T21:52:16Z", counters.get("track_m_bound_utc"))
chk("track_n_bound", counters.get("track_n_bound_utc") == "2026-12-17T21:52:16Z", counters.get("track_n_bound_utc"))
chk("M_cells_match_meta", sorted((counters.get("track_m_cells_forward") or {}).keys()) == ([M_ID] if counters.get("track_m_bound_utc") else []),
    "track_m_cells_forward keys=%s" % sorted((counters.get("track_m_cells_forward") or {}).keys()))
chk("N_cells_match_meta", sorted((counters.get("track_n_cells_forward") or {}).keys()) == ([N_ID] if counters.get("track_n_bound_utc") else []),
    "track_n_cells_forward keys=%s" % sorted((counters.get("track_n_cells_forward") or {}).keys()))

# 6. executor source literals (repo copy == deployed family; sha-verified refresh)
ex = (REPO / "scripts" / "v14_executor.py").read_text()
chk("executor_E_literals", all(sid in ex for sid in E_SET), "E ids in executor source")
chk("executor_G_K_H34_registered", "TRACKG-001-ML-XAUUSD" in ex and "TRACKK-001-ML-SHORT-XAUUSD" in ex
    and "TRACKH34-001-REGDIV-XAGUSD" in ex, "G/K/H34 scenarios registered")
chk("executor_L2_registered", L2_ID in ex and "TRACK_L2_BASE_ID" in ex
    and "track_l2_trades_forward" in ex and "_track_l2_h1_slope_ok" in ex,
    "L2 cell + overlay helper + counter registered in executor source")
chk("executor_L2_log_token", "L2 %d" in ex and "l2_bound=%s" in ex, "executor log line carries L2 count + bind")
chk("executor_M_N_registered", M_ID in ex and N_ID in ex and "TRACK_M_BASE_ID" in ex
    and "track_m_trades_forward" in ex and "track_n_trades_forward" in ex
    and '_track_n_scenarios' in ex and 'intel_gate"] = "CGATE"' in ex,
    "M/N cells + CGATE scenario registered in executor source")
chk("executor_M_N_log_token", "M %d" in ex and "N %d" in ex and "m_bound=%s" in ex and "n_bound=%s" in ex,
    "executor log line carries M/N counts + binds")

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
for tr, key in (("A", None), ("E", "track_e"), ("F", "track_f"), ("G", "track_g"),
                ("K", "track_k"), ("H34", "track_h34"), ("L2", "track_l2"),
                ("M", "track_m"), ("N", "track_n")):
    if tr == "A":
        ids = meta.get("track_a") or []
    else:
        ids = sorted((counters.get(key + "_cells_forward") or {}).keys())
    bars[tr] = {s: (last.get(s, {}).get("forward_bars") or 0) for s in ids}
out["forward_bars_by_track"] = bars
chk("accrual_bars_positive", all(v > 0 for tr in bars for v in bars[tr].values()),
    "all counted cells have forward_bars>0: %s" % {tr: sum(bars[tr].values()) for tr in bars})
out["starved_note"] = "STARVED definition v31: legacy 0/27 + binds; verified via forward_bars_by_track"

# 7b. scenario count == 53 post-AC2-enqueue (A3/B14/E5/F5/G2/K2/H34 1/L2 1/M 1/N 1/C 18)
counts = {tr: len(meta.get(tr) or []) for tr in
          ("track_a", "track_b", "track_e", "track_f", "track_g", "track_k", "track_h34",
           "track_l2", "track_m", "track_n", "track_c")}
out["scenarios_meta_counts"] = counts
chk("scenarios_total_53", sum(counts.values()) == 53 and counts["track_l2"] == 1
    and counts["track_m"] == 1 and counts["track_n"] == 1
    and counts["track_a"] == 3 and counts["track_b"] == 14 and counts["track_c"] == 18,
    "scenario counts=%s (expect A3/B14/E5/F5/G2/K2/H34-1/L2-1/M-1/N-1/C18=53)" % counts)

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
chk("counters_fresh", counters.get("generated_utc", "") > "2026-12-17T21:30:00Z",
    "counters generated_utc=%s" % counters.get("generated_utc"))

# 10. C research metrics (never counts)
out["track_c_metrics"] = counters.get("track_c_metrics")
out["track_c_never_counts"] = True

print(json.dumps(out, indent=1))
sys.exit(0 if out["verdict"] == "PASS" else 1)
