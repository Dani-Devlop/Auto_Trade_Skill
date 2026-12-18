#!/usr/bin/env python3
"""v45.1 GB1 SHADOW-DEMO ENGINE (R52) — simulated fills on REAL broker demo quotes.

Owner words (v45.1, message 2026-12-19): AUTHORIZE SHADOW-DEMO ; AUTHORIZE
LIVE-READINESS PACKAGE ; TARGET 60-74%.

R52 CONTRACT (verbatim): "SHADOW-DEMO never places real orders; simulated fills
on real demo quotes; rc=7; journal tamper-evident."

HARD GUARDS (R52, checked first, non-bypassable):
  - This file contains NO order-placement code path (structural: grep-able).
  - If env ATS_ALLOW_REAL_ORDERS is set to ANY value at startup -> exit 7.
  - Any --place-orders / --live / --real argument -> exit 7 (unknown option).
  - forward_demo_trades counter is NEVER touched by this engine (separate
    namespace; the executor owns counters; shadow writes only under
    data/forward/shadow/).

INPUTS (priority order, source labeled in every record):
  1. REAL broker demo quotes: data/forward/broker/wire/M1_<SYM>.csv
     (written by the DATA-ONLY MT5 bridge, MetaQuotes-Demo server) and
     data/forward/broker/broker_spread_snapshots.jsonl (REAL demo SYMBOLINFO
     bid/ask).  Label: SOURCE=BROKER_DEMO_M1.
  2. REAL exchange M1 bars (sandbox/backfill proxy when the bridge is down):
     data/forward/bars/{bnc,yah}_<sym>_m1_<date>.csv.gz (repo holds crypto m1
     from Binance; FX/metals m1 exists only on device via the bridge).
     Label: SOURCE=EXCHANGE_M1.
  3. Synthetic quotes: --selftest path ONLY.  Label: SOURCE=SYNTHETIC_MOCK.
     Never mixed into a REAL record silently.

SIGNALS: data/forward/shadow/signals_inbox.jsonl — one JSON line per counted
forward trade, appended by the v45 executor patch (fail-open, dedup key
scenario+ts_in+side; see v14_executor.py).  --mock-inbox appends synthetic
lines labeled MOCK_SANDBOX (validation only; requires --allow-mock).

FILL MODEL (conservative, fixed constants, no learned parameters):
  - entry bar = first M1 bar with ts > signal ts_in (next-bar entry).
  - long fills at ask = mid + spread/2 + slip ; short fills at
    bid = mid - spread/2 - slip.  slip = max(0.25 * spread, 0.0001 * mid).
  - spread = median spread (price units) of the symbol's REAL demo
    SYMBOLINFO snapshots; if none exist, documented per-class default
    (label MODEL_DEFAULT_SPREAD).
  - SL = entry - side * risk_dist ; risk_dist = risk_ret * entry
    (risk_ret carried verbatim from the engine signal).
  - exit families: be1r_t -> TP 1.0R with SL moved to breakeven once +1R
    touched, then trailing stop = extreme_close -/+ 2 * mean(abs(close diff
    over last 20 bars)); R2/R3/R4/R5 -> fixed TP at k*R; anything else ->
    1.0R TP (label MODEL_DEFAULT_EXIT).
  - same-bar SL/TP conflict -> SL first (conservative).
  - max_hold 480 M1 bars -> close at bar close (label MAX_HOLD_EXIT);
    bars end while open -> close at last close (label END_OF_DATA).
  - commission 0.00002 of notional per side, converted to R by risk_dist
    (label MODEL_DEFAULT_COMMISSION); swap not modeled (holds < 1 day so
    far; disclosed).

RISK MANAGER (mirrors executor LIMITS + GB2 sizing plan):
  risk_frac 0.0025 (0.25%/trade demo sizing plan), max_concurrent_symbols 3,
  max_entries_per_utc_day 7, pause_after_consecutive_losses 3 -> ONE-SHOT
  cooldown: the 3rd consecutive loss sets pause_until = exit_ts + 240 min;
  entries with ts_in < pause_until are skipped (SKIP_LOSS_PAUSE) and the
  counter resets when the pause is consumed (documented simulation choice;
  a permanent block would deadlock a recompute-only engine).
  kill_switch_dd_pct 15.0 (from session peak equity; HALT blocks NEW entries,
  open positions still walk to their exits — flatten is NOT simulated silently).

JOURNAL (tamper-evident): data/forward/shadow/shadow_journal.jsonl, append-only.
Each line: {"seq": n, "prev": <sha of previous line>, "sha": sha256(prev+body),
...event...}.  Genesis prev = 64 zeros.  --verify-journal recomputes the chain.

OUTPUTS: shadow_journal.jsonl, shadow_track_record.json, shadow_pnl_curve.csv,
shadow_summary.json (dashboard input).  All under data/forward/shadow/.

Device runbook (REAL demo quotes, sustained): docs/bridge/v45_checkpoints/
GB1_shadow_demo_engine.md.  Sandbox validation run is labeled
MOCK_SANDBOX_VALIDATION (real exchange M1 bars, synthetic signals).

Exit codes: 0 ok, 3 data missing, 4 kill-switch fired, 5 journal corrupt,
7 real-order lock.
Usage:
  /usr/bin/python3 scripts/v45_shadow_engine.py --run
  /usr/bin/python3 scripts/v45_shadow_engine.py --selftest
  /usr/bin/python3 scripts/v45_shadow_engine.py --verify-journal
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
SHADOW = ROOT / "data" / "forward" / "shadow"
BROKER = ROOT / "data" / "forward" / "broker"
BARS = ROOT / "data" / "forward" / "bars"
GENESIS = "0" * 64

# ---- hard guard (R52) --------------------------------------------------------
if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; shadow engine must "
                     "never run under a real-order unlock (R52)\n")
    sys.exit(7)

DEMO_EQUITY = 3000.0
RISK_FRAC = 0.0025
MAX_CONCURRENT_SYMBOLS = 3
MAX_ENTRIES_PER_DAY = 7
PAUSE_AFTER_CONSEC_LOSSES = 3
PAUSE_COOLDOWN_MIN = 240
KILL_SWITCH_DD_PCT = 15.0
MAX_HOLD_BARS = 480
COMMISSION_FRAC = 0.00002
SPREAD_DEFAULTS = {"fx": 0.00020, "metal": 0.30}
SHADOW_CLASS = {"XAUUSD": "metal", "XAGUSD": "metal", "EURUSD": "fx", "GBPUSD": "fx",
                "USDJPY": "fx", "CHFJPY": "fx", "AUDJPY": "fx", "EURJPY": "fx",
                "GBPCHF": "fx", "SPXUSD": "fx"}
TP_R_BY_FAMILY = {"be1r_t": 1.0, "R2": 2.0, "R3": 3.0, "R4": 4.0, "R5": 5.0}

_SYNTHETIC_BOOK = {}  # selftest-only injection (labeled SYNTHETIC_MOCK)
_CHAIN = {"sha": GENESIS, "init": False}


def asset_class(sym: str) -> str:
    if sym.endswith("USDT"):
        return "crypto"
    return SHADOW_CLASS.get(sym, "fx")


def model_default_spread(sym: str, mid: float) -> tuple:
    if asset_class(sym) == "crypto" or mid <= 0:
        return 0.0005 * max(mid, 1e-9), "MODEL_DEFAULT_SPREAD"
    return SPREAD_DEFAULTS[asset_class(sym)], "MODEL_DEFAULT_SPREAD"


# ---- journal (tamper-evident) --------------------------------------------------
def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _sha_record(prev: str, core: dict) -> str:
    return hashlib.sha256((prev + _canon(core)).encode("utf-8")).hexdigest()


def journal_append(fh, body: dict) -> dict:
    """Append one hash-chained record; updates the in-memory chain pointer."""
    seq = body["_seq"]
    prev = body["_prev"]
    core = {k: v for k, v in body.items() if not k.startswith("_")}
    line = {"seq": seq, "prev": prev, "sha": _sha_record(prev, core)}
    line.update(core)
    fh.write(_canon(line) + "\n")
    _CHAIN["sha"] = line["sha"]
    return line


def journal_verify(path: pathlib.Path) -> dict:
    if not path.exists():
        return {"ok": True, "lines": 0, "detail": "absent"}
    prev = GENESIS
    n = 0
    with open(path) as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            rec = json.loads(raw)
            if rec.get("seq") != n or rec.get("prev") != prev:
                return {"ok": False, "lines": n, "detail": "chain break at line %d" % n}
            core = {k: v for k, v in rec.items() if k not in ("seq", "prev", "sha")}
            if _sha_record(prev, core) != rec.get("sha"):
                return {"ok": False, "lines": n, "detail": "sha mismatch at line %d" % n}
            prev = rec["sha"]
            n += 1
    return {"ok": True, "lines": n, "detail": "chain verified"}


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# ---- quote loading ---------------------------------------------------------------
def _dedup_rows(rows) -> np.ndarray:
    a = np.array(rows, dtype=np.float64)
    _, idx = np.unique(a[:, 0], return_index=True)
    return a[idx]


def _read_wire_csv(path: pathlib.Path):
    """M1_<SYM>.csv from the bridge: ts,o,h,l,c[,v] rows (ts epoch seconds)."""
    if not path.exists():
        return None
    rows = []
    with open(path) as fh:
        for raw in fh:
            parts = raw.strip().split(",")
            if len(parts) < 5:
                continue
            try:
                ts = int(float(parts[0]))
                o, h, l, c = (float(x) for x in parts[1:5])
            except ValueError:
                continue
            rows.append((ts, o, h, l, c))
    return _dedup_rows(rows) if rows else None


def _read_bars_gz(sym: str):
    """{bnc,yah}_<sym>_m1_<date>.csv.gz exchange M1 (sandbox/backfill proxy)."""
    import gzip
    cands = sorted({sym, sym.upper(), sym.lower()})
    files = []
    for s in cands:
        files += sorted(BARS.glob("bnc_%s_m1_*.csv.gz" % s))
        files += sorted(BARS.glob("yah_%s_m1_*.csv.gz" % s))
    if not files:
        return None
    rows = []
    for f in files:
        try:
            with gzip.open(f, "rt") as fh:
                first = fh.readline()
                parts = first.strip().split(",")
                header = True
                try:
                    int(float(parts[0]))
                    header = False  # no header row (bnc_ files)
                except (ValueError, IndexError):
                    header = True
                raws = [] if header else [first]
                for raw in fh:
                    raws.append(raw)
                for raw in raws:
                    parts = raw.strip().split(",")
                    if len(parts) < 5:
                        continue
                    try:
                        ts = int(float(parts[0]))
                        o, h, l, c = (float(x) for x in parts[1:5])
                    except ValueError:
                        continue
                    rows.append((ts, o, h, l, c))
        except OSError:
            continue
    return _dedup_rows(rows) if rows else None


def load_spreads() -> dict:
    """Median REAL demo spread (price units) per symbol from SYMBOLINFO snapshots."""
    out = {}
    p = BROKER / "broker_spread_snapshots.jsonl"
    if not p.exists():
        return out
    per_sym = {}
    with open(p) as fh:
        for raw in fh:
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            if rec.get("kind") != "SYMBOLINFO":
                continue
            d = rec.get("derived") or {}
            sp = d.get("spread_price_units")
            name = rec.get("name")
            if name and isinstance(sp, (int, float)) and sp > 0:
                per_sym.setdefault(name, []).append(float(sp))
    for name, vals in per_sym.items():
        out[name] = float(np.median(vals))
    return out


class QuoteBook:
    """M1 bars per symbol, merged from the best available source, labeled."""

    def __init__(self, spreads: dict):
        self.spreads = spreads
        self.bars = {}
        self.labels = {}

    def ensure(self, sym: str):
        if sym in self.bars:
            return self.labels[sym]
        if sym in _SYNTHETIC_BOOK:
            self.bars[sym] = _SYNTHETIC_BOOK[sym]
            self.labels[sym] = "SYNTHETIC_MOCK"
            return self.labels[sym]
        a = _read_wire_csv(BROKER / "wire" / ("M1_%s.csv" % sym))
        if a is not None and len(a):
            self.bars[sym] = a
            self.labels[sym] = "BROKER_DEMO_M1"
            return self.labels[sym]
        a = _read_bars_gz(sym)
        if a is not None and len(a):
            self.bars[sym] = a
            self.labels[sym] = "EXCHANGE_M1"
            return self.labels[sym]
        self.labels[sym] = "MISSING"
        return None

    def spread(self, sym: str, mid: float) -> tuple:
        if sym in self.spreads:
            return self.spreads[sym], "BROKER_DEMO_SPREAD"
        return model_default_spread(sym, mid)

    def bar_at(self, sym: str, ts: float) -> int:
        """Index of the first bar with ts > given ts (next-bar rule); -1 none."""
        a = self.bars.get(sym)
        if a is None:
            return -1
        i = int(np.searchsorted(a[:, 0], ts, side="right"))
        return i if i < len(a) else -1


# ---- signals -----------------------------------------------------------------
def load_inbox(path: pathlib.Path, seen_keys: set) -> list:
    sigs = []
    if not path.exists():
        return sigs
    with open(path) as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            key = rec.get("key") or "%s|%s|%s|%s" % (rec.get("scenario"), rec.get("ts_in"),
                                                     rec.get("side"), rec.get("symbol"))
            if key in seen_keys:
                continue
            rec["key"] = key
            sigs.append(rec)
    sigs.sort(key=lambda r: (r.get("ts_in") or 0))
    return sigs


# ---- position simulation --------------------------------------------------------
def simulate_position(qb: QuoteBook, sig: dict, equity: float):
    """Walk one signal to its exit over M1 bars. Returns closed-trade dict or None."""
    sym = sig["symbol"]
    side = 1 if int(sig["side"]) == 1 else -1
    ts_in = float(sig["ts_in"])
    risk_ret = float(sig["risk_ret"])
    if risk_ret <= 0 or equity <= 0:
        return None
    a = qb.bars.get(sym)
    if a is None:
        return None
    i0 = qb.bar_at(sym, ts_in)
    if i0 < 0 or i0 >= len(a):
        return None
    mid = float(a[i0, 4])
    spread, spread_label = qb.spread(sym, mid)
    slip = max(0.25 * spread, 0.0001 * mid)
    entry = mid + side * (spread / 2.0 + slip)
    risk_dist = risk_ret * entry
    sl = entry - side * risk_dist
    fam = sig.get("exit_family") or ""
    if fam in TP_R_BY_FAMILY:
        tp_r, tp_label = TP_R_BY_FAMILY[fam], "FAMILY_SEMANTICS"
    else:
        tp_r, tp_label = 1.0, "MODEL_DEFAULT_EXIT"
    tp = entry + side * tp_r * risk_dist
    be_moved = False
    exit_price = exit_ts = exit_label = None
    extrem = entry
    end_j = min(i0 + MAX_HOLD_BARS, len(a))
    for j in range(i0, end_j):
        ts_j, o_j, h_j, l_j, c_j = (float(a[j, k]) for k in range(5))
        if j == i0:  # entry bar; same-bar SL/TP conflict -> SL first (conservative)
            hit_sl = (l_j <= sl) if side == 1 else (h_j >= sl)
            if hit_sl:
                exit_price, exit_ts, exit_label = sl, ts_j, "SL"
                break
            hit_tp = (h_j >= tp) if side == 1 else (l_j <= tp)
            if hit_tp:
                exit_price, exit_ts, exit_label = tp, ts_j, "TP"
                break
            continue
        if not be_moved and fam == "be1r_t":
            touched = (h_j >= entry + risk_dist) if side == 1 else (l_j <= entry - risk_dist)
            if touched:
                sl = entry
                be_moved = True
        if be_moved:
            w = a[max(0, j - 20):j + 1, 4]
            rng20 = float(np.mean(np.abs(np.diff(w)))) if len(w) > 1 else 0.0
            if side == 1:
                extrem = max(extrem, c_j)
                sl = max(sl, extrem - 2.0 * rng20)
            else:
                extrem = min(extrem, c_j)
                sl = min(sl, extrem + 2.0 * rng20)
        hit_sl = (l_j <= sl) if side == 1 else (h_j >= sl)
        if hit_sl:
            exit_price, exit_ts, exit_label = sl, ts_j, ("SL" if not be_moved else "TRAIL")
            break
        hit_tp = (h_j >= tp) if side == 1 else (l_j <= tp)
        if hit_tp:
            exit_price, exit_ts, exit_label = tp, ts_j, "TP"
            break
    if exit_price is None:  # no exit inside the window
        if end_j < len(a) and end_j - i0 >= MAX_HOLD_BARS:
            j = end_j - 1
            exit_price, exit_ts, exit_label = float(a[j, 4]), float(a[j, 0]), "MAX_HOLD_EXIT"
        else:
            j = len(a) - 1
            exit_price, exit_ts, exit_label = float(a[j, 4]), float(a[j, 0]), "END_OF_DATA"
    gross = side * (exit_price - entry)
    comm_r = (2.0 * COMMISSION_FRAC * entry) / risk_dist
    pnl_r = gross / risk_dist - comm_r
    risk_usd = equity * RISK_FRAC
    pnl_usd = pnl_r * risk_usd
    return {
        "scenario": sig.get("scenario"), "track": sig.get("track"), "symbol": sym,
        "side": side, "ts_in": ts_in, "entry": round(entry, 6),
        "sl_final": round(sl, 6), "tp": round(tp, 6),
        "ts_out": float(exit_ts), "exit": round(exit_price, 6),
        "exit_label": exit_label, "pnl_r": round(pnl_r, 6),
        "pnl_usd": round(pnl_usd, 4), "risk_usd": round(risk_usd, 4),
        "hold_bars": int((float(exit_ts) - ts_in) / 60.0),
        "spread_used": round(spread, 8), "spread_label": spread_label,
        "tp_label": tp_label, "quotes_label": qb.labels.get(sym, "MISSING"),
    }


# ---- journal replay ----------------------------------------------------------------
def replay_journal(jpath: pathlib.Path) -> dict:
    """Rebuild engine state from the append-only journal (idempotent re-runs)."""
    st = {"seq": -1, "equity": DEMO_EQUITY, "peak": DEMO_EQUITY, "positions": {},
          "consec_losses": 0, "halted": False, "seen": set(), "day_counts": {},
          "curve": [], "last_seq_sha": GENESIS, "pause_until": 0.0}
    if not jpath.exists():
        return st
    with open(jpath) as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            rec = json.loads(raw)
            st["seq"] = max(st["seq"], int(rec.get("seq", -1)))
            st["last_seq_sha"] = rec.get("sha", GENESIS)
            ev = rec.get("event")
            if ev == "SIGNAL_SEEN":
                st["seen"].add(rec.get("key"))
            elif ev == "ENTRY":
                st["positions"][rec["key"]] = rec
                st["day_counts"][rec.get("utc_day", "")] = \
                    st["day_counts"].get(rec.get("utc_day", ""), 0) + 1
            elif ev == "EXIT":
                pnl = float(rec.get("pnl_usd", 0.0))
                st["equity"] = round(float(rec.get("equity_after", st["equity"] + pnl)), 4)
                st["consec_losses"] = st["consec_losses"] + 1 if pnl < 0 else 0
                st["peak"] = max(st["peak"], st["equity"])
                st["pause_until"] = max(st["pause_until"], float(rec.get("pause_until", 0.0) or 0.0))
                st["curve"].append((rec.get("ts_out"), st["equity"], rec.get("pnl_r")))
                st["positions"].pop(rec.get("key"), None)
            elif ev == "HALT":
                st["halted"] = True
    return st


# ---- run ---------------------------------------------------------------------------
def run() -> int:
    rc = 0
    SHADOW.mkdir(parents=True, exist_ok=True)
    jpath = SHADOW / "shadow_journal.jsonl"
    inbox = SHADOW / "signals_inbox.jsonl"
    st = replay_journal(jpath)
    _CHAIN["sha"] = st["last_seq_sha"]
    _CHAIN["init"] = True
    seq = st["seq"]
    equity = st["equity"]
    peak = st["peak"]
    positions = st["positions"]
    consec_losses = st["consec_losses"]
    halted = st["halted"]
    day_counts = st["day_counts"]
    curve = st["curve"]
    pause_until = st["pause_until"]
    dd_pct = ((peak - equity) / peak * 100.0) if peak > 0 else 0.0
    if not halted and dd_pct >= KILL_SWITCH_DD_PCT:
        halted = True  # re-derive HALT if state was rebuilt across the threshold
    pending_pre = {}
    qb = QuoteBook(load_spreads())
    # precompute deterministic trades for positions replayed from the journal
    # (sizing uses the equity recorded at their ENTRY, never the current equity)
    for key, pos in list(positions.items()):
        eq_entry = float(pos.get("equity_before") or equity)
        tr = simulate_position(qb, pos, eq_entry)
        if tr is not None:
            pending_pre[key] = tr
    sigs = load_inbox(inbox, st["seen"])
    pending = dict(pending_pre)  # key -> precomputed trade (deterministic walk from entry)

    def _close(key, fh):
        """Journal the precomputed exit of an open position (chronological order)."""
        nonlocal seq, equity, consec_losses, pause_until, peak, rc
        pos = positions.pop(key, None)
        tr = pending.pop(key, None)
        if pos is None or tr is None:
            return
        pnl = float(tr["pnl_usd"])
        new_eq = round(equity + pnl, 4)
        consec_losses = consec_losses + 1 if pnl < 0 else 0
        pause_rec = 0.0
        if consec_losses >= PAUSE_AFTER_CONSEC_LOSSES:
            pause_rec = float(tr["ts_out"]) + PAUSE_COOLDOWN_MIN * 60.0
            consec_losses = 0  # one-shot cooldown consumed (documented)
        seq += 1
        journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "EXIT",
                            "key": key, **tr, "equity_after": new_eq,
                            "consec_losses": consec_losses,
                            "pause_until": pause_rec or None, "utc": _now()})
        equity = new_eq
        if pause_rec:
            pause_until = max(pause_until, pause_rec)
        peak = max(peak, equity)
        curve.append((tr["ts_out"], equity, tr["pnl_r"]))
        dd = ((peak - equity) / peak * 100.0) if peak > 0 else 0.0
        if not halted_flag[0] and dd >= KILL_SWITCH_DD_PCT:
            halted_flag[0] = True
            seq += 1
            journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "HALT",
                                "reason": "kill_switch_dd_pct", "dd_pct": round(dd, 4),
                                "equity": equity, "utc": _now()})
            rc = 4

    halted_flag = [halted]
    with open(jpath, "a") as fh:
        for sig in sigs:
            seq += 1
            journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "SIGNAL_SEEN",
                                "key": sig["key"], "scenario": sig.get("scenario"),
                                "track": sig.get("track"), "symbol": sig["symbol"],
                                "quotes_label": qb.ensure(sig["symbol"]) or "MISSING",
                                "utc": _now()})
        halted = halted_flag[0]
        for sig in sigs:
            sym = sig["symbol"]
            ts_in = float(sig.get("ts_in") or 0)
            utc_day = time.strftime("%Y-%m-%d", time.gmtime(ts_in)) if ts_in else ""
            # chronological advance: close open positions whose exit precedes this signal
            for key in sorted([k for k in positions
                               if pending.get(k) and pending[k]["ts_out"] <= ts_in],
                              key=lambda k: pending[k]["ts_out"]):
                _close(key, fh)
            if halted_flag[0]:
                # kill-switch fired while advancing: remaining signals skip
                pass
            skip = None
            if halted_flag[0]:
                skip = "HALTED"
            elif qb.ensure(sym) == "MISSING":
                skip = "NO_QUOTES"
            elif sig["key"] in positions:
                skip = "POSITION_OPEN"
            elif len(positions) >= MAX_CONCURRENT_SYMBOLS:
                skip = "MAX_CONCURRENT"
            elif day_counts.get(utc_day, 0) >= MAX_ENTRIES_PER_DAY:
                skip = "DAILY_CAP"
            elif ts_in < pause_until:
                skip = "LOSS_PAUSE"
            if skip:
                seq += 1
                journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "SKIP",
                                    "reason": skip, "key": sig["key"], "utc": _now()})
                continue
            pos = {"key": sig["key"], "scenario": sig.get("scenario"),
                   "track": sig.get("track"), "symbol": sym,
                   "side": sig.get("side"), "ts_in": ts_in,
                   "risk_ret": sig.get("risk_ret"),
                   "exit_family": sig.get("exit_family")}
            tr = simulate_position(qb, pos, equity)
            if tr is None:
                seq += 1
                journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "SKIP",
                                    "reason": "NO_FILL_DATA", "key": sig["key"], "utc": _now()})
                continue
            seq += 1
            journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "ENTRY",
                                "key": sig["key"], "scenario": sig.get("scenario"),
                                "track": sig.get("track"), "symbol": sym,
                                "ts_in": ts_in, "side": sig.get("side"),
                                "risk_ret": sig.get("risk_ret"),
                                "exit_family": sig.get("exit_family"),
                                "utc_day": utc_day, "equity_before": equity,
                                "utc": _now()})
            positions[sig["key"]] = pos
            pending[sig["key"]] = tr
            day_counts[utc_day] = day_counts.get(utc_day, 0) + 1
        # drain: walk ALL remaining open positions to their exits
        for key in sorted([k for k in positions if k in pending],
                          key=lambda k: pending[k]["ts_out"]):
            _close(key, fh)
        dd_pct = ((peak - equity) / peak * 100.0) if peak > 0 else 0.0
        if not halted_flag[0] and dd_pct >= KILL_SWITCH_DD_PCT:
            halted_flag[0] = True
            seq += 1
            journal_append(fh, {"_seq": seq, "_prev": _CHAIN["sha"], "event": "HALT",
                                "reason": "kill_switch_dd_pct", "dd_pct": round(dd_pct, 4),
                                "equity": equity, "utc": _now()})
            rc = 4
    _write_outputs(jpath, curve, equity, peak, dd_pct, halted_flag[0])
    return rc


def _write_outputs(jpath, curve, equity, peak, dd_pct, halted):
    # track record rebuilt from journal EXITs (journal is the single source of truth)
    st = replay_journal(jpath)
    pnls = []
    per_sym = {}
    per_track = {}
    rows = []
    if jpath.exists():
        with open(jpath) as fh:
            for raw in fh:
                rec = json.loads(raw)
                if rec.get("event") != "EXIT":
                    continue
                r = float(rec["pnl_r"])
                pnls.append(r)
                rows.append((rec["ts_out"], rec["equity_after"], r))
                for bucket, d in ((rec.get("symbol"), per_sym), (rec.get("track"), per_track)):
                    b = d.setdefault(bucket or "?", {"n": 0, "sum_r": 0.0, "wins": 0})
                    b["n"] += 1
                    b["sum_r"] = round(b["sum_r"] + r, 6)
                    if r > 0:
                        b["wins"] += 1
    pnls_a = np.array(pnls) if pnls else np.zeros(0)
    n = len(pnls)
    gw = float(pnls_a[pnls_a > 0].sum()) if n else 0.0
    gl = float(abs(pnls_a[pnls_a <= 0].sum())) if n else 0.0
    rec = {
        "version": "v45.1-GB1", "generated_utc": _now(),
        "mode": os.environ.get("SHADOW_MODE_LABEL", "SHADOW_DEMO"),
        "r52_note": "simulated fills only; never places real orders; "
                    "forward_demo_trades untouched",
        "equity_start": DEMO_EQUITY, "equity": equity, "peak_equity": peak,
        "max_dd_pct": round(dd_pct, 4), "kill_switch_halted": halted,
        "n": n,
        "win_rate": round(float((pnls_a > 0).mean()), 6) if n else None,
        "profit_factor": round(float(gw / gl), 6) if gl > 0 else
                         (999.0 if gw > 0 else (0.0 if n else None)),
        "expectancy_R": round(float(pnls_a.mean()), 6) if n else None,
        "sum_r": round(float(pnls_a.sum()), 6) if n else 0.0,
        "cost_model": {"commission_frac_per_side": COMMISSION_FRAC,
                       "slippage": "max(0.25*spread, 0.0001*mid)",
                       "spread_source": "median broker demo SYMBOLINFO; else "
                                        "MODEL_DEFAULT_SPREAD",
                       "swap": "not modeled (holds <1d so far; disclosed)"},
        "risk": {"risk_frac": RISK_FRAC, "max_concurrent_symbols": MAX_CONCURRENT_SYMBOLS,
                 "max_entries_per_utc_day": MAX_ENTRIES_PER_DAY,
                 "pause_after_consecutive_losses": PAUSE_AFTER_CONSEC_LOSSES,
                 "kill_switch_dd_pct": KILL_SWITCH_DD_PCT},
        "per_symbol": per_sym, "per_track": per_track,
    }
    (SHADOW / "shadow_track_record.json").write_text(json.dumps(rec, indent=1) + "\n")
    with open(SHADOW / "shadow_pnl_curve.csv", "w") as fh:
        fh.write("ts_utc,equity,pnl_r\n")
        for t, e, r in sorted(rows, key=lambda x: (x[0] or 0)):
            fh.write("%s,%.4f,%.6f\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                       time.gmtime(t)), e, r))
    ver = journal_verify(jpath)
    (SHADOW / "shadow_summary.json").write_text(json.dumps({
        "generated_utc": _now(), "journal": ver,
        "positions_open": len(st["positions"]), "equity": equity,
        "max_dd_pct": round(dd_pct, 4), "halted": halted, "n": n,
    }, indent=1) + "\n")
    print("shadow run: n=%d equity=%.4f dd=%.2f%% halted=%s journal=%s"
          % (n, equity, dd_pct, halted, ver["detail"]), flush=True)


# ---- selftest + mock inbox -----------------------------------------------------
def selftest() -> int:
    """Deterministic end-to-end on synthetic quotes; asserts core invariants."""
    import shutil
    global SHADOW
    tmp = pathlib.Path("/tmp/v45_shadow_selftest")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    old = SHADOW
    old_book = dict(_SYNTHETIC_BOOK)
    SHADOW = tmp
    try:
        rng = np.random.RandomState(7)
        n_bars = 26000  # covers all 80 signals spaced 300 min apart (16.7 days)
        px = 2000.0 + np.cumsum(rng.normal(0.05, 1.2, n_bars))
        ts0 = 1765500000  # fixed epoch inside the forward window (2026-12-12+)
        a = np.column_stack([ts0 + np.arange(n_bars) * 60.0,
                             px + 0.2, px + 1.0, px - 1.0, px])
        _SYNTHETIC_BOOK["XAUUSD"] = a
        sigs = []
        for i in range(80):
            j = 300 + i * 300  # 5h spacing: <=5 signals/day, under the daily cap
            sigs.append({"key": "MOCK|st-%d" % i, "scenario": "MOCK-SELFTEST-%d" % (i % 3),
                         "track": "mock", "symbol": "XAUUSD",
                         "side": 1 if i % 2 == 0 else -1,
                         "ts_in": float(a[j, 0]), "risk_ret": 0.004,
                         "exit_family": "be1r_t" if i % 3 else "R2",
                         "label": "MOCK_SANDBOX"})
        with open(tmp / "signals_inbox.jsonl", "w") as fh:
            for s in sigs:
                fh.write(_canon(s) + "\n")
        rc = run()
        rec = json.loads((tmp / "shadow_track_record.json").read_text())
        ver = journal_verify(tmp / "shadow_journal.jsonl")
        assert rc in (0, 4), "selftest rc=%d" % rc
        assert ver["ok"] and ver["lines"] >= 60, "journal chain/lines: %r" % ver
        assert rec["n"] >= 50, "selftest processed %d < 50 signals" % rec["n"]
        assert rec["n"] <= 80, "selftest over-processed %d > 80" % rec["n"]
        # idempotency: a second identical run must not double-count
        with open(tmp / "signals_inbox.jsonl", "a") as fh:  # duplicate lines ignored via seen keys
            fh.write(_canon(sigs[0]) + "\n")
        rc2 = run()
        rec2 = json.loads((tmp / "shadow_track_record.json").read_text())
        assert rec2["n"] == rec["n"], "re-run changed n: %d -> %d" % (rec["n"], rec2["n"])
        # tamper detection: rewrite one EXIT pnl_r -> chain verify must fail
        jp = tmp / "shadow_journal.jsonl"
        lines = jp.read_text().splitlines()
        mutated = False
        for k, ln in enumerate(lines):
            if '"event":"EXIT"' in ln:
                rec_l = json.loads(ln)
                rec_l["pnl_r"] = 999.0
                lines[k] = _canon(rec_l)
                mutated = True
                break
        assert mutated, "no EXIT line to tamper"
        jp.write_text("\n".join(lines) + "\n")
        ver2 = journal_verify(jp)
        assert not ver2["ok"], "tamper NOT detected"
        print("SELFTEST PASS: n=%d wr=%s pf=%s chain_lines=%d idempotent=True "
              "tamper_detected=True rc=%d"
              % (rec["n"], rec["win_rate"], rec["profit_factor"], ver["lines"], rc),
              flush=True)
        return 0
    finally:
        SHADOW = old
        _SYNTHETIC_BOOK.clear()
        _SYNTHETIC_BOOK.update(old_book)


MOCK_SYMS = ["XAUUSD", "EURUSD", "XAGUSD"]  # device default (broker demo wires)


def mock_inbox(n: int, seed: int, allow_mock: bool) -> int:
    if not allow_mock:
        sys.stderr.write("refusing: --mock-inbox requires --allow-mock "
                         "(appends MOCK_SANDBOX synthetic signals)\n")
        return 3
    rng = np.random.RandomState(seed)
    syms = MOCK_SYMS
    made = 0
    out = []
    qb = QuoteBook({})
    for i in range(int(n)):
        sym = syms[i % len(syms)]
        qb.ensure(sym)
        a = qb.bars.get(sym)
        if a is None or len(a) < 1000:
            continue
        j = int(rng.randint(200, len(a) - 700))
        out.append({"key": "MOCK|%s|%d|%d" % (sym, seed, i),
                    "scenario": "MOCK-%s-%d" % (sym, i % 4), "track": "mock",
                    "symbol": sym, "side": int(rng.randint(1, 3)),
                    "ts_in": float(a[j, 0]),
                    "risk_ret": round(float(rng.uniform(0.002, 0.006)), 6),
                    "exit_family": ["be1r_t", "R2", "R3"][i % 3],
                    "label": "MOCK_SANDBOX"})
        made += 1
    SHADOW.mkdir(parents=True, exist_ok=True)
    with open(SHADOW / "signals_inbox.jsonl", "a") as fh:
        for s in out:
            fh.write(_canon(s) + "\n")
    print("mock inbox: appended %d MOCK_SANDBOX signals (synthetic; quotes real "
          "exchange M1)" % made)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--verify-journal", action="store_true")
    ap.add_argument("--mock-inbox", type=int, default=0)
    ap.add_argument("--allow-mock", action="store_true")
    ap.add_argument("--seed", type=int, default=42)
    args, unknown = ap.parse_known_args()
    for u in unknown:
        if "order" in u.lower() or u.lower() in ("--live", "--real"):
            sys.stderr.write("FATAL rc=7: refused option %r (R52: no order path)\n" % u)
            return 7
    if args.mock_inbox:
        return mock_inbox(args.mock_inbox, args.seed, args.allow_mock)
    if args.selftest:
        return selftest()
    if args.verify_journal:
        p = SHADOW / "shadow_journal.jsonl"
        v = journal_verify(p)
        print(json.dumps(v))
        return 0 if v["ok"] else 5
    if args.run:
        return run()
    ap.print_help()
    return 3


if __name__ == "__main__":
    sys.exit(main())
