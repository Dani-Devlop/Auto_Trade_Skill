#!/usr/bin/env python3
"""v70.1 NB1 — FORWARD SIGNAL ENGINE (R258 emission-locus fix, additive).

Evaluates EVERY proven paper-registry cell (v70_paper_allowlist_v2.json: v68
ladder promotions + v70 ME promotions + P7 pass-set) on each NEW COMPLETED bar
(R220) using the ENGINE-EXACT path the miners ran (vb.indicators ->
primitive -> vb.apply_masks; entry_once day-dedup replicated from replay_fast;
250-bar warm guard; NO retune, NO fabricated signals).

Series per (symbol, tf) = engine-exact static histdata (vb.load_series) +
device forward extension (broker wire M1_<SYM>.csv + collector bars stores +
live bridge M1 top-up), deduped, resampled m1->m5/m15/h1 (left-closed UTC
buckets, identical aggregation rule to committed precedents), completed bars
only. d1-bias cells need a d1 series; missing => cell SKIPPED with disclosed
counter (never emit with altered engine semantics).

EMITS schema-compatible FORWARD_SIGNAL lines (same fields as
v14_executor._v45_shadow_emit) to BOTH loci:
  LEGACY  /root/forward_state/data/forward/shadow/signals_inbox.jsonl
  FRESH   /root/forward_state/v70_dispatch/engine_inbox.jsonl
Dedup keys + last_emitted_ts per cell in v70_dispatch/engine_state.json;
first run initializes last_emitted_ts to the newest completed bar per cell
(only-future mode; no historical backfill flood). Stale bars missed during
downtime are emitted (G5 stale-skip records them verbatim at dispatch) and
counted as disclosed downtime events.

NEVER places orders; only 15557 DATA verbs (PING/SYMBOLINFO/M1). Refuses to
start (rc=7) if any order-enabling env var is set (V8 guard). No scheduled
tasks (R97): loop mode is a supervised child, --hours bounded self-exit.

Usage:
  python3 scripts/v701_forward_engine.py --once
  python3 scripts/v701_forward_engine.py --loop --cycle-seconds 60 --hours 16
"""
from __future__ import annotations

import argparse
import glob
import gzip
import json
import os
import pathlib
import sys
import time

import numpy as np

CODE_ROOT = pathlib.Path(os.environ.get("ATS_CODE_ROOT", "/root/ats"))
FWD = pathlib.Path(os.environ.get("ATS_FWD_ROOT", "/root/forward_state"))
DISP = FWD / "v70_dispatch"
LOGD = FWD / "logs"
ALLOW_V2 = CODE_ROOT / "data" / "universe" / "v70_paper_allowlist_v2.json"
WIRE_DIR = FWD / "data" / "forward" / "broker" / "wire"
BARS_DIR = FWD / "data" / "forward" / "bars"
LEGACY_INBOX = FWD / "data" / "forward" / "shadow" / "signals_inbox.jsonl"
FRESH_INBOX = DISP / "engine_inbox.jsonl"
STATE = DISP / "engine_state.json"
EMITTED = DISP / "engine_emitted.json"

BANNED_ENV = ("ATS_ALLOW_ORDERS", "ATS_FORCE_ORDERS", "ATS_REAL_DEMO",
              "ATS_CONNECT_LIVE", "ATS_CONNECT_MT5", "ATS_ALLOW_REAL_ORDERS")

TF_SECONDS = {"m1": 60, "m5": 300, "m15": 900, "m30": 1800, "h1": 3600,
              "h4": 14400, "d1": 86400}
RESAMPLE_FROM = {"m5": "m1", "m15": "m1", "m30": "m15", "h1": "m1", "d1": "h1"}
WARM_BARS = 250

