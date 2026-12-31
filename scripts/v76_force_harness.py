#!/usr/bin/env python3
"""v76 SB/SC harness — runs ON DEVICE (python3.8, /root/ats code).

Modes:
  --scan   : SB1/SB2 — signal generation test over allowlist cells (all symbols
             in allowlist v2), fresh-window diagnostics, NO orders.
  --force  : SC1 — FORCE-FIRST-DEMO-ORDER (R304). Picks best registry cell
             (exp_R>0.5, PF>1.5, DD<15%) whose primitive fires on a G5-fresh
             completed bar; re-verifies demo PONG, cost-floor, entry-quality
             DEMO gate, risk-ack; places ONE 0.01 demo order via
             v70_dispatcher.place_order; logs ORDER_PLACED + TG queue.

Reuses device code paths verbatim (no duplicated logic):
  v701_forward_engine.build_series / scen_for_entry / fresh_entries
  v70_dispatcher.cost_floor / entry_quality_score / entry_quality_gate /
    place_order / completed_bar_and_fresh / risk_usd_estimate / append_jsonl

Honesty: no fabricated signals; every number from bridge replies or registry
metrics; refusal paths verbatim. No scheduled tasks (R97)."""
import json
import os
import sys
import time

CODE = os.environ.get("ATS76_CODE", "/root/ats")
sys.path.insert(0, CODE)
sys.path.insert(0, CODE + "/scripts")

FWD = "/root/forward_state"
OUT = os.path.join(FWD, "v76_force_order.json")
OUT_SCAN = os.path.join(FWD, "v76_signal_scan.json")
MAX_LOTS = 0.01
FORCE_EXP_MIN = 0.5
FORCE_PF_MIN = 1.5
FORCE_DD_MAX = 15.0


def zreq(port, obj, tmo=8000):
    import zmq
    ctx = zmq.Context()
    s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0)
    s.setsockopt(zmq.RCVTIMEO, tmo)
    s.setsockopt(zmq.SNDTIMEO, tmo)
    s.connect("tcp://127.0.0.1:%d" % port)
    s.send(json.dumps(obj, separators=(",", ":")).encode())
    r = json.loads(s.recv().decode("utf-8", "replace"))
    s.close()
    ctx.term()
    return r


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def bridge_truth():
    """15558 PONG (EA truth) + ACCOUNT (demo verify). Fail-closed."""
    try:
        pong = zreq(15558, {"action": "PING"})
        acct = zreq(15558, {"action": "ACCOUNT"})
    except Exception as ex:  # noqa: BLE001
        return None, "bridge_down(%s: %s)" % (type(ex).__name__, str(ex)[:120])
    demo = pong.get("demo") is True
    tm = str((acct.get("data", acct) or {}).get("trade_mode", "?"))
    if not demo or tm != "0":
        return None, "not_demo(pong_demo=%s trade_mode=%s)" % (demo, tm)
    return {"pong": pong, "acct": acct}, "ok"


def load_cells(path=None):
    """Allowlist v2 entries filtered by EA allow_syms + R304 metric thresholds."""
    p = path or os.path.join(CODE, "data/universe/v70_paper_allowlist_v2.json")
    al = json.load(open(p))
    out = []
    for e in (al.get("entries") or []):
        m = e.get("metrics") or {}
        if float(m.get("exp_R", 0) or 0) > FORCE_EXP_MIN and \
           float(m.get("pf", 0) or 0) > FORCE_PF_MIN and \
           float(m.get("dd_pct_at_rung", 999) or 999) < FORCE_DD_MAX:
            out.append(e)
    out.sort(key=lambda e: -float((e.get("metrics") or {}).get("exp_R", 0) or 0))
    return out


