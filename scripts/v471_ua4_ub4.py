#!/usr/bin/env python3
"""v47.1 UA4 + UB4: anomaly detection on live shadow journal + gate distances/ETA.
Also the canonical UA4 module logic used by tests/test_v471_anomaly.py."""
import json, pathlib, datetime as dt

PULL = pathlib.Path("/home/z/my-project/device_pull/v471")
J = PULL / "shadow_journal.jsonl"
CELLS = PULL / "cells_v14.jsonl"
COUNTERS = PULL / "counters.json"
OUT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill/data/battery/v471_ua4_ub4.json")


def parse_ts(s):
    for fmt in ("%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            return dt.datetime.strptime(s, fmt).replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    return None


# ---------------- UA4 anomaly monitor (pure functions; used by tests) ----------------
def detect_anomalies(events):
    """Statistical monitor over shadow journal events (EXIT fills + SKIP stream).
    Rules (pre-declared):
      A4.1 slippage outlier: |pnl_r| deviation from per-symbol median > 4 MAD AND exit_label SL/TP
      A4.2 fill-rate drift: NO_FILL_DATA share of last-50 skips > 0.5 and > 2x baseline share
      A4.3 DD spike: drawdown from equity peak > 12% (pre-kill-switch warning zone)
      A4.4 signal drought: no BROKER_DEMO_M1 signal in the last 6h while executor running
    Returns list of anomaly dicts."""
    anoms = []
    exits = [e for e in events if e.get("event") == "EXIT"]
    # A4.1 per-symbol MAD outlier on pnl_r of SL/TP exits — REAL-QUOTE fills only
    # (mock/exchange-label fills are disclosed separately, never alerted: R108/R52)
    real_exits = [e for e in exits if e.get("quotes_label") == "BROKER_DEMO_M1"]
    mock_exits_all = [e for e in exits if e.get("quotes_label") != "BROKER_DEMO_M1"]
    mock_outliers = 0
    mock_by_sym = {}
    for e in mock_exits_all:
        if e.get("exit_label") in ("SL", "TP"):
            mock_by_sym.setdefault(e.get("symbol", "?"), []).append(float(e.get("pnl_r", 0.0)))
    by_sym = {}
    for e in real_exits:
        lab = e.get("exit_label")
        if lab in ("SL", "TP"):
            by_sym.setdefault(e.get("symbol", "?"), []).append(float(e.get("pnl_r", 0.0)))
    for sym, rs in by_sym.items():
        if len(rs) >= 6:
            med = float(np_med(rs))
            mad = float(np_mad(rs))
            if mad > 0:
                for e in real_exits:
                    if e.get("symbol") == sym and e.get("exit_label") in ("SL", "TP"):
                        r = float(e.get("pnl_r", 0.0))
                        if abs(r - med) / mad > 4.0:
                            anoms.append({"rule": "A4.1_slippage_outlier", "symbol": sym,
                                          "pnl_r": r, "median": round(med, 4),
                                          "utc": e.get("utc")})
    for e in exits:
        if e.get("quotes_label") != "BROKER_DEMO_M1" and e.get("exit_label") in ("SL", "TP"):
            r = float(e.get("pnl_r", 0.0))
            sym = e.get("symbol", "?")
            rs = by_sym.get(sym)
            if rs and len(rs) >= 6 and np_mad(rs) > 0 and abs(r - np_med(rs)) / np_mad(rs) > 4.0:
                mock_outliers += 1
                continue
            # no real baseline for this symbol: classify against the MOCK-side baseline
            mrs = mock_by_sym.get(sym)
            if mrs and len(mrs) >= 6 and np_mad(mrs) > 0 and abs(r - np_med(mrs)) / np_mad(mrs) > 4.0:
                mock_outliers += 1
    # A4.2 fill-rate drift
    skips = [e for e in events if e.get("event") == "SKIP"]
    last50 = skips[-50:]
    if len(last50) >= 20:
        share = sum(1 for e in last50 if e.get("reason") == "NO_FILL_DATA") / len(last50)
        base_share = (sum(1 for e in skips[:-50] if e.get("reason") == "NO_FILL_DATA")
                      / max(len(skips) - 50, 1)) if len(skips) > 50 else share
        if share > 0.5 and share > 2 * base_share:
            anoms.append({"rule": "A4.2_fill_rate_drift", "recent_share": round(share, 3),
                          "baseline_share": round(base_share, 3)})
    # A4.3 DD spike
    eqs = [float(e["equity_after"]) for e in events if e.get("equity_after") is not None]
    if len(eqs) >= 10:
        peak = max(eqs)
        dd = (peak - min(eqs)) / peak * 100 if peak > 0 else 0.0
        if dd > 12.0:
            anoms.append({"rule": "A4.3_dd_spike", "dd_pct": round(dd, 2)})
    # A4.4 signal drought (>=6h without real-quote signal)
    sigs = [parse_ts(e.get("utc", "")) for e in events
            if e.get("event") == "SIGNAL_SEEN" and e.get("quotes_label") == "BROKER_DEMO_M1"]
    sigs = [s for s in sigs if s]
    last_ev = parse_ts(events[-1].get("utc", "")) if events else None
    if sigs and last_ev:
        gap_h = (last_ev - max(sigs)).total_seconds() / 3600.0
        if gap_h >= 6.0:
            anoms.append({"rule": "A4.4_signal_drought", "gap_h": round(gap_h, 2),
                          "last_real_signal": max(sigs).isoformat()})
    return anoms, mock_outliers


def np_med(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def np_mad(xs):
    m = np_med(xs)
    return np_med([abs(x - m) for x in xs])


events = []
for ln in J.read_text().strip().splitlines():
    try:
        events.append(json.loads(ln))
    except ValueError:
        pass
anoms, mock_outliers = detect_anomalies(events)

# ---------------- UB4 gate distances from fresh cells ----------------
meta = json.loads(COUNTERS.read_text()).get("scenarios_meta", {})
last = {}
for ln in CELLS.read_text().strip().splitlines():
    try:
        r = json.loads(ln)
    except ValueError:
        continue
    sid = r.get("scenario")
    if sid:
        last[sid] = r

GATE_N = 30
dist = {}
for track, ids in sorted(meta.items()):
    if not ids:
        continue
    rows = []
    for sid in ids:
        row = last.get(sid) or {}
        n = int(row.get("n") or 0)
        dd = row.get("max_dd_pct")
        wr = row.get("win_rate")
        pf = row.get("profit_factor")
        rows.append({"cell": sid, "n": n, "dist_to_30": max(GATE_N - n, 0),
                     "dd_pct": dd, "wr": wr, "pf": pf})
    rows.sort(key=lambda x: -x["n"])
    dist[track] = rows

# accrual rate from live real-quote signals: 45 signals / 21.26h window (from UA0 analysis)
REAL_SIG = 45
WIN_H = 21.26
sig_per_h = REAL_SIG / WIN_H
ub4 = {
    "schema": "v471-UB4-gate-distances",
    "gate_n": GATE_N,
    "real_quote_signal_rate_per_h_rounded3": round(sig_per_h, 3),
    "eta_note": "ETA lower bound = dist / (sig_rate * per-cell share); day-for-day slip while halted (R108). "
                "Per-cell signal share not uniform; distances are the honest primary metric; ETAs are LOWER BOUNDS.",
    "tracks": dist,
}
# highlight key cells
keys = {}
for track, rows in dist.items():
    for r in rows:
        if r["cell"] in ("V10-017853",) or track in ("track_h34", "track_ac", "track_ad", "track_ag", "track_a"):
            keys.setdefault(track, []).append(r)
ub4["highlight"] = keys

out = {
    "schema": "v471-UA4-UB4",
    "generated_utc": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    "ua4_anomalies": anoms,
    "ua4_mock_label_outliers_disclosed_not_alerted": mock_outliers,
    "ua4_disclosure": "A4.1 alerts REAL-QUOTE (BROKER_DEMO_M1) fills only; mock/exchange-label outliers disclosed as counts (R108/R52)",
    "ua4_rules": ["A4.1 slippage outlier >4 MAD (SL/TP fills, per-symbol)",
                  "A4.2 fill-rate drift NO_FILL_DATA >0.5 and >2x baseline (last-50 skips)",
                  "A4.3 DD spike >12% pre-kill-switch warning",
                  "A4.4 real-quote signal drought >=6h"],
    "ub4": ub4,
}
OUT.write_text(json.dumps(out, indent=1) + "\n")
print("WROTE", OUT)
print("UA4 anomalies:", json.dumps(anoms))
for t in ("track_a", "track_h34", "track_ac", "track_ad", "track_ag", "track_k", "track_g"):
    rows = dist.get(t, [])
    print(t, [(r["cell"], r["n"], r["dist_to_30"]) for r in rows[:4]])