sys.path.insert(0, str(CODE_ROOT))
sys.path.insert(0, str(CODE_ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402

_BRIDGE_M1_OFFSET = {}


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def zreq(port, obj, timeout_ms=8000):
    import zmq
    ctx = zmq.Context()
    s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0)
    s.setsockopt(zmq.RCVTIMEO, timeout_ms)
    s.setsockopt(zmq.SNDTIMEO, timeout_ms)
    try:
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(json.dumps(obj, separators=(",", ":")).encode())
        r = s.recv()
        return json.loads(r.decode("utf-8", "replace"))
    finally:
        s.close()
        ctx.term()


# ---- series assembly -----------------------------------------------------------

def read_wire_m1(symbol, max_rows=6000):
    p = WIRE_DIR / ("M1_%s.csv" % symbol)
    if not p.exists() or p.stat().st_size == 0:
        return []
    rows = []
    with open(p) as fh:
        for ln in fh:
            ln = ln.strip()
            if not ln:
                continue
            try:
                f = ln.split(",")
                rows.append((int(f[0]), float(f[1]), float(f[2]),
                             float(f[3]), float(f[4]), float(f[5] or 0)))
            except (ValueError, IndexError):
                continue
    return rows[-max_rows:]


def read_collector_tf(symbol, tf):
    """Collector bars stores: {bnc,yah}_<sym>_<tf>_<date>.csv(.gz)."""
    pats = [str(BARS_DIR / ("%s_%s_*.csv.gz" % (p, symbol)))
            for p in ("bnc", "yah")]
    pats += [str(BARS_DIR / ("%s_%s_*.csv" % (p, symbol)))
             for p in ("bnc", "yah")]
    rows = []
    for pat in pats:
        for f in sorted(glob.glob(pat)):
            op = gzip.open if f.endswith(".gz") else open
            try:
                with op(f, "rt") as fh:
                    for ln in fh:
                        ln = ln.strip()
                        if not ln:
                            continue
                        c = ln.split(",")
                        try:
                            rows.append((int(c[0]), float(c[1]), float(c[2]),
                                         float(c[3]), float(c[4]),
                                         float(c[5] or 0)))
                        except (ValueError, IndexError):
                            continue
            except (OSError, EOFError, UnicodeDecodeError):
                continue
    return rows


def bridge_m1(symbol, count=512):
    try:
        rep = zreq(15557, {"action": "M1", "symbol": symbol, "count": count})
        if rep.get("error"):
            return None
        off = int(rep.get("server_gmt_offset_s") or 0)
        bars = []
        for b in (rep.get("bars") or []):
            if not isinstance(b, (list, tuple)) or len(b) < 5:
                continue
            bars.append((int(b[0]) + off, float(b[1]), float(b[2]),
                         float(b[3]), float(b[4]),
                         float(b[5]) if len(b) > 5 else 0.0))
        return bars
    except Exception:  # noqa: BLE001
        return None


def resample(rows, sec):
    """Left-closed UTC buckets; o=first h=max l=min c=last v=sum."""
    if not rows:
        return []
    out = {}
    for r in rows:
        b = int(r[0]) // sec * sec
        cur = out.get(b)
        if cur is None:
            out[b] = [b, r[1], r[2], r[3], r[4], r[5]]
        else:
            cur[2] = max(cur[2], r[2])
            cur[3] = min(cur[3], r[3])
            cur[4] = r[4]
            cur[5] += r[5]
    return [out[k] for k in sorted(out.keys())]


def build_series(symbol, tf, src_report):
    """Engine-exact static + fresh extension; completed bars only (R220)."""
    sec = TF_SECONDS.get(tf)
    if not sec:
        return None, "bad_tf_%s" % tf
    hist = vb.load_series(symbol, tf)
    hist_end = int(hist["ts"][-1]) if hist and hist.get("n") else 0
    src = {"wire": 0, "collector": 0, "bridge": 0, "hist_last": hist_end}

    if tf == "d1":
        ext_rows = read_collector_tf(symbol, "d1")
        src["collector"] = len(ext_rows)
        raw_tf = "d1"
        rows = ext_rows
    else:
        base_tf = RESAMPLE_FROM.get(tf, tf)
        rows = read_wire_m1(symbol) if base_tf == "m1" else []
        src["wire"] = len(rows)
        if base_tf != "m1":
            rows = read_collector_tf(symbol, base_tf)
            src["collector"] = len(rows)
        # live bridge top-up (deduped against wire below by ts)
        if base_tf == "m1":
            br = bridge_m1(symbol)
            if br:
                src["bridge"] = len(br)
                known = set(r[0] for r in rows)
                rows = rows + [r for r in br if r[0] not in known]
            # collector m1 stores (crypto bnc_*) merged too (dedup by ts)
            cm = read_collector_tf(symbol, "m1")
            if cm:
                src["collector"] = len(cm)
                known = set(r[0] for r in rows)
                rows = rows + [r for r in cm if r[0] not in known]
        raw_tf = base_tf

    if raw_tf != tf and raw_tf == "m1":
        ext_rows = resample(rows, sec)
    elif raw_tf != tf:
        sec2 = TF_SECONDS.get(raw_tf, 0)
        ext_rows = resample(rows, sec) if rows and sec2 and sec2 < sec else rows
    else:
        ext_rows = rows

    # dedup vs history, sort, completed filter
    if hist_end:
        ext_rows = [r for r in ext_rows if r[0] > hist_end]
    ext_rows = sorted(ext_rows, key=lambda r: r[0])
    now = int(time.time())
    if raw_tf != tf or tf == "d1":
        ext_rows = [r for r in ext_rows if r[0] + sec <= now]
    src["ext_kept"] = len(ext_rows)

    src_report["%s_%s" % (symbol, tf)] = src
    if not ext_rows:
        if hist and hist.get("n"):
            return hist, "static_only(hist_end=%d)" % hist_end
        return None, "no_series"
    if not hist or not hist.get("n"):
        arr = np.array(ext_rows, dtype=np.float64)
        return {"ts": arr[:, 0].astype(np.int64), "o": arr[:, 1], "h": arr[:, 2],
                "l": arr[:, 3], "c": arr[:, 4], "v": arr[:, 5],
                "n": len(ext_rows), "symbol": symbol, "tf": tf}, "ext_only"
    # concat hist + ext (same column contract as vb.load_series)
    ts = np.concatenate([hist["ts"], np.array([r[0] for r in ext_rows],
                                               dtype=np.int64)])
    o = np.concatenate([hist["o"], np.array([r[1] for r in ext_rows])])
    h = np.concatenate([hist["h"], np.array([r[2] for r in ext_rows])])
    l = np.concatenate([hist["l"], np.array([r[3] for r in ext_rows])])
    c = np.concatenate([hist["c"], np.array([r[4] for r in ext_rows])])
    v = np.concatenate([hist["v"], np.array([r[5] for r in ext_rows])])
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    nowb = int(now) // sec * sec
    keep &= ts < (nowb + sec)  # completed buckets only
    return {"ts": ts[keep], "o": o[keep], "h": h[keep], "l": l[keep],
            "c": c[keep], "v": v[keep], "n": int(keep.sum()),
            "symbol": symbol, "tf": tf}, "merged"


def d1_bias(s, scen, ind, src_report):
    if scen.get("bias") != "d1":
        return np.zeros(s["n"], dtype=np.int8), None
    d1, why = build_series(s["symbol"], "d1", src_report)
    if d1 is None or not d1.get("n"):
        return None, "d1_missing(%s)" % why
    return vb.d1_bias_map(s, d1), None


# ---- per-cell signal extraction (engine-exact) ---------------------------------

def fresh_entries(s, scen, ind, src_report, min_ts=0):
    """Return [(i, side, risk_ret, entry, entry_est)] for NEW signal bars.
    Only bars with ts > min_ts are considered (flood guard: never re-emit
    historical signals; stale downtime bars are emitted once and stale-skipped
    at dispatch, verbatim)."""
    P = dict(scen["params"]); P["_tf"] = scen["tf"]
    fn = prim.PRIMITIVES[scen["primitive"]]
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    if sig is None:
        return [], "primitive_none"
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    bias, why = d1_bias(s, scen, ind, src_report)
    if bias is None:
        return [], why or "bias_unavailable"
    dirr = vb.apply_masks(s, scen, sig, ind, vb.CostEngine(), bias)
    dirr = dirr.astype(np.int8)
    flags = sig.get("flags", {})
    entry_once = flags.get("entry_once")
    stops = sig.get("stop", np.zeros(s["n"]))
    atr = ind.get("atr")
    out = []
    day_last = -1
    n = s["n"]
    for i in np.nonzero(dirr)[0]:
        i = int(i)
        if i <= WARM_BARS or i >= n:
            continue  # warm guard + completed bars only (i is completed idx)
        if int(s["ts"][i]) <= min_ts:
            continue  # flood guard: strictly newer than last emitted
        if entry_once:
            dk = int(s["ts"][i]) // 86400
            if dk == day_last:
                continue
            day_last = dk
        side = int(dirr[i])
        entry_est = False
        if i < n - 1:
            entry = float(s["o"][i + 1])
        else:
            # freshest completed bar; next bar is LIVE: use broker bid/ask
            px = live_price(s["symbol"], side)
            if px:
                entry = px
            else:
                entry = float(s["c"][i])
            entry_est = True
        st = float(stops[i]) if i < len(stops) else float("nan")
        if not np.isfinite(st) or st <= 0 or \
                (side == 1 and st >= entry) or (side == -1 and st <= entry):
            a = float(atr[i]) if atr is not None and np.isfinite(atr[i]) else 0.0
            if a <= 0:
                continue
            st = entry - side * 1.5 * a
        risk_ret = abs(entry - st) / entry if entry > 0 else 0.0
        out.append((i, side, risk_ret, entry, entry_est))
    return out, None


def live_price(symbol, side):
    try:
        rep = zreq(15557, {"action": "SYMBOLINFO", "symbol": symbol})
        if rep.get("error"):
            return None
        d = rep.get("data", rep)
        bid, ask = float(d.get("bid", 0) or 0), float(d.get("ask", 0) or 0)
        if bid <= 0 or ask <= 0:
            return None
        return ask if side >= 0 else bid
    except Exception:  # noqa: BLE001
        return None


# ---- state + emission ----------------------------------------------------------

def load_json(p, default):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except (OSError, ValueError):
        return default


def emit(s, signals, scen_id, exit_family, klass, symbol, tf, state, emitted,
         cell_fp):
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    kset = set(emitted.setdefault("keys", [])[-200000:])
    last_ts = state.setdefault("last_emitted_ts", {})
    ck = "%s|%s" % (klass, symbol)
    lines = []
    for (i, side, risk_ret, entry, entry_est) in signals:
        ts_in = float(s["ts"][i])
        key = "%s|%.0f|%d" % (scen_id, ts_in, side)
        if key in kset:
            continue
        kset.add(key)
        emitted["keys"].append(key)
        last_ts[ck] = max(last_ts.get(ck, 0), int(ts_in))
        lines.append(json.dumps({
            "key": key, "scenario": scen_id, "track": "v701_engine",
            "klass": klass, "symbol": symbol, "tf": tf,
            "side": 1 if side == 1 else -1, "ts_in": ts_in,
            "risk_ret": float(risk_ret), "entry_est_px": float(entry),
            "entry_est": bool(entry_est), "exit_family": exit_family,
            "scen_sha16": cell_fp, "emitter": "v701_forward_engine",
            "label": "FORWARD_SIGNAL", "utc": now},
            separators=(",", ":")))
    if not lines:
        return 0
    LEGACY_INBOX.parent.mkdir(parents=True, exist_ok=True)
    DISP.mkdir(parents=True, exist_ok=True)
    with open(LEGACY_INBOX, "a") as fh:
        for ln in lines:
            fh.write(ln + "\n")
    with open(FRESH_INBOX, "a") as fh:
        for ln in lines:
            fh.write(ln + "\n")
    emitted["updated_utc"] = now
    emitted["total"] = len(emitted["keys"])
    return len(lines)


def cycle(state, emitted):
    al = load_json(ALLOW_V2, {})
    entries = al.get("entries") or []
    if not entries:
        return {"fatal": "allowlist_v2_missing_or_empty"}
    src_report = {}
    series_cache = {}
    ind_cache = {}
    summary = {"cells": 0, "emitted": 0, "skips": {}, "no_new": 0,
               "freshest": {}}
    for e in entries:
        klass, sym, tf = e["klass"], e["symbol"], None
        scen, err = scen_for_entry(e)
        if scen is None:
            summary["skips"]["scen_err"] = summary["skips"].get("scen_err", 0) + 1
            continue
        tf = scen["tf"]
        try:
            skey = "%s_%s" % (sym, tf)
            if skey not in series_cache:
                s, why = build_series(sym, tf, src_report)
                series_cache[skey] = (s, why)
                if s is not None:
                    ind_cache[skey] = vb.indicators(s)
            s, why = series_cache[skey]
            if s is None or not s.get("n"):
                summary["skips"]["series_missing"] = \
                    summary["skips"].get("series_missing", 0) + 1
                continue
            ck = "%s|%s" % (klass, sym)
            last = state.get("last_emitted_ts", {}).get(ck)
            if last is None:
                state.setdefault("last_emitted_ts", {})[ck] = int(s["ts"][-1])
                summary["no_new"] += 1
                continue
            freshest = int(s["ts"][-1])
            summary["freshest"]["%s_%s" % (sym, tf)] = freshest
            if freshest <= int(last):
                summary["no_new"] += 1
                continue
            sigs, err = fresh_entries(s, scen, ind_cache[skey], src_report,
                                      min_ts=int(last))
            if err:
                summary["skips"][err.split("(")[0]] = \
                    summary["skips"].get(err.split("(")[0], 0) + 1
                continue
            n_em = emit(s, sigs,
                        "%s|%s|%s|%s" % (klass, sym, e["base"], e["rung"]),
                        scen["exit_family"], klass, sym, tf, state, emitted,
                        e.get("scen_sha16") or "")
            summary["emitted"] += n_em
            summary["cells"] += 1
        except Exception as ex:  # noqa: BLE001
            summary["skips"]["exc_%s" % type(ex).__name__] = \
                summary["skips"].get("exc_%s" % type(ex).__name__, 0) + 1
    state["cycles"] = state.get("cycles", 0) + 1
    state["last_cycle_utc"] = time.strftime("%FT%TZ", time.gmtime())
    state["last_summary"] = summary
    state["last_sources"] = src_report
    DISP.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1))
    EMITTED.write_text(json.dumps(emitted))
    log("cycle %d: emitted=%d cells=%d no_new=%d skips=%s" % (
        state["cycles"], summary["emitted"], summary["cells"],
        summary["no_new"], json.dumps(summary["skips"])))
    return summary