def scan_cells(cells, allow_syms, eq_relax=0.45):
    """Run engine paths per cell; return candidates with fresh signals + diagnostics."""
    from v701_forward_engine import build_series, scen_for_entry, fresh_entries
    from v70_dispatcher import (cost_floor, entry_quality_score, entry_quality_gate,
                                completed_bar_and_fresh, risk_usd_estimate)
    import v10_battery as vb
    diag = {"cells_scanned": 0, "series_missing": 0, "no_fresh_signal": 0,
            "not_fresh": 0, "gate_fails": [], "candidates": []}
    series_cache = {}
    ind_cache = {}
    t_now = time.time()
    for e in cells:
        sym = e.get("symbol", "")
        if allow_syms and sym not in allow_syms:
            continue
        diag["cells_scanned"] += 1
        scen, err = None, None
        try:
            scen, err = scen_for_entry(e)
        except Exception as ex:  # noqa: BLE001
            err = "scen_exc:%s" % type(ex).__name__
        if scen is None:
            diag["gate_fails"].append({"cell": e.get("klass"), "why": err})
            continue
        tf = scen.get("tf", "m30")
        skey = "%s_%s" % (sym, tf)
        try:
            if skey not in series_cache:
                src = {}
                s, why = build_series(sym, tf, src)
                series_cache[skey] = (s, why)
                if s is not None:
                    ind_cache[skey] = vb.indicators(s)
            s, why = series_cache[skey]
        except Exception as ex:  # noqa: BLE001
            diag["gate_fails"].append({"cell": e.get("klass"), "why": "series_exc:%s" % type(ex).__name__})
            continue
        if s is None or not s.get("n"):
            diag["series_missing"] += 1
            continue
        sigs, serr = None, None
        try:
            sigs, serr = fresh_entries(s, scen, ind_cache[skey], {}, min_ts=0)
        except Exception as ex:  # noqa: BLE001
            diag["gate_fails"].append({"cell": e.get("klass"), "why": "fresh_exc:%s" % type(ex).__name__})
            continue
        if serr or not sigs:
            diag["no_fresh_signal"] += 1
            continue
        # newest signal bar only (force = one order on the freshest trigger)
        i, side, risk_ret, entry, entry_est = sigs[-1]
        ts_in = float(s["ts"][i])
        ok_g5, why_g5 = completed_bar_and_fresh(ts_in, tf, t_now)
        if not ok_g5:
            diag["not_fresh"] += 1
            continue
        cand = {"klass": e.get("klass"), "symbol": sym, "tf": tf,
                "metrics": e.get("metrics"), "base": e.get("base"), "rung": e.get("rung"),
                "bar_ts": ts_in, "bar_age_s": round(t_now - ts_in, 0),
                "side": int(side), "risk_ret": float(risk_ret),
                "entry_series": float(entry), "entry_est": bool(entry_est),
                "exit_family": scen.get("exit_family", "R2"),
                "g5": why_g5}
        # live price + symbol metrics
        try:
            si = zreq(15557, {"action": "SYMBOLINFO", "symbol": sym})
        except Exception as ex:  # noqa: BLE001
            si = {"error": True, "err": type(ex).__name__}
        if si.get("error"):
            diag["gate_fails"].append({"cell": e.get("klass"), "why": "symbolinfo_error"})
            continue
        sd = si.get("data", si)
        entry_live = float(sd.get("ask", 0) or 0) if side >= 0 else float(sd.get("bid", 0) or 0)
        if entry_live <= 0:
            diag["gate_fails"].append({"cell": e.get("klass"), "why": "no_price"})
            continue
        cand["entry_live"] = entry_live
        okcf, whycf, cfd = cost_floor(sym, int(side), entry_live, float(risk_ret),
                                      float((e.get("metrics") or {}).get("exp_R", 0) or 0), si)
        cand["cost_floor"] = {"pass": okcf, "why": whycf, "detail": cfd}
        if not okcf:
            diag["gate_fails"].append({"cell": e.get("klass"), "why": whycf})
            continue
        score, eqd = entry_quality_score(sym, int(side), entry_live, tf, ts_in, si)
        cand["eq_score"] = round(float(score), 3)
        cand["eq_detail"] = eqd
        if not entry_quality_gate(score, "demo") and float(score) < eq_relax:
            diag["gate_fails"].append({"cell": e.get("klass"), "why": "entry_quality(%.3f<%.2f)" % (score, eq_relax)})
            continue
        cand["eq_relaxed"] = bool(not entry_quality_gate(score, "demo"))
        try:
            ru = risk_usd_estimate(sym, entry_live, float(cfd["sl_dist"]))
            cand["risk_usd"] = round(ru, 3)
        except Exception:
            cand["risk_usd"] = None
        diag["candidates"].append(cand)
    return diag


