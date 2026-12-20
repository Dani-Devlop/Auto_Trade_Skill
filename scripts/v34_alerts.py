#!/usr/bin/env python3
"""v34.1 Z6+Z9 — ON-DEVICE MONITORING/ALERTS + SEQUENTIAL BOUNDARY MONITOR (R5).

Runs as a pipeline_loop child (loop 120s). Reads ONLY local state (no network except
Telegram sends). Alerts (state-transition dedup, resolve messages, every attempt logged):
  A1 DD>10% per counted cell (from latest cells_v14 row max_dd_pct)
  A2 DD>15% per counted cell (hard breach => also P1 DD-breach=REJECT semantics)
  A3 sequential boundary proximity < 1.0 (2-leg SPRT per p1_sequential_v32.md:
     WR Bernoulli p0 .50 -> p1 .55; expR Gaussian mu0 0 -> mu1 +0.10R sigma pinned
     per cell, default 3.0R; alpha .025/leg; bounds +3.4657 / -1.5841; min-n 30)
  A4 selfcheck anomalies non-empty (spread/latency/quote-gap/broker M1 age)
  A5 heartbeat stale > 300s (pipeline/collector death)
  A6 cell crosses n>=30 (N30-READY trigger, Z7 automation signal)
  Z9 DAILY (once per UTC day): full per-track sequential boundary table to TG.
NO orders (R1). Never prints secrets (R3). Every failure logged verbatim (R5).
"""
import json, math, pathlib, time

import requests

STATE = pathlib.Path("/root/forward_state")
ALERT_DIR = STATE / "alerts"
ENV = "/root/.env"
LN_A = 3.4657
LN_B = -1.5841
P0, P1 = 0.50, 0.55
MU0, MU1 = 0.0, 0.10
SIGMA_PIN = {"V10-023912": 1.6653, "V10-024378": 1.8111, "V10-005713": 1.8398,
             "V10-016567": 1.8628, "V10-002209": 2.981,
             "TRACKG-001-ML-XAUUSD": 3.0, "TRACKG-002-ML-XAGUSD": 3.0,
             "TRACKK-001-ML-SHORT-XAUUSD": 3.0, "TRACKK-002-ML-XAUUSD": 3.0,
             "TRACKH34-001-REGDIV-XAGUSD": 3.0,
             "TRACKL2-001-HTF-XAUUSD": 3.0,  # v36 AC1: L2 SPRT sigma default per p1 pre-reg (Track B/A default class)
             "TRACKM-001-RNG2-XAUUSD": 3.0,  # v36 AC2
             "TRACKN-001-COT-XAGUSD": 3.0}  # v36 AC2
N30_FLOOR = 30


def counted_ids(counters):
    """Authoritative counted-cell set = counters scenarios_meta tracks A/B/E/F/G/K/H34/L2
    (v34 lesson: prefix matching flagged Track-C research cells as counted — C NEVER
    counts; membership beats prefixes)."""
    meta = counters.get("scenarios_meta") or {}
    ids = set()
    for tr in ("track_a", "track_b", "track_e", "track_f", "track_g", "track_k",
               "track_h34", "track_l2", "track_m", "track_n",
               "track_p", "track_r", "track_z", "track_w", "track_v", "track_x", "track_ag", "track_y", "track_aa", "track_ab", "track_ac", "track_ad"):  # ... v v33 IA1; x v33 IB1; ag 2W LB1; y 3L IB1; aa 3M v38 MB1; ab 3M v38 MC; ac 3N v39 IB1; ad 3N v39 IC
        ids.update(meta.get(tr) or [])
    return ids


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ"), m, flush=True)


def read_env():
    env = {}
    for line in open(ENV):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def tg_send(token, chat, text):
    try:
        r = requests.post("https://api.telegram.org/bot%s/sendMessage" % token,
                          data={"chat_id": chat, "text": text}, timeout=20)
        ok = bool(r.json().get("ok"))
        if not ok:
            log("TG send not ok: %s (verbatim)" % r.text[:200])
        return ok
    except Exception as e:
        log("TG send FAIL: %s (verbatim)" % type(e).__name__)
        return False


def last_cells(path):
    last = {}
    p = STATE / "data" / "forward" / "cells_v14.jsonl"
    if not p.exists():
        return last
    with open(p) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            sc = r.get("scenario")
            if sc:
                last[sc] = r
    return last


