#!/usr/bin/env python3
"""v32.1 O3 integrity check on the fetched forward state (Bash-runnable, prints verdict JSON).

Checks (O3: monotonic, no double-count, STARVED, contexts intact, Track E bound):
 1. counters.json present + never-summed flag + historical constant 8,125,655.
 2. monotonic vs v31 T6 last known: fwd_paper >=0 (0), research >=51, track_e >=4.
 3. no double-count: per-track cell sums == track totals (E and F).
 4. cells_v14.jsonl parse + per-cell n for counted tracks; STARVED = registered cells with 0 forward bars.
 5. contexts intact: count context stores; m5 stores present (Track F).
 6. Track E bound: counters.track_e_note / executor source bind line; Track F bound ts.
Prints verdict; exit 1 on any FAIL.
"""
import json, pathlib, sys, gzip, io

FETCH = pathlib.Path("/tmp/v32fetch/data/forward")
REPO_STATE = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill/data/forward")
HIST_CONST = 8125655
V34_LAST = {"fwd": 0, "res": 51, "track_e": 5, "track_f": 2, "track_g": 0, "track_k": 0, "track_h34": 0}

out = {"checks": [], "verdict": "PASS"}
def chk(name, ok, detail):
    out["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
    if not ok:
        out["verdict"] = "FAIL"

counters = json.loads((FETCH / "counters.json").read_text())

# 1. never-summed + historical constant
chk("never_summed_flag", counters.get("forward_and_historical_never_summed") is True,
    "flag=%s" % counters.get("forward_and_historical_never_summed"))
hist = counters.get("historical_replays_total_all_phases")
chk("historical_constant", hist == HIST_CONST, "hist=%s (const %s)" % (hist, HIST_CONST))

# 2. monotonic vs v31 T6
fwd, res = counters.get("forward_paper_trades"), counters.get("research_trades")
te, tf = counters.get("track_e_trades_forward"), counters.get("track_f_trades_forward")
tg = counters.get("track_g_trades_forward", 0)
tk = counters.get("track_k_trades_forward", 0)
th = counters.get("track_h34_trades_forward", 0)
chk("monotonic_fwd", fwd >= V34_LAST["fwd"], "fwd=%s (last %s)" % (fwd, V34_LAST["fwd"]))
chk("monotonic_res", res >= V34_LAST["res"], "res=%s (last %s)" % (res, V34_LAST["res"]))
chk("monotonic_track_e", te >= V34_LAST["track_e"], "track_e=%s (last %s)" % (te, V34_LAST["track_e"]))
chk("monotonic_track_f", tf >= V34_LAST["track_f"], "track_f=%s (last %s)" % (tf, V34_LAST["track_f"]))
chk("monotonic_track_g", tg >= V34_LAST["track_g"], "track_g=%s (last %s)" % (tg, V34_LAST["track_g"]))
chk("monotonic_track_k", tk >= V34_LAST["track_k"], "track_k=%s (last %s)" % (tk, V34_LAST["track_k"]))
chk("monotonic_track_h34", th >= V34_LAST["track_h34"], "track_h34=%s (last %s)" % (th, V34_LAST["track_h34"]))

# 3. no double-count: cell sums == totals
te_cells = counters.get("track_e_cells_forward") or {}
tf_cells = counters.get("track_f_cells_forward") or {}
tg_cells = counters.get("track_g_cells_forward") or {}
tk_cells = counters.get("track_k_cells_forward") or {}
th_cells = counters.get("track_h34_cells_forward") or {}
chk("no_double_count_E", sum(te_cells.values()) == te,
    "sum(E cells)=%s == track_e_trades_forward=%s" % (sum(te_cells.values()), te))
chk("no_double_count_F", sum(tf_cells.values()) == tf,
    "sum(F cells)=%s == track_f_trades_forward=%s" % (sum(tf_cells.values()), tf))
chk("no_double_count_G", sum(tg_cells.values()) == tg,
    "sum(G cells)=%s == track_g_trades_forward=%s" % (sum(tg_cells.values()), tg))
chk("no_double_count_K", sum(tk_cells.values()) == tk,
    "sum(K cells)=%s == track_k_trades_forward=%s" % (sum(tk_cells.values()), tk))
chk("no_double_count_H34", sum(th_cells.values()) == th,
    "sum(H34 cells)=%s == track_h34_trades_forward=%s" % (sum(th_cells.values()), th))

# 4. cells tail parse + STARVED
cells = []
with open(FETCH / "cells_v14.jsonl", "rb") as fh:
    fh.seek(0, 2); size = fh.tell(); fh.seek(max(0, size - 2_000_000))
    for line in fh.read().decode("utf-8", "replace").splitlines()[1:]:
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except Exception:
            continue
        cells.append(r)
last_by_scen = {}
for r in cells:
    sc = r.get("scenario")
    if sc:
        last_by_scen[sc] = r
reg_ab = [s for s in last_by_scen if s.startswith("V10-") and s not in te_cells and s not in tf_cells and s not in tg_cells and s not in tk_cells and s not in th_cells]
starved_ab = [s for s in reg_ab if (last_by_scen[s].get("forward_bars") or 0) == 0]
starved_e = [s for s in te_cells if (last_by_scen.get(s, {}).get("forward_bars") or 0) == 0 and te_cells[s] == 0]
fwd_bars_f = {s: (last_by_scen.get(s, {}).get("forward_bars") or 0) for s in tf_cells}
starved_f = [s for s, b in fwd_bars_f.items() if b == 0]
out["registered_cells_seen"] = {"ab": len(reg_ab), "e": len(te_cells), "f": len(tf_cells)}
out["starved"] = {"ab": starved_ab, "e": starved_e, "f": starved_f,
                  "legacy_note": "v31 framing: legacy 0/17 + E 5/5 + F 5/5 = 0/27"}
chk("starved_0_of_27", not starved_ab and not starved_e and not starved_f,
    "starved AB=%s E=%s F=%s (F fwd bars per cell: %s)" % (len(starved_ab), len(starved_e), len(starved_f), fwd_bars_f))

# E per-cell n
out["track_e_cells_n"] = {s: last_by_scen.get(s, {}).get("n", 0) for s in te_cells}
out["track_f_cells_n"] = {s: last_by_scen.get(s, {}).get("n", 0) for s in tf_cells}
out["track_g_cells_n"] = {s: last_by_scen.get(s, {}).get("n", 0) for s in tg_cells}
out["track_g_fwd_bars"] = {s: (last_by_scen.get(s, {}).get("forward_bars") or 0) for s in tg_cells}
out["track_k_cells_n"] = {s: last_by_scen.get(s, {}).get("n", 0) for s in tk_cells}
out["track_h34_cells_n"] = {s: last_by_scen.get(s, {}).get("n", 0) for s in th_cells}
out["track_k_fwd_bars"] = {s: (last_by_scen.get(s, {}).get("forward_bars") or 0) for s in tk_cells}
out["track_h34_fwd_bars"] = {s: (last_by_scen.get(s, {}).get("forward_bars") or 0) for s in th_cells}

# 5. contexts intact
ctx = FETCH / "context"
ctx_files = sorted(p.name for p in ctx.glob("*")) if ctx.is_dir() else []
m5_ctx = [c for c in ctx_files if "_m5_" in c]
out["context_stores"] = len(ctx_files)
out["m5_context_stores"] = len(m5_ctx)
chk("contexts_intact", len(ctx_files) >= 25 and len(m5_ctx) >= 5,
    "context stores=%d (m5=%d); v31: 30 incl 5 m5" % (len(ctx_files), len(m5_ctx)))
empty_ctx = [c for c in ctx_files if (ctx / c).stat().st_size == 0]
chk("no_empty_context", not empty_ctx, "empty=%s" % empty_ctx)

# 6. binds
out["track_f_bound_utc"] = counters.get("track_f_bound_utc")
out["track_e_bound_note"] = counters.get("track_e_note", "")[:120]
chk("track_f_bound", counters.get("track_f_bound_utc") == "2026-12-17T09:32:37Z",
    "bound=%s" % counters.get("track_f_bound_utc"))
out["track_g_bound_utc"] = counters.get("track_g_bound_utc")
chk("track_g_bound", counters.get("track_g_bound_utc") == "2026-12-17T13:13:52Z",
    "bound=%s" % counters.get("track_g_bound_utc"))
out["track_k_bound_utc"] = counters.get("track_k_bound_utc")
chk("track_k_bound", counters.get("track_k_bound_utc") == "2026-12-17T20:15:24Z",
    "bound=%s" % counters.get("track_k_bound_utc"))
out["track_h34_bound_utc"] = counters.get("track_h34_bound_utc")
chk("track_h34_bound", counters.get("track_h34_bound_utc") == "2026-12-17T20:15:24Z",
    "bound=%s" % counters.get("track_h34_bound_utc"))

# C research metrics (never counts)
out["track_c_metrics"] = counters.get("track_c_metrics")

# verify Track E bind in executor source (repo copy == device copy, sha checked earlier)
ex = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill/scripts/v14_executor.py").read_text()
chk("track_e_own_start_in_code", "TRACK_E_FORWARD_START_UTC" in ex and "2026-12-16" in ex,
    "TRACK_E_FORWARD_START_UTC present with 2026-12-16 bind")
chk("track_f_own_start_in_code", 'TRACK_F_FORWARD_START_UTC = "2026-12-17T09:32:37Z"' in ex,
    "TRACK_F bind literal present")
chk("track_g_own_start_in_code", 'TRACK_G_FORWARD_START_UTC = "2026-12-17T13:13:52Z"' in ex,
    "TRACK_G bind literal present")
chk("track_g_scenarios_registered", "TRACKG-001-ML-XAUUSD" in ex and "TRACKG-002-ML-XAGUSD" in ex,
    "Track G scenarios in executor registry")
chk("track_k_bound_in_code", 'TRACK_K_FORWARD_START_UTC = "2026-12-17T20:15:24Z"' in ex,
    "TRACK_K bind literal present")
chk("track_h34_bound_in_code", 'TRACK_H34_FORWARD_START_UTC = "2026-12-17T20:15:24Z"' in ex,
    "TRACK_H34 bind literal present")
chk("track_k_h34_registered", "TRACKK-001-ML-SHORT-XAUUSD" in ex and "TRACKH34-001-REGDIV-XAGUSD" in ex,
    "Track K/H34 scenarios in executor registry")

print(json.dumps(out, indent=1))
sys.exit(0 if out["verdict"] == "PASS" else 1)