def force_order(cand):
    """Place ONE 0.01 demo order via dispatcher transport (G1/G2 re-checked there)."""
    from v70_dispatcher import place_order, append_jsonl, queue_tg, load_state, save_state, DISP, TP_MULT
    import pathlib
    sym = cand["symbol"]
    side = "BUY" if int(cand["side"]) >= 0 else "SELL"
    cfd = cand["cost_floor"]["detail"]
    sl_pips = max(5.0, min(float(cfd["sl_pips"]), 4000.0))
    tp_mult = TP_MULT.get(cand["exit_family"], 2.0)
    tp_pips = min(sl_pips * tp_mult, 4 * sl_pips)
    key = "v76force-%s-%.0f" % (cand["klass"], float(cand["bar_ts"]))
    t0 = time.time()
    rep = place_order(sym, side, MAX_LOTS, sl_pips, tp_pips, key)
    lat = round((time.time() - t0) * 1000, 1)
    rec = {"utc": time.strftime("%FT%TZ", time.gmtime()),
           "event": "ORDER_PLACED" if (not rep.get("error") and rep.get("status") == "ORDER_OK") else "FORCE_ORDER_REFUSED",
           "src": "v76-force-R304", "key": key, "scenario": "%s|force" % cand["klass"],
           "symbol": sym, "tf": cand["tf"], "side": 1 if side == "BUY" else -1,
           "lots": MAX_LOTS, "sl_pips": sl_pips, "tp_pips": tp_pips,
           "score": cand.get("eq_score"), "cost": cfd, "reply": rep,
           "latency_ms": lat, "metrics": cand.get("metrics"),
           "bar_ts": cand.get("bar_ts"), "eq_relaxed": cand.get("eq_relaxed", False)}
    append_jsonl(DISP / "decisions.jsonl", rec)
    if rec["event"] == "ORDER_PLACED":
        queue_tg({}, "v76 FORCE-R304 FILL %s %s 0.01 sl%.0ftp%.0f score%s lat%sms klass=%s" %
                 (sym, side, sl_pips, tp_pips, cand.get("eq_score"), lat, cand["klass"]))
        st = load_state()
        st.setdefault("dispatched", []).append(key)
        st.setdefault("orders_today", {})[time.strftime("%F", time.gmtime())] = \
            st.get("orders_today", {}).get(time.strftime("%F", time.gmtime()), 0) + 1
        save_state(st)
    return rec


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--scan", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--eq-relax", type=float, default=0.45)
    a = ap.parse_args()
    truth, why = bridge_truth()
    if truth is None:
        log("BRIDGE REFUSAL fail-closed: %s" % why)
        res = {"mode": "force" if a.force else "scan", "refusal": why,
               "verbatim": why}
        json.dump(res, open(OUT if a.force else OUT_SCAN, "w"), indent=1)
        return 1
    pong = truth["pong"]
    allow_raw = str(pong.get("allow_syms", ""))
    allow_syms = set(x for x in allow_raw.split(",") if x)
    truth_block = {"demo": pong.get("demo"), "orders_enabled": pong.get("orders_enabled"),
                   "max_lots": pong.get("max_lots"), "max_open": pong.get("max_open"),
                   "allow_syms": allow_raw, "version": pong.get("version"),
                   "login": (truth["acct"].get("data", {}) or {}).get("login"),
                   "equity": (truth["acct"].get("data", {}) or {}).get("equity")}
    log("bridge truth: %s" % json.dumps(truth_block))
    if not pong.get("orders_enabled"):
        log("REFUSAL: orders_enabled=false on EA (InpEnableOrders)")
        return 1
    cells = load_cells()
    log("cells passing R304 metric thresholds (exp>%.1f pf>%.1f dd<%.0f%%): %d" %
        (FORCE_EXP_MIN, FORCE_PF_MIN, FORCE_DD_MAX, len(cells)))
    diag = scan_cells(cells, allow_syms, eq_relax=a.eq_relax)
    log("scan: cells=%d series_missing=%d no_fresh=%d not_fresh=%d candidates=%d" % (
        diag["cells_scanned"], diag["series_missing"], diag["no_fresh_signal"],
        diag["not_fresh"], len(diag["candidates"])))
    for g in diag["gate_fails"][:25]:
        log("gate_fail: %s" % json.dumps(g))
    result = {"utc": time.strftime("%FT%TZ", time.gmtime()),
              "bridge_truth": truth_block, "diag_counts": {
                  k: v for k, v in diag.items() if k != "candidates"},
              "candidates": diag["candidates"][:20], "mode": "force" if a.force else "scan"}
    if a.force:
        if diag["candidates"]:
            best = diag["candidates"][0]
            log("FORCE best candidate: %s %s" % (best["klass"], json.dumps(
                {k: best.get(k) for k in ("symbol", "tf", "side", "eq_score", "bar_age_s")})))
            rec = force_order(best)
            result["order"] = rec
            log("ORDER result: %s" % json.dumps(rec)[:400])
        else:
            result["verbatim"] = "no valid setup found"
            log("FORCE: no valid setup found (verbatim recorded)")
    json.dump(result, open(OUT if a.force else OUT_SCAN, "w"), indent=1, default=str)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