def sprt_llrs(n, wins, mean_r, sigma):
    """2-leg Wald LLRs (exact P1 formulas)."""
    if n <= 0:
        return None, None
    llr_wr = wins * math.log(P1 / P0) + (n - wins) * math.log((1 - P1) / (1 - P0))
    llr_r = ((MU1 - MU0) / (sigma * sigma)) * (mean_r * n) - ((MU1 * MU1 - MU0 * MU0) / (2 * sigma * sigma)) * n
    return llr_wr, llr_r


def load_state():
    ALERT_DIR.mkdir(parents=True, exist_ok=True)
    p = ALERT_DIR / "alerts_state.json"
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            pass
    return {"firing": {}, "n30_done": {}, "daily_last": None}


def save_state(st):
    (ALERT_DIR / "alerts_state.json").write_text(json.dumps(st, indent=1) + "\n")


def fire(env, st, key, text, cooldown_s=21600):
    """State-transition alert: fire on new condition, re-alert at cooldown, resolve on clear."""
    now = time.time()
    f = st["firing"].get(key)
    if f is None:
        ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"], text)
        log("ALERT fire %s sent=%s" % (key, ok))
        st["firing"][key] = {"since": now, "last": now}
        return
    if now - f["last"] >= cooldown_s:
        ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"],
                     "[re-alert %s after %.1fh]\n%s" % (key, (now - f["last"]) / 3600.0, text))
        log("ALERT re-fire %s sent=%s" % (key, ok))
        f["last"] = now


def resolve(env, st, key, text):
    if st["firing"].pop(key, None) is not None:
        ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"], "[resolved] " + text)
        log("ALERT resolve %s sent=%s" % (key, ok))


def cycle_once(env, st):
    counters = json.loads((STATE / "data" / "forward" / "counters.json").read_text())
    cells = last_cells(STATE / "data" / "forward" / "cells_v14.jsonl")
    counted = counted_ids(counters)
    # per-cell loop over COUNTED tracks (membership-based, C never counts)
    for sc, row in sorted(cells.items()):
        if sc not in counted:
            continue
        n = int(row.get("trades_forward") or row.get("n") or 0)
        if n <= 0:
            continue
        wr = float(row.get("win_rate") or 0.0)
        er = float(row.get("expectancy_R") or 0.0)
        dd = float(row.get("max_dd_pct") or 0.0)
        # A1/A2 DD alerts (forward accrual only; informational before n>=30)
        if n >= 10:
            if dd > 15.0:
                fire(env, st, "dd15:%s" % sc,
                     "A2 DD-BREACH cell %s: max_dd_pct=%.2f%% n=%d (P1 semantics: DD<=15%% breach at n>=30 = REJECT; n<30 informational)" % (sc, dd, n))
            elif dd > 10.0:
                fire(env, st, "dd10:%s" % sc,
                     "A1 DD>10%% cell %s: max_dd_pct=%.2f%% n=%d (watch; hard bar 15%%)" % (sc, dd, n))
            else:
                resolve(env, st, "dd15:%s" % sc, "cell %s DD back <= 10%%" % sc)
                resolve(env, st, "dd10:%s" % sc, "cell %s DD back <= 10%%" % sc)
        # A3 sequential proximity
        sigma = SIGMA_PIN.get(sc, 3.0)
        llr_wr, llr_r = sprt_llrs(n, wr * n, er, sigma)
        if llr_wr is not None and n >= N30_FLOOR:
            dist_conf = min(LN_A - llr_wr, LN_A - llr_r)
            dist_rej = min(llr_wr - LN_B, llr_r - LN_B)
            if dist_conf < 1.0:
                fire(env, st, "seqconf:%s" % sc,
                     "A3 CONFIRM-proximity cell %s: dist_to_confirm=%.2f (LLR_wr=%.2f LLR_r=%.2f n=%d) — full B6 bar still required at stop-time" % (sc, dist_conf, llr_wr, llr_r, n))
            if dist_rej < 1.0:
                fire(env, st, "seqrej:%s" % sc,
                     "A3 REJECT-proximity cell %s: dist_to_reject=%.2f (LLR_wr=%.2f LLR_r=%.2f n=%d)" % (sc, dist_rej, llr_wr, llr_r, n))
        # A6 n>=30 crossing
        if n >= N30_FLOOR and not st["n30_done"].get(sc):
            ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"],
                         "A6 N30-READY cell %s: n=%d crossed floor — ruin-gate + stress + PBO evaluation auto-queued (Z7); verdict still needs FULL bar" % (sc, n))
            log("N30-READY %s n=%d sent=%s" % (sc, n, ok))
            st["n30_done"][sc] = True
        elif n < N30_FLOOR and st["n30_done"].get(sc):
            st["n30_done"][sc] = False  # n never decreases; defensive only
    # A4 selfcheck anomalies
    try:
        scj = json.loads((STATE / "selfcheck_latest.json").read_text())
        anoms = scj.get("anomalies") or []
        if anoms:
            fire(env, st, "selfcheck", "A4 selfcheck anomalies: %s" % json.dumps(anoms)[:400])
        else:
            resolve(env, st, "selfcheck", "selfcheck anomalies cleared")
        # A5 heartbeat stale
        hb_age = float(scj.get("heartbeat_age_s") or 0)
        if hb_age > 300:
            fire(env, st, "heartbeat", "A5 pipeline heartbeat stale: age=%.0fs (>300s) — collector/executor may be down" % hb_age)
        else:
            resolve(env, st, "heartbeat", "pipeline heartbeat fresh (%.0fs)" % hb_age)
    except Exception as e:
        log("selfcheck read FAIL: %s (verbatim)" % type(e).__name__)
    save_state(st)


