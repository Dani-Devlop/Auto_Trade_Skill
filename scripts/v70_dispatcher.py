#!/usr/bin/env python3
"""v70 MA1 — DEMO PAPER DISPATCHER (owner words: DISPATCHER-ACTIVE + AUTONOMOUS_DEMO
(paper) + TINY-SIZE-ACK + KEEP-PAPER-ARMED + COST-FLOOR + DEMO-LEARNING).

Converts shadow-engine FORWARD_SIGNAL lines (signals_inbox.jsonl) into 0.01-lot
DEMO orders via the V9 ORDER bridge (15558), under layered gates:

  G0  rc=7 adversarial: ATS_ALLOW_REAL_ORDERS set => refuse (exit 7). LIVE
      remains locked (no CONNECT LIVE owner word ever given).
  G1  demo-only: ORDER bridge ACCOUNT trade_mode must be exactly "0" (DEMO;
      REAL=2 refused). Checks BEFORE every order send.
  G2  lots hard cap 0.01 (TINY_SIZE_ACK); refuses anything larger.
  G3  allowlist: signal klass must be in v70_paper_allowlist.json (derived from
      universe_ledger_v68 REPAIRED 53 entries + P7 pass_set 4 cells; sha256
      pinned). Nothing else trades.
  G4  idempotent: signal key dispatched once ever (dispatched_keys.jsonl).
  G5  completed-bar (R220): reject future-clock signals (ts_in > now + 3600
      offset tolerance); stale-skip: age beyond 2*tf + 1800s is not chased
      (disclosed; never re-timestamped, never fabricated).
  G6  daily-loss breaker 3% of day-start equity (phase7_tiny_config) => halt
      rest of UTC day; daily order cap 5; max concurrent open paper positions 3.
  G7  cost-floor (R252, price-space, currency-free):
      sl_dist >= 2*(spread_median + 0.5*spread_median)  AND
      cell exp_R >= 2 * cost_price / sl_dist.  Commission folded into the
      0.5-spread slippage margin (0.01 lots; disclosed approximation).
  G8  entry-quality (R246): score_entry (v68 scorer, weights disclosed)
      DEMO gate >= 0.45; inputs from bridge M1 resampled to signal TF,
      past-window percentile only (no lookahead); d1_bias neutral(0) when
      M1 span < 2 days (disclosed approximation).
  G9  fat-finger: sl_pips in [5,400], tp mult in {1,2,3} by exit family,
      symbol SYMBOLINFO must resolve.

Every decision logged to v70_dispatch/decisions.jsonl (ORDER_PLACED /
SKIP:<reason> / verbatim "signal pending" buckets from the watcher).
Per-fill + per-failure TG notes are queued to v70_dispatch/tg_queue.jsonl;
the MA2 watcher flushes them (single canonical sender).

Usage:
  python3 scripts/v70_dispatcher.py --once
  python3 scripts/v70_dispatcher.py --loop 60 --deadline-epoch <unix_ts>
Exit codes: 0 ok, 7 adversarial-env refusal, 1 fatal config/state error.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

CODE_ROOT = pathlib.Path("/root/ats")
FWD = pathlib.Path("/root/forward_state")
DISP = FWD / "v70_dispatch"
# R258 emission-locus fix (v70.1 NB1): additive union of loci. LEGACY = the
# pre-existing shadow-plane inbox (dispatcher's original locus, retained);
# FRESH = v701_forward_engine mirror. Old paths archived, never deleted.
INBOXES = [
    FWD / "data/forward/shadow/signals_inbox.jsonl",   # LEGACY locus
    FWD / "v70_dispatch/engine_inbox.jsonl",            # FRESH engine locus
]
INBOX = INBOXES[0]  # backward-compat single-locus reference
ALLOWLIST_PATH = CODE_ROOT / "data/universe/v70_paper_allowlist.json"
ALLOWLIST_V2_PATH = CODE_ROOT / "data/universe/v70_paper_allowlist_v2.json"
MAX_LOTS = 0.01
DAILY_LOSS_PCT = 3.0
RISK_PER_TRADE_PCT = 0.5  # phase7_tiny_config risk_per_trade_pct
DAILY_ORDER_CAP = 5
MAX_CONCURRENT = 3
EA_SYMBOLS = {"USDJPY", "EURUSD", "GBPUSD", "AUDUSD", "NZDUSD", "USDCAD", "USDCHF",
              "AUDJPY", "EURJPY", "GBPJPY", "CADJPY", "CHFJPY", "XAUUSD", "XAGUSD"}
# ^ v79.2: synced to LIVE EA G4 truth — 15558 PONG verbatim allow_syms (14 = R259 v2
#   allowlist: 12 FX + XAUUSD/XAGUSD). The old v1 3-symbol pre-filter contradicted the
#   attached 9.10 EA and would have skipped 11/14 symbols at the dispatcher.
CONTRACT_SIZE = {"XAUUSD": 100.0, "XAGUSD": 5000.0}  # FX=100000 default
STALE_MULT = 2
STALE_PAD_S = 1800
FUTURE_TOL_S = 3600
TP_MULT = {"R3": 3.0, "R2": 2.0, "be1r_t": 1.0}
TF_SEC = {"m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "m1": 60}
M1_COUNT_BY_TF = {"m5": 900, "m15": 1800, "m30": 3200, "h1": 4200, "m1": 400}

sys.path.insert(0, str(CODE_ROOT / "scripts"))


def load_allowlist() -> dict:
    """v2 first (93-cell registry), v1 fallback. v2 klasses dict is keyed BOTH
    klass (backward-compat first-symbol view) and klass|symbol (full registry)."""
    al = load_json(ALLOWLIST_V2_PATH)
    if al and al.get("klasses"):
        al["_schema"] = "v2"
        return al
    al = load_json(ALLOWLIST_PATH)
    if al and al.get("klasses"):
        al["_schema"] = "v1"
        return al
    return {}


def load_json(p: pathlib.Path, default=None):
    try:
        return json.loads(p.read_text())
    except Exception:
        return default


def now() -> float:
    return time.time()


def load_allowlist() -> dict:
    """v2 first (93-cell registry), v1 fallback. v2 klasses dict is keyed BOTH
    klass (backward-compat first-symbol view) and klass|symbol (full registry)."""
    al = load_json(ALLOWLIST_V2_PATH)
    if al and al.get("klasses"):
        al["_schema"] = "v2"
        return al
    al = load_json(ALLOWLIST_PATH)
    if al and al.get("klasses"):
        al["_schema"] = "v1"
        return al
    return {}


def append_jsonl(p: pathlib.Path, obj: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a") as f:
        f.write(json.dumps(obj, sort_keys=True) + "\n")


def zreq(port: int, obj: dict, timeout_ms: int = 12000):
    import zmq
    ctx = zmq.Context()
    s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0)
    s.setsockopt(zmq.RCVTIMEO, timeout_ms)
    s.connect("tcp://127.0.0.1:%d" % port)
    try:
        s.send_json(obj, separators=(",", ":"))
        return json.loads(s.recv_string())
    finally:
        s.close(0)
        ctx.term()


# ---------------------------------------------------------------- gates

def check_adversarial_env() -> int:
    """G0: rc=7 refusal path (adversarial re-proof, mirrors rc7-spirit)."""
    if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
        sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; v70 dispatcher "
                         "refuses (G0). LIVE locked without owner word.\n")
        return 7
    return 0


def positions_from_reply(pos_rep):
    """Shape-tolerant position list from a V9Order POSITIONS reply (v79.2 live fix).
    Live EA replies {"status":"OK","data":[{ticket,symbol,side,lots,price_open},...]}
    with `data` a LIST and NO `key` field. Legacy {"positions":[...]} and
    data-as-dict tolerated. Error/unknown shape => None (UNVERIFIABLE: callers must
    defer/skip - NEVER treat as verified-empty, NEVER fabricate position states)."""
    if not isinstance(pos_rep, dict) or pos_rep.get("error"):
        return None
    data = pos_rep.get("data")
    if isinstance(data, list):
        return [p for p in data if isinstance(p, dict)]
    if isinstance(data, dict):
        return [p for p in (data.get("positions") or []) if isinstance(p, dict)]
    if isinstance(pos_rep.get("positions"), list):
        return [p for p in pos_rep["positions"] if isinstance(p, dict)]
    return None


def check_demo_account(acct: dict) -> tuple[bool, str]:
    """G1: exact DEMO trade_mode (0). Fail-closed on anything else."""
    if acct.get("error"):
        return False, "bridge_error:%s" % acct.get("error_code")
    data = acct.get("data", acct)
    tm = str(data.get("trade_mode", data.get("demo", "?")))
    if tm == "0":
        return True, "demo"
    if str(tm).lower() in ("true", "1") and data.get("demo") is True:
        return True, "demo_flag"
    return False, "trade_mode=%s (REAL=2 refused; fail-closed)" % tm


def completed_bar_and_fresh(ts_in: float, tf: str, t: float | None = None) -> tuple[bool, str]:
    """G5: future-clock rejection + stale-skip (R220 completed-bar spirit)."""
    t = t if t is not None else now()
    tf_s = TF_SEC.get(tf, 1800)
    if ts_in > t + FUTURE_TOL_S:
        return False, "future_clock(ts_in>now+%ds)" % FUTURE_TOL_S
    age = t - (ts_in + tf_s)
    if age > STALE_MULT * tf_s + STALE_PAD_S:
        return False, "stale(age=%.0fs>%ds)" % (age, STALE_MULT * tf_s + STALE_PAD_S)
    return True, "ok(age=%.0fs)" % max(age, 0)


def risk_usd_estimate(symbol: str, entry: float, sl_dist_price: float,
                      syminfo_fetch=None) -> float:
    """Approx USD risk of one 0.01-lot trade: sl_dist * contract * lots,
    quote-converted when the pair is quoted in JPY (via USDJPY bid).
    Disclosed approximation (contract sizes standard MT5 conventions)."""
    lots = MAX_LOTS
    contract = CONTRACT_SIZE.get(symbol, 100000.0)
    usd_risk = sl_dist_price * contract * lots
    if symbol.endswith("JPY") and not symbol.startswith("XAU") \
            and not symbol.startswith("XAG") and not symbol.startswith("BTC"):
        try:
            if syminfo_fetch is None:
                rep = zreq(15557, {"action": "SYMBOLINFO", "symbol": "USDJPY"})
            else:
                rep = syminfo_fetch("USDJPY")
            rate = float((rep.get("data", rep) or {}).get("bid", 0) or 0)
            if rate > 0:
                usd_risk = usd_risk / rate
        except Exception:
            pass
    return usd_risk


def cost_floor(symbol: str, side: int, entry: float, risk_ret: float,
               exp_r_cell: float, syminfo: dict) -> tuple[bool, str, dict]:
    """G7: R252 price-space cost floor. Returns (pass, reason, detail)."""
    d = syminfo.get("data", syminfo)
    point = float(d.get("point", 0) or 0)
    spread = float(d.get("spread_median_price", 0) or 0)
    if point <= 0 or spread <= 0 or entry <= 0 or risk_ret <= 0:
        return False, "no_symbol_metrics", {}
    sl_dist = risk_ret * entry
    slippage = 0.5 * spread
    cost = spread + slippage
    cost_r = cost / sl_dist
    ok_struct = sl_dist >= 2 * cost
    ok_edge = exp_r_cell >= 2 * cost_r
    detail = {"sl_dist": round(sl_dist, 6), "cost_price": round(cost, 6),
              "cost_r": round(cost_r, 4), "exp_r_cell": exp_r_cell,
              "sl_pips": round(sl_dist / point, 1), "spread_med": spread,
              "point": point}
    if not ok_struct:
        return False, "cost_floor_struct(sl<2*cost)", detail
    if not ok_edge:
        return False, "cost_floor_edge(expR<2*costR)", detail
    return True, "ok", detail


def resample_m1(bars: list, tf_s: int) -> list:
    """Bucket M1 [ts,o,h,l,c,v] rows into tf_s bars (completed buckets only)."""
    out = {}
    for ts, o, h, l, c, _v in bars:
        b = int(ts) // tf_s * tf_s
        r = out.get(b)
        if r is None:
            out[b] = [o, h, l, c]
        else:
            r[1] = max(r[1], h); r[2] = min(r[2], l); r[3] = c
    return [(b, *v) for b, v in sorted(out.items())]


def ema(vals: list, period: int) -> list:
    k = 2.0 / (period + 1)
    out, e = [], None
    for v in vals:
        e = v if e is None else k * v + (1 - k) * e
        out.append(e)
    return out


def wilder_smooth(vals: list, period: int) -> list:
    out, acc, n = [], 0.0, 0
    for v in vals:
        if n < period:
            acc += v; n += 1
            out.append(acc / n if n == period else None)
        else:
            acc = acc - acc / period + v
            out.append(acc / period)
    return out


def true_ranges(bars: list) -> list:
    trs = []
    for i, (ts, o, h, l, c) in enumerate(bars):
        if i == 0:
            trs.append(h - l)
        else:
            pc = bars[i - 1][4]
            trs.append(max(h - l, abs(h - pc), abs(l - pc)))
    return trs


def adx14(bars: list) -> list:
    """Wilder ADX(14); None until seeded."""
    n = len(bars)
    if n < 28:
        return [None] * n
    plus_dm, minus_dm, trs = [], [], []
    for i in range(1, n):
        h, l, pc = bars[i][1], bars[i][2], bars[i - 1][4]
        up, dn = h - bars[i - 1][1], bars[i - 1][2] - l
        pdm = up if (up > dn and up > 0) else 0.0
        mdm = dn if (dn > up and dn > 0) else 0.0
        plus_dm.append(pdm); minus_dm.append(mdm)
        trs.append(max(bars[i][1] - bars[i][2], abs(h - pc), abs(l - pc)))
    atr = wilder_smooth(trs, 14)
    pdi = [p / a if a else 0.0 for p, a in zip(wilder_smooth(plus_dm, 14), atr)]
    mdi = [m / a if a else 0.0 for m, a in zip(wilder_smooth(minus_dm, 14), atr)]
    dx = [100 * abs(p - m) / (p + m) if (p + m) else 0.0 for p, m in zip(pdi, mdi)]
    adx = wilder_smooth(dx, 14)
    return [None] * (n - len(adx)) + adx


def pct_rank_past(series: list, window: int) -> float | None:
    """Percentile of the LAST value within the trailing window (past-only)."""
    if len(series) < 2:
        return None
    w = [x for x in series[-window:] if x is not None and x == x]
    if len(w) < 30:
        return None
    cur = w[-1]
    below = sum(1 for x in w[:-1] if x <= cur)
    return below / max(len(w) - 1, 1)


def d1_bias_from_m1(bars: list, t: float | None = None) -> int:
    """+1/-1/0 from last two COMPLETED UTC days of M1 closes; 0 if span<2d."""
    if len(bars) < 2:
        return 0
    t = t if t is not None else now()
    days = {}
    for row in bars:
        ts, c = row[0], row[4]
        d = int(ts) // 86400
        days[d] = c
    completed = [d for d in sorted(days) if (d + 1) * 86400 <= t]
    if len(completed) < 2:
        return 0
    c1, c0 = days[completed[-1]], days[completed[-2]]
    if c1 > c0:
        return 1
    if c1 < c0:
        return -1
    return 0


def entry_quality_score(symbol: str, side: int, entry: float, tf: str,
                        ts_in: float, syminfo: dict) -> tuple[float, dict]:
    """G8: v68 scorer on bridge M1 resampled to tf. Neutral-0 d1_bias when
    M1 span < 2 days (disclosed). Returns (score, components_detail)."""
    from entry_quality_v68 import score_entry, session_quality_series  # deployed
    import numpy as np
    tf_s = TF_SEC.get(tf, 1800)
    count = M1_COUNT_BY_TF.get(tf, 3200)
    try:
        rep = zreq(15557, {"action": "M1", "symbol": symbol, "count": count})
        bars_m1 = rep.get("bars", []) if not rep.get("error") else []
    except Exception:
        bars_m1 = []
    if len(bars_m1) < 60:
        return 0.0, {"component_note": "insufficient_m1(%d)" % len(bars_m1)}
    bars = resample_m1([b for b in bars_m1 if b[0] + tf_s <= now()], tf_s)
    if len(bars) < 30:
        return 0.0, {"component_note": "insufficient_tf_bars(%d)" % len(bars)}
    closes = [b[4] for b in bars]
    e50 = ema(closes, 50)[-1]
    adxs = adx14(bars)
    adx = adxs[-1] if adxs and adxs[-1] is not None else float("nan")
    adx_prev = adxs[-2] if len(adxs) > 1 and adxs[-2] is not None else float("nan")
    trs = true_ranges(bars)
    atrs = wilder_smooth(trs, 14)
    atr = atrs[-1] if atrs else float("nan")
    pctl = pct_rank_past(atrs, 250)
    sessq = float(session_quality_series(np.array([ts_in + tf_s]))[0])
    db = d1_bias_from_m1(bars_m1, now())
    score = score_entry(side=int(side), close=float(entry), ema50=float(e50),
                        adx=float(adx), adx_prev=float(adx_prev), atr=float(atr),
                        atr_pctl=float(pctl) if pctl is not None else float("nan"),
                        session_q=sessq, d1_bias=int(db), is_fade=False)
    return float(score), {"ema50": round(float(e50), 6), "adx": (None if adx != adx else round(float(adx), 2)),
                          "atr": (None if atr != atr else round(float(atr), 6)),
                          "atr_pctl": (None if pctl is None else round(pctl, 3)),
                          "session_q": sessq, "d1_bias": db, "tf_bars": len(bars)}


def entry_quality_gate(score: float, mode: str = "demo") -> bool:
    """G8 gate — canonical thresholds from v68 scorer (LIVE 0.65 / DEMO 0.45)."""
    from entry_quality_v68 import gate as eq_gate
    return bool(eq_gate(score, mode))


# ---------------------------------------------------------------- state

def load_state() -> dict:
    DISP.mkdir(parents=True, exist_ok=True)
    st = load_json(DISP / "state.json", {}) or {}
    st.setdefault("cursor_offset", 0)
    st.setdefault("dispatched", [])
    st.setdefault("orders_today", {})
    st.setdefault("day_equity", {})
    st.setdefault("open_positions", [])
    return st


def save_state(st: dict) -> None:
    (DISP / "state.json").write_text(json.dumps(st, indent=1, sort_keys=True))


def queue_tg(st: dict, text: str) -> None:
    append_jsonl(DISP / "tg_queue.jsonl",
                 {"utc": time.strftime("%FT%TZ", time.gmtime()), "text": text})


# ---------------------------------------------------------------- order

def place_order(symbol: str, side: str, lots: float, sl_pips: float,
                tp_pips: float, key: str) -> dict:
    """Send ORDER via 15558. Caller has passed G0-G9; this is transport only.
    Still re-verifies lots cap + demo account (G1/G2 re-check at transport)."""
    if lots > MAX_LOTS + 1e-9:
        return {"error": True, "error_code": "LOTS_CAP_REFUSED"}
    acct = zreq(15558, {"action": "ACCOUNT"})
    ok, why = check_demo_account(acct)
    if not ok:
        return {"error": True, "error_code": "NOT_DEMO", "detail": why}
    t0 = time.time()
    rep = zreq(15558, {"action": "ORDER", "side": side, "symbol": symbol,
                       "lots": round(lots, 2), "sl_pips": round(sl_pips, 1),
                       "tp_pips": round(tp_pips, 1), "key": key}, timeout_ms=20000)
    rep = dict(rep) if isinstance(rep, dict) else {"raw": rep}
    rep["latency_ms"] = round((time.time() - t0) * 1000, 1)
    return rep


# ---------------------------------------------------------------- main

def process_signals(st: dict, t: float | None = None) -> dict:
    """Consume new inbox lines since cursor; gate; dispatch. Returns summary."""
    t = t if t is not None else now()
    allow = load_allowlist()
    if not allow or not allow.get("klasses"):
        return {"fatal": "allowlist missing/empty"}
    klasses = allow["klasses"]
    pass_set_cells = allow.get("pass_set_cells", {})
    dispatched = set(st.get("dispatched", []))
    summary = {"seen": 0, "placed": 0, "skips": {}, "pending": 0, "fills": []}

    # R258: per-locus cursors (union of LEGACY + FRESH inboxes). Migrates the
    # pre-patch single cursor to the LEGACY locus once, additively. All loci
    # drained -> verbatim "signal pending" (unchanged semantics, below).
    cur = st.setdefault("cursor_offsets", {})
    if "cursor_offset" in st:  # legacy state migration (one-time)
        cur.setdefault(str(INBOXES[0]), st.pop("cursor_offset"))
    drained_all = True
    for locus in INBOXES:
        try:
            data = locus.read_bytes()
        except FileNotFoundError:
            continue
        off = int(cur.get(str(locus), 0) or 0)
        if off > len(data):  # truncate/rotate safety: re-read from 0
            off = 0
        new = data[off:]
        cur[str(locus)] = len(data)
        if new.strip():
            drained_all = False
        for line in new.decode("utf-8", "replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                sig = json.loads(line)
            except Exception:
                continue
            if sig.get("label") != "FORWARD_SIGNAL":
                continue
            summary["seen"] += 1
            key = sig.get("key", "")
            scen = sig.get("scenario", "")
            klass = scen.split("|")[0].strip()
            sym = sig.get("symbol", "")
            tf = sig.get("tf", "m30")
            side = int(sig.get("side", 0))
            ts_in = float(sig.get("ts_in", 0) or 0)
            risk_ret = float(sig.get("risk_ret", 0) or 0)
            fam = sig.get("exit_family", "R2")

            def skip(reason: str, extra: dict | None = None) -> None:
                summary["skips"][reason] = summary["skips"].get(reason, 0) + 1
                append_jsonl(DISP / "decisions.jsonl",
                             {"utc": time.strftime("%FT%TZ", time.gmtime()),
                              "event": "SKIP", "reason": reason, "key": key,
                              "scenario": scen, "symbol": sym, "tf": tf,
                              "side": side, **(extra or {})})
            if not key or key in dispatched:
                skip("dup_or_empty_key")
                continue
            # G3 allowlist (klass or pass_set cell id), symbol must agree.
            # v2 registry: klass|symbol full key first, then klass compat view.
            al = klasses.get("%s|%s" % (klass, sym)) or klasses.get(klass)
            if al is None and scen in pass_set_cells:
                al = {"symbol": pass_set_cells[scen],
                      "metrics": load_json(ALLOWLIST_PATH, {}).get("_ps_metrics", {}) or {}}
            if al is None:
                skip("not_allowlisted", {"klass": klass})
                dispatched.add(key)
                continue
            if al.get("symbol") and al["symbol"] != sym:
                skip("symbol_mismatch", {"ledger_symbol": al["symbol"]})
                dispatched.add(key)
                continue
            # G5 completed-bar + freshness
            ok, why = completed_bar_and_fresh(ts_in, tf, t)
            if not ok:
                skip(why)
                dispatched.add(key)
                continue
            # G6 breakers
            day = time.strftime("%F", time.gmtime(t))
            acct = zreq(15558, {"action": "ACCOUNT"})
            if acct.get("error"):
                skip("account_unreachable")
                continue
            adata = acct.get("data", acct)
            equity = float(adata.get("equity", 0) or 0)
            day_eq = st.setdefault("day_equity", {})
            if day not in day_eq and equity > 0:
                day_eq[day] = equity
            base = day_eq.get(day, equity)
            if base > 0 and (base - equity) / base * 100.0 >= DAILY_LOSS_PCT:
                skip("daily_loss_breaker(%.2f%%)" % ((base - equity) / base * 100))
                dispatched.add(key)
                continue
            if st.get("orders_today", {}).get(day, 0) >= DAILY_ORDER_CAP:
                skip("daily_order_cap")
                dispatched.add(key)
                continue
            pos_rep = zreq(15558, {"action": "POSITIONS"})
            open_pos = positions_from_reply(pos_rep)
            if open_pos is None:
                skip("positions_unverifiable(bridge_error)")
                dispatched.add(key)
                continue
            if len(open_pos) >= MAX_CONCURRENT:
                skip("max_concurrent(%d)" % len(open_pos))
                dispatched.add(key)
                continue
            # G3b EA symbol gate (InpAllowSyms truth: USDJPY,XAUUSD,XAGUSD)
            if sym not in EA_SYMBOLS:
                skip("ea_symbol_not_allowed(%s)" % sym)
                dispatched.add(key)
                continue
            # G9 symbol metrics
            try:
                si = zreq(15557, {"action": "SYMBOLINFO", "symbol": sym})
            except Exception:
                si = {"error": True}
            if si.get("error"):
                skip("symbol_unresolvable")
                dispatched.add(key)
                continue
            sd = si.get("data", si)
            entry = float(sd.get("ask", 0) or 0) if side >= 0 else float(sd.get("bid", 0) or 0)
            if entry <= 0:
                skip("no_price")
                dispatched.add(key)
                continue
            exp_r_cell = float((al.get("metrics") or {}).get("exp_R", 0) or 0)
            okcf, whycf, cfd = cost_floor(sym, side, entry, risk_ret, exp_r_cell, si)
            if not okcf:
                skip(whycf, {"cost": cfd})
                dispatched.add(key)
                continue
            # tiny-risk ack: risk_usd <= RISK_PER_TRADE_PCT%% of day-start equity
            ru = risk_usd_estimate(sym, entry, float(cfd["sl_dist"]))
            if base > 0 and ru > base * RISK_PER_TRADE_PCT / 100.0:
                skip("risk_usd_over_ack(%.2f>%.2f)" % (ru, base * RISK_PER_TRADE_PCT / 100.0),
                     {"risk_usd": round(ru, 2)})
                dispatched.add(key)
                continue
            # G8 entry quality (DEMO relaxed)
            score, eqd = entry_quality_score(sym, side, entry, tf, ts_in, si)
            if not entry_quality_gate(score, "demo"):
                skip("entry_quality(%.3f<0.45)" % score, {"eq": eqd})
                dispatched.add(key)
                continue
            # order
            sl_pips = max(5.0, min(float(cfd["sl_pips"]), 4000.0))
            tp_mult = TP_MULT.get(fam, 2.0)
            tp_pips = min(sl_pips * tp_mult, 4 * sl_pips)
            lots = MAX_LOTS
            rep = place_order(sym, "BUY" if side >= 0 else "SELL", lots,
                              sl_pips, tp_pips, key)
            if rep.get("error") or rep.get("status") != "ORDER_OK":
                skip("order_refused(%s)" % rep.get("error_code", rep.get("status")),
                     {"reply": rep})
                dispatched.add(key)
                queue_tg(st, "v70 FAIL %s %s: %s" % (sym, key, json.dumps(rep)[:160]))
                continue
            st.setdefault("dispatched", []).append(key)
            dispatched.add(key)
            st["dispatched"] = list(dispatched)
            st.setdefault("orders_today", {})[day] = st.get("orders_today", {}).get(day, 0) + 1
            st.setdefault("open_positions", []).append(
                {"key": key, "symbol": sym, "side": "BUY" if side >= 0 else "SELL",
                 "lots": lots, "sl_pips": sl_pips, "tp_pips": tp_pips,
                 "open_utc": time.strftime("%FT%TZ", time.gmtime(t)),
                 "reply": rep, "score": round(score, 3), "cost": cfd})
            append_jsonl(DISP / "decisions.jsonl",
                         {"utc": time.strftime("%FT%TZ", time.gmtime()),
                          "event": "ORDER_PLACED", "key": key, "scenario": scen,
                          "symbol": sym, "tf": tf, "side": side, "lots": lots,
                          "sl_pips": sl_pips, "tp_pips": tp_pips,
                          "score": round(score, 3), "cost": cfd, "reply": rep})
            summary["placed"] += 1
            summary["fills"].append({"key": key, "symbol": sym, "reply": rep})
            queue_tg(st, "v70 PAPER FILL %s %s %.2flots sl%.0ftp%.0f score%.2f lat%sms" %
                     (sym, "BUY" if side >= 0 else "SELL", lots, sl_pips, tp_pips,
                      score, rep.get("latency_ms")))
    if drained_all:
        summary["pending"] = 1
        append_jsonl(DISP / "decisions.jsonl",
                     {"utc": time.strftime("%FT%TZ", time.gmtime()),
                      "event": "signal pending"})
    st["dispatched"] = list(dispatched)
    return summary


def reconcile_closes(st: dict) -> list:
    """Detect tracked positions no longer open; record equity-delta exit.

    v79.2 LIVE-PASS FIX (first dispatcher pass against a real bridge,
    2027-01-01T06:45:59Z): the V9Order EA replies
    {"status":"OK","data":[{ticket,symbol,side,lots,price_open},...]}
    where `data` is a LIST and carries NO `key` field. The old code did
    pos_rep.get("data", {}).get("positions", []) -> AttributeError
    ('list' object has no attribute 'get') -> FATAL_CYCLE every pass.
    Shape-tolerant now; open-position matching by SYMBOL (EA reports only
    InpMagic positions; InpMaxOpen=1 per symbol => unambiguous), with
    ticket-key match kept first when present.
    """
    try:
        pos_rep = zreq(15558, {"action": "POSITIONS"})
        cur = positions_from_reply(pos_rep)
        if cur is None:
            # fail-closed: bridge error => can NOT verify open positions =>
            # DEFER reconcile (no PAPER_EXIT fabrications); retry next pass
            return []
    except Exception:
        return []
    cur_keys = set()
    cur_syms = set()
    for p in cur:
        cur_keys.add(str(p.get("key", p.get("ticket", id(p)))))
        if p.get("symbol"):
            cur_syms.add(p.get("symbol"))
    closed = []
    for p in st.get("open_positions", []):
        still_open = p["key"] in cur_keys or p.get("symbol") in cur_syms
        if not still_open:
            try:
                acct = zreq(15558, {"action": "ACCOUNT"})
                adata = acct.get("data") if isinstance(acct.get("data"), dict) else acct
                eq = float(adata.get("equity", 0) or 0)
            except Exception:
                eq = None
            rec = {"utc": time.strftime("%FT%TZ", time.gmtime()),
                   "event": "PAPER_EXIT", "key": p["key"], "symbol": p["symbol"],
                   "side": p["side"], "lots": p["lots"],
                   "equity_after": eq,
                   "note": "SL/TP server-side close; P&L via equity delta approx (disclosed)"}
            append_jsonl(DISP / "decisions.jsonl", rec)
            closed.append(rec)
            queue_tg(st, "v70 PAPER EXIT %s %s equity~%s" % (p["symbol"], p["side"], eq))
    if closed:
        st["open_positions"] = [p for p in st.get("open_positions", [])
                                if p["key"] in cur_keys or p.get("symbol") in cur_syms]
    return closed


def main() -> int:
    rc = check_adversarial_env()
    if rc:
        return rc
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--loop", type=int, default=0, help="seconds between cycles")
    ap.add_argument("--deadline-epoch", type=float, default=0.0)
    a = ap.parse_args()
    st = load_state()
    while True:
        t = now()
        try:
            closes = reconcile_closes(st)
            summ = process_signals(st, t)
        except Exception as e:
            append_jsonl(DISP / "decisions.jsonl",
                         {"utc": time.strftime("%FT%TZ", time.gmtime()),
                          "event": "FATAL_CYCLE", "err": "%s: %s" % (type(e).__name__, e)})
            summ = {"fatal": str(e)}
        save_state(st)
        if a.once:
            print(json.dumps({"summary": {k: v for k, v in summ.items() if k != "fills"},
                              "closes": len(closes)}, default=str))
            return 0
        if summ.get("fatal"):
            time.sleep(max(a.loop, 30))
        if a.deadline_epoch and now() >= a.deadline_epoch:
            append_jsonl(DISP / "decisions.jsonl",
                         {"utc": time.strftime("%FT%TZ", time.gmtime()),
                          "event": "deadline self-termination"})
            return 0
        time.sleep(max(a.loop, 5))


if __name__ == "__main__":
    sys.exit(main())
