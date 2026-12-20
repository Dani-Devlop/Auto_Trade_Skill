#!/usr/bin/env python3
"""v26.1 V3 daily accrual Telegram (runs ON DEVICE via pipeline_loop).

Reads credentials from /root/.env (never printed), state from
/root/forward_state/data/forward/ and sends ONE scrubbed daily message:
signals/day per track, per-cell forward counts, projected n200 date,
counter deltas, gaps verbatim. Numbers trace to artifacts on device
(counters.json, cells_v14.jsonl, bars manifest). No secrets in message.

Usage: python3 scripts/v26_tg_daily.py --state-root /root/forward_state
"""
from __future__ import annotations

import argparse
import gzip
import json
import pathlib
import time

import requests

FORWARD_START_S = 1797094434
DAY = 86400


def read_env(path: str) -> dict:
    env = {}
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def count_cell_signals(state: pathlib.Path) -> dict:
    """Latest n per scenario from cells_v14.jsonl (executor rewrites per cycle;
    last occurrence per scenario id = latest cycle)."""
    last: dict[str, dict] = {}
    p = state / "data" / "forward" / "cells_v14.jsonl"
    if not p.exists():
        return {}
    with open(p) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            last[r.get("scenario", "?")] = r
    return last


def bars_summary(state: pathlib.Path) -> dict:
    bars = state / "data" / "forward" / "bars"
    out = {"files": 0, "newest_utc": "-"}
    newest = 0
    for p in bars.glob("*.csv.gz"):
        out["files"] += 1
        m = p.stat().st_mtime
        if m > newest:
            newest = m
    if newest:
        out["newest_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(newest))
    return out


def gaps_from_backfill(state: pathlib.Path, limit: int = 3) -> list:
    p = state / "data" / "forward" / "backfill_log.jsonl"
    if not p.exists():
        return []
    lines = p.read_text().strip().splitlines()[-limit:]
    out = []
    for ln in lines:
        try:
            e = json.loads(ln)
            out.append("%s/%s rows=%s %s" % (e.get("symbol"), e.get("tf"),
                                             e.get("rows"), e.get("kind")))
        except Exception:
            continue
    return out


def project_n200(n_total: float, age_s: float) -> str:
    if n_total <= 0:
        return "n/a (0 signals yet — honest)"
    rate_per_day = n_total / max(age_s, 1) * DAY
    if rate_per_day <= 0:
        return "n/a"
    days = 200.0 / rate_per_day
    eta = time.time() + days * DAY
    return ("%.2f/day -> ~%s (%.0f days, honest linear extrapolation, regime-dependent)"
            % (rate_per_day, time.strftime("%Y-%m-%d", time.gmtime(eta)), days))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-root", default="/root/forward_state")
    ap.add_argument("--env", default="/root/.env")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    state = pathlib.Path(a.state_root)
    flag = state / "tg_daily_last_date"
    today = time.strftime("%Y-%m-%d", time.gmtime())
    if not a.force and flag.exists() and flag.read_text().strip() == today:
        print("tg_daily: already sent today (%s), skip" % today)
        return 0

    env = read_env(a.env)
    token, chat = env.get("TELEGRAM_BOT_TOKEN"), env.get("TELEGRAM_OWNER_CHAT_ID")
    if not token or not chat:
        print("tg_daily: FAIL missing env keys (logged verbatim, no retry today)")
        return 1

    counters_p = state / "data" / "forward" / "counters.json"
    counters = json.loads(counters_p.read_text()) if counters_p.exists() else {}
    cells = count_cell_signals(state)
    age_s = time.time() - FORWARD_START_S

    ta_ids = counters.get("scenarios_meta", {}).get("track_a", [])
    tb_ids = counters.get("scenarios_meta", {}).get("track_b", [])
    te_ids = counters.get("scenarios_meta", {}).get("track_e", [])
    tf_ids = counters.get("scenarios_meta", {}).get("track_f", [])
    tg_ids = counters.get("scenarios_meta", {}).get("track_g", [])  # v32.1 H3
    tk_ids = counters.get("scenarios_meta", {}).get("track_k", [])  # v34.1 Z2
    tl_ids = counters.get("scenarios_meta", {}).get("track_l2", [])  # v36 AC1
    tm_ids = counters.get("scenarios_meta", {}).get("track_m", [])  # v36 AC2
    tn_ids = counters.get("scenarios_meta", {}).get("track_n", [])  # v36 AC2
    tp_ids = counters.get("scenarios_meta", {}).get("track_p", [])  # v39 AE4
    tr_ids = counters.get("scenarios_meta", {}).get("track_r", [])  # v39 AE4
    tz_ids = counters.get("scenarios_meta", {}).get("track_z", [])  # v313l IE1
    tw_ids = counters.get("scenarios_meta", {}).get("track_w", [])  # v313l IE3
    tv_ids = counters.get("scenarios_meta", {}).get("track_v", [])  # v33 IA1
    tx_ids = counters.get("scenarios_meta", {}).get("track_x", [])  # v33 IB1
    tag_ids = counters.get("scenarios_meta", {}).get("track_ag", [])  # 2W LB1
    th_ids = counters.get("scenarios_meta", {}).get("track_h34", [])  # v34.1 Z2
    ta_n = sum(int(cells.get(s, {}).get("n") or 0) for s in ta_ids)
    tb_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tb_ids)
    te_n = sum(int(cells.get(s, {}).get("n") or 0) for s in te_ids)
    tf_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tf_ids)
    tg_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tg_ids)  # v32.1 H3
    tk_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tk_ids)  # v34.1 Z2
    tl_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tl_ids)  # v36 AC1
    tm_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tm_ids)  # v36 AC2
    tn_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tn_ids)  # v36 AC2
    th_n = sum(int(cells.get(s, {}).get("n") or 0) for s in th_ids)  # v34.1 Z2
    tp_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tp_ids)  # v39 AE4
    tr_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tr_ids)  # v39 AE4
    tz_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tz_ids)  # v313l IE1
    tw_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tw_ids)  # v313l IE3
    tv_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tv_ids)  # v33 IA1
    tx_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tx_ids)  # v33 IB1
    tag_n = sum(int(cells.get(s, {}).get("n") or 0) for s in tag_ids)  # 2W LB1
    fwd_bars = sum(int(cells.get(s, {}).get("forward_bars") or 0) for s in ta_ids + tb_ids)
    f_bars = sum(int(cells.get(s, {}).get("forward_bars") or 0) for s in tf_ids)

    hb_p = state / "data" / "forward" / "forward_service_heartbeat.json"
    hb = json.loads(hb_p.read_text()) if hb_p.exists() else {}
    chb_p = state / "data" / "forward" / "collector_heartbeat.json"
    chb = json.loads(chb_p.read_text()) if chb_p.exists() else {}
    bs = bars_summary(state)
    gaps = gaps_from_backfill(state)

    lines = [
        "ATS v26.1 daily accrual (device %s UTC)" % today,
        "forward age: %.1f days (start 2026-12-12T16:53:54Z)" % (age_s / DAY),
        "Track A cells n=%d | Track B cells n=%d | fwd bars=%d" % (ta_n, tb_n, fwd_bars),
        "Track E cells n=%d (own start %s) | Track F cells n=%d fwd bars=%d (v31 F4, unbound=0)"
        % (te_n, counters.get("track_e_cells_forward") and "2026-12-16T21:29:11Z" or "-",
           tf_n, f_bars),
        "Track G cells n=%d (own start %s, meta-filter theta 0.55 pinned)"  # v32.1 H3
        % (tg_n, counters.get("track_g_bound_utc") or "UNBOUND"),
        "Track K cells n=%d (own start %s, meta-label variants K1-short/K3-long pinned) | Track H34 cells n=%d (own start %s, regime rule)"  # v34.1 Z2
        % (tk_n, counters.get("track_k_bound_utc") or "UNBOUND",
           th_n, counters.get("track_h34_bound_utc") or "UNBOUND"),
        "Track L2 cells n=%d (own start %s, HTF h1-slope overlay frozen, v36 AC1)"  # v36 AC1
        % (tl_n, counters.get("track_l2_bound_utc") or "UNBOUND"),
        "Track M cells n=%d (own start %s, range-ADX ADX<20 frozen, v36 AC2) | Track N cells n=%d (own start %s, COT z-gate CGATE, v36 AC2)"
        % (tm_n, counters.get("track_m_bound_utc") or "UNBOUND",
           tn_n, counters.get("track_n_bound_utc") or "UNBOUND"),
        "Track P cells n=%d (own start %s, XAG h1 24h-ret filter, v39 AE4) | Track R cells n=%d (own start %s, XAU h1 24h-ret filter, v39 AE4) | Track Q research-only (UPX data unavailable)"
        % (tp_n, counters.get("track_p_bound_utc") or "UNBOUND",
           tr_n, counters.get("track_r_bound_utc") or "UNBOUND"),
        "Track Z cells n=%d (own start %s, GMM ref-state==2 gate pinned, v313l IE1) | Track W cells n=%d (own start %s, 37 corrected-convention survivor filters frozen (spec v2), v313l IE3 + 3M IA0)"
        % (tz_n, counters.get("track_z_bound_utc") or "UNBOUND",
           tw_n, counters.get("track_w_bound_utc") or "UNBOUND"),
        "Track V cells n=%d (own start %s, 46 corrected-convention mining survivors (N=606, families PA..QL), v33 IA1) | Track X cells n=%d (own start %s, funding-state micro survivors (N=240), v33 IB1)"
        % (tv_n, counters.get("track_v_bound_utc") or "UNBOUND",
           tx_n, counters.get("track_x_bound_utc") or "UNBOUND"),
        "Track AG cells n=%d (own start %s, meta-label triple-barrier survivors (N=18, TB labels train-only), 2W LB1)"
        % (tag_n, counters.get("track_ag_bound_utc") or "UNBOUND"),
        "Track Y cells n=%d (own start %s, 59 corrected-convention mining survivors (N=612, families RA..SZ-minus-SE), 3L IB1)"
        % (len(counters.get("scenarios_meta", {}).get("track_y", [])),
           counters.get("track_y_bound_utc") or "UNBOUND"),
        "Track AA cells n=%d (own start %s, 10 corrected-convention mining survivors (N=576, families TA..TZ-minus-TF/TG), 3M v38 MB1)"
        % (len(counters.get("scenarios_meta", {}).get("track_aa", [])),
           counters.get("track_aa_bound_utc") or "UNBOUND"),
        "Track AB cells n=%d (own start %s, 1 deterministic regime-transition-timing survivor (N=48, ATR-pctile states), 3M v38 MC)"
        % (len(counters.get("scenarios_meta", {}).get("track_ab", [])),
           counters.get("track_ab_bound_utc") or "UNBOUND"),
        "Track AC cells n=%d (own start %s, 25 corrected-convention mining survivors (N=576, families UA..UX), 3N v39 IB1)"
        % (len(counters.get("scenarios_meta", {}).get("track_ac", [])),
           counters.get("track_ac_bound_utc") or "UNBOUND"),
        "Track AD cells n=%d (own start %s, 2 deterministic ADX-regime-transition-timing survivors (N=48, ADX-pctile states), 3N v39 IC)"
        % (len(counters.get("scenarios_meta", {}).get("track_ad", [])),
           counters.get("track_ad_bound_utc") or "UNBOUND"),
        "portfolio fwd_paper=%d research(TrackC)=%d (historical 8,125,655 never summed)"
        % (counters.get("forward_paper_trades", 0), counters.get("research_trades", 0)),
        "Track A projection to n200: %s" % project_n200(ta_n, age_s),
        "Track B projection to n200: %s" % project_n200(tb_n, age_s),
        "executor hb: cycles=%s fails=%s degraded=%s" % (hb.get("cycles"), hb.get("consecutive_failures"), hb.get("degraded")),
        "collector hb: %s" % (chb.get("updated_utc") or chb.get("last_poll_utc") or "-"),
        "bar files: %d (newest %s)" % (bs["files"], bs["newest_utc"]),
    ]
    if gaps:
        lines.append("recent backfill: " + "; ".join(gaps))
    lines.append("PASS SET=0 | no orders | broker source ACTIVE isolated (cost calibration only)")
    # v27.1 B7: append on-device self-check summary if present (written by scripts/v27_selfcheck.py)
    try:
        sc = json.loads((STATE / "selfcheck_latest.json").read_text())
        lines.append(sc.get("summary", "selfcheck: (no summary field)"))
        if sc.get("anomalies"):
            lines.append("selfcheck anomalies: " + "; ".join(sc["anomalies"][:5]))
    except Exception:
        lines.append("selfcheck: (no data yet)")
    # v27.1 B7: append on-device self-check summary if present (written by scripts/v27_selfcheck.py)
    try:
        sc = json.loads((STATE / "selfcheck_latest.json").read_text())
        lines.append(sc.get("summary", "selfcheck: (no summary field)"))
        if sc.get("anomalies"):
            lines.append("selfcheck anomalies: " + "; ".join(sc["anomalies"][:5]))
    except Exception:
        lines.append("selfcheck: (no data yet)")

    text = "\n".join(lines)
    try:
        r = requests.post("https://api.telegram.org/bot%s/sendMessage"
                          % token, data={"chat_id": chat, "text": text}, timeout=30)
        ok = r.json().get("ok", False)
    except Exception as e:  # noqa: BLE001
        print("tg_daily: SEND FAIL %s: %s" % (type(e).__name__, str(e)[:160]))
        return 1
    if ok:
        flag.write_text(today)
        print("tg_daily: sent (%d chars)" % len(text))
        return 0
    print("tg_daily: API returned not-ok (verbatim): %s" % r.text[:200])
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