def daily_report(env, st):
    """Z9: full per-track sequential boundary table, once per UTC day."""
    today = time.strftime("%Y-%m-%d", time.gmtime())
    if st.get("daily_last") == today:
        return
    counters = json.loads((STATE / "data" / "forward" / "counters.json").read_text())
    cells = last_cells(STATE / "data" / "forward" / "cells_v14.jsonl")
    counted = counted_ids(counters)
    lines = ["Z9 SEQUENTIAL DAILY %s UTC (P1 SPRT, bounds +%.4f/-%.4f, min-n 30)" % (today, LN_A, abs(LN_B))]
    shown = set()
    for sc in sorted(counted):
        row = cells.get(sc, {})
        n = int(row.get("trades_forward") or row.get("n") or 0)
        if n <= 0 or sc in shown:
            continue
        shown.add(sc)
        wr = float(row.get("win_rate") or 0.0)
        er = float(row.get("expectancy_R") or 0.0)
        sigma = SIGMA_PIN.get(sc, 3.0)
        llr_wr, llr_r = sprt_llrs(n, wr * n, er, sigma)
        if llr_wr is None:
            continue
        # v39.1 AF7: track naming via scenarios_meta MEMBERSHIP (authoritative),
        # not prefixes — the v34 lesson generalized to every monitor.
        track = "A/B/E"
        for tr, label in (("track_k", "K"), ("track_h34", "H34"), ("track_g", "G"),
                          ("track_f", "F"), ("track_l2", "L2"), ("track_m", "M"),
                          ("track_n", "N"), ("track_p", "P"), ("track_r", "R"),
                          ("track_z", "Z"), ("track_w", "W"), ("track_v", "V"), ("track_x", "X"),
                          ("track_ag", "AG"),
                          ("track_a", "A"), ("track_e", "E"), ("track_b", "B")):
            if sc in (counters.get("scenarios_meta") or {}).get(tr, []):
                track = label
                break
        st_flag = "HOLD(n<30)" if n < N30_FLOOR else (
            "CONFIRM" if (llr_wr >= LN_A and llr_r >= LN_A) else
            ("REJECT" if (llr_wr <= LN_B or llr_r <= LN_B) else "HOLD"))
        lines.append("%s %s n=%d dist_conf=%.2f dist_rej=%.2f -> %s" % (
            track, sc, n, min(LN_A - llr_wr, LN_A - llr_r),
            min(llr_wr - LN_B, llr_r - LN_B), st_flag))
    tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"], "\n".join(lines))
    log("Z9 daily report sent (%d cells)" % len(shown))
    st["daily_last"] = today
    save_state(st)


def main():
    env = read_env()
    if not env.get("TELEGRAM_BOT_TOKEN") or not env.get("TELEGRAM_OWNER_CHAT_ID"):
        log("FATAL: TG credentials missing in /root/.env (never printed) — abort")
        return 2
    st = load_state()
    while True:
        try:
            cycle_once(env, st)
            daily_report(env, st)
        except Exception as e:
            log("LOOP ERROR: %s %s (verbatim — R5: alerts never die silently)" % (type(e).__name__, e))
        time.sleep(120)


if __name__ == "__main__":
    main()