def scen_for_entry(e):
    import v68_repair_ladder as rl
    sreg = rl.scen_of(e["base"], e["symbol"])
    if sreg is None:
        return None, "base_missing"
    rung = e.get("rung") or "base"
    if rung == "base":
        return sreg, None
    for name, _d, v in rl.variants(sreg):
        if name == rung:
            return v, None
    return None, "rung_missing"


s_ts_cache = [None]  # retained for debug introspection; unused by emit


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--cycle-seconds", type=int, default=60)
    ap.add_argument("--hours", type=float, default=None)
    a = ap.parse_args()
    for b in BANNED_ENV:
        if os.environ.get(b):
            log("REFUSAL rc=7: order-enabling env %s set (V8 guard)" % b)
            return 7
    LOGD.mkdir(parents=True, exist_ok=True)
    DISP.mkdir(parents=True, exist_ok=True)
    state = load_json(STATE, {})
    emitted = load_json(EMITTED, {"keys": []})
    if not state.get("last_emitted_ts"):
        state["first_run_utc"] = time.strftime("%FT%TZ", time.gmtime())
    if a.once or not a.loop:
        cycle(state, emitted)
        return 0
    t_end = time.time() + (a.hours * 3600 if a.hours else float("inf"))
    log("loop start: cycle=%ss deadline=%s" % (
        a.cycle_seconds,
        time.strftime("%FT%TZ", time.gmtime(t_end)) if a.hours else "none"))
    while time.time() < t_end:
        try:
            cycle(state, emitted)
        except Exception as ex:  # noqa: BLE001
            log("cycle EXC %s: %s" % (type(ex).__name__, str(ex)[:160]))
        time.sleep(max(5, a.cycle_seconds))
    log("deadline reached; self-exit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
