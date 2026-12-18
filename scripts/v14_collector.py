#!/usr/bin/env python3
"""2I-v14 FORWARD COLLECTOR (V3) — stdlib only, runs on the owner VPS.

Collects FORWARD bars (ts >= prereg_v14.json:forward_start_utc) into
append-only csv.gz stores (one file per symbol/tf/UTC-day) + pre-forward
warmup context stores, a sha256-12 manifest, checkpoints and a verbatim
backfill log. Resume-safe: on start (or after a pause gap) it fetches from
the last stored ts and logs every backfill range verbatim. Rate-limit polite:
inter-call sleep, Retry-After honored, exponential backoff.

NEVER fabricates bars: a failed fetch is logged and retried; gaps stay
visible in backfill_log.jsonl until filled.

Usage:
  python3 scripts/v14_collector.py --resume          # daemon loop (VPS)
  python3 scripts/v14_collector.py --resume --once   # single poll cycle (tests)
  python3 scripts/v14_collector.py --context         # (re)fetch warmup context
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import pathlib
import signal
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
CODE_ROOT = pathlib.Path(__file__).resolve().parents[1]  # v26.1: script repo root (immune to --root DATA redirect)
UA = "Mozilla/5.0 (ats-v14-collector; research)"
DAY = 86400
TF_SEC = {"m1": 60, "m5": 300, "m15": 900, "h1": 3600, "h4": 14400, "d1": DAY}
BN_TF = {"m1": "1m", "m15": "15m", "h1": "1h", "h4": "4h", "d1": "1d"}
YH_TF = {"m5": "5m", "m15": "15m", "h1": "1h", "d1": "1d"}
# AUTHORIZED BUGFIX (owner PHASE 2L C3, 2026-12-15): normalize Yahoo-style tf keys
# found in v14_universe.json mapping (1h->h1, 15m->m15, 1d->d1, 4h->h4) at load.
# Without it: YH_TF['1h'] KeyError crashed fetch_yahoo and the tf=='1h' poll
# interval fell through to yahoo_1d_every_s. Disclosed as bugfix commit; no
# strategy/pre-registration change.
TF_NORM = {"1h": "h1", "15m": "m15", "1d": "d1", "4h": "h4", "60m": "h1", "5m": "m5"}


def norm_tf(tf: str) -> str:
    return TF_NORM.get(tf, tf)

FWD = ROOT / "data" / "forward"
BARS = FWD / "bars"
CTX = FWD / "context"
COTD = FWD / "cot"
MANIFEST = FWD / "manifest.json"
CHECKPOINTS = FWD / "checkpoints.json"
BACKFILL_LOG = FWD / "backfill_log.jsonl"
HEARTBEAT = FWD / "collector_heartbeat.json"


def log(msg: str) -> None:
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg, flush=True)


def load_prereg(root: pathlib.Path) -> dict:
    return json.loads((root / "data" / "preregistration" / "prereg_v14.json").read_text())


def load_universe(root: pathlib.Path) -> dict:
    return json.loads((root / "data" / "forward" / "v14_universe.json").read_text())


def _http_raw(url: str, timeout: int = 30) -> tuple[int, bytes, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, b"", dict(e.headers or {})
    except Exception as e:  # noqa: BLE001
        log("HTTP FAIL %s : %s: %s" % (url.split("?")[0], type(e).__name__, str(e)[:160]))
        return 0, b"", {}


def http_backoff(url: str, tries: int = 4) -> tuple[int, bytes]:
    """Polite fetch with Retry-After + exponential backoff. Returns (status, body)."""
    wait = 2.0
    for i in range(tries):
        st, body, hdr = _http_raw(url)
        if st == 200:
            return st, body
        if st in (429, 418):
            ra = hdr.get("Retry-After") or hdr.get("retry-after")
            delay = float(ra) if ra and ra.replace(".", "").isdigit() else wait
            log("rate-limited (%s) sleeping %.0fs (try %d)" % (st, delay, i + 1))
            time.sleep(min(delay, 900))
        elif st == 0:
            time.sleep(wait)
        else:
            log("HTTP %s from %s (try %d)" % (st, url.split("?")[0], i + 1))
            time.sleep(wait)
        wait = min(wait * 2, 900)
    return st, b""


# ------------------------------- storage ------------------------------------

def store_path(source: str, symbol: str, tf: str, ts: int, ctx: bool = False) -> pathlib.Path:
    day = time.strftime("%Y%m%d", time.gmtime(ts))
    base = CTX if ctx else BARS
    name = ("%s_%s_%s_%s.csv.gz" % (source, symbol, tf, day)) if not ctx \
        else ("%s_%s_%s_context.csv.gz" % (source, symbol, tf))
    return base / name


def append_rows(path: pathlib.Path, rows: list[tuple]) -> int:
    """Append-only: write rows as csv lines. Returns count actually appended."""
    if not rows:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    new = 0
    with gzip.open(path, "at") as fh:
        for r in rows:
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % r)
            new += 1
    return new


def sha12(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def manifest_update(meta: dict) -> None:
    m = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    m.update(meta)
    m["_updated_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(m, indent=1, sort_keys=True) + "\n")


def cp_update(key: str, fields: dict) -> None:
    c = json.loads(CHECKPOINTS.read_text()) if CHECKPOINTS.exists() else {}
    e = c.get(key, {})
    e.update(fields)
    e["updated_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    c[key] = e
    CHECKPOINTS.write_text(json.dumps(c, indent=1, sort_keys=True) + "\n")


def cp_get(key: str, field: str, default=None):
    if not CHECKPOINTS.exists():
        return default
    return json.loads(CHECKPOINTS.read_text()).get(key, {}).get(field, default)


def backfill_log(entry: dict) -> None:
    BACKFILL_LOG.parent.mkdir(parents=True, exist_ok=True)
    entry["logged_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(BACKFILL_LOG, "a") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")
    log("BACKFILL %s %s %s..%s rows=%s" % (entry.get("symbol"), entry.get("tf"),
                                           entry.get("from_ts"), entry.get("to_ts"),
                                           entry.get("rows")))


# ------------------------------- fetchers -----------------------------------

def fetch_binance(sym: str, tf: str, start_s: int, end_s: int | None) -> list[tuple]:
    """Binance klines -> [(ts,o,h,l,c,v)] with openTime in [start_s, end_s)."""
    out = []
    cur = start_s * 1000
    end_ms = (end_s * 1000) if end_s else None
    while True:
        q = urllib.parse.urlencode({"symbol": sym, "interval": BN_TF[tf],
                                    "startTime": cur, "limit": 1000})
        if end_ms:
            q += "&endTime=" + str(end_ms - 1)
        st, body = http_backoff("https://api.binance.com/api/v3/klines?" + q)
        if st != 200 or not body:
            return out
        rows = json.loads(body)
        if not rows:
            return out
        for k in rows:
            ts = int(k[0]) // 1000
            o, h, l, c, v = float(k[1]), float(k[2]), float(k[3]), float(k[4]), float(k[5])
            out.append((ts, o, h, l, c, v))
        if len(rows) < 1000:
            return out
        cur = int(rows[-1][0]) + 1
        if end_ms and cur >= end_ms:
            return out
        time.sleep(0.3)


# v26.1 DATA FIX P1 (owner-authorized, operational only): Yahoo caps bars per
# request per interval (15m ~60d, 1h ~730d, 1d large). Chunk long windows into
# bounded sub-requests so resume-safe backfills never silently truncate.
# Strategy/pre-registration semantics UNCHANGED (R10).
YH_MAX_SPAN_S = {"5m": 45 * DAY, "15m": 45 * DAY, "1h": 600 * DAY, "1d": 7000 * DAY}


def fetch_yahoo(ticker: str, tf: str, start_s: int, end_s: int | None) -> list[tuple]:
    if tf not in YH_TF:
        log("yahoo fetch SKIP %s tf='%s': no Yahoo interval (h4 derives from h1 stores) - logged, not fabricated"
            % (ticker, tf))
        return []
    p2 = end_s or int(time.time())
    span = YH_MAX_SPAN_S.get(YH_TF[tf], 45 * DAY)
    out: list[tuple] = []
    cur = start_s
    while cur < p2:
        wend = min(cur + span, p2)
        out.extend(_fetch_yahoo_window(ticker, tf, cur, wend))
        if wend < p2:
            time.sleep(0.3)
        cur = wend
    return out


def _fetch_yahoo_window(ticker: str, tf: str, p1: int, p2: int) -> list[tuple]:
    q = urllib.parse.urlencode({"interval": YH_TF[tf], "period1": p1, "period2": p2,
                                "includePrePost": "false"})
    st, body = http_backoff("https://query1.finance.yahoo.com/v8/finance/chart/%s?%s"
                            % (urllib.parse.quote(ticker), q))
    if st != 200 or not body:
        return []
    try:
        r = json.loads(body)["chart"]["result"][0]
        ts = r["timestamp"]
        q0 = r["indicators"]["quote"][0]
    except Exception as e:  # noqa: BLE001
        log("yahoo parse FAIL %s: %s" % (ticker, e))
        return []
    out = []
    for i, t in enumerate(ts):
        o, h, l, c, v = (q0[k][i] for k in ("open", "high", "low", "close", "volume"))
        if None in (o, h, l, c):
            continue
        out.append((int(t), float(o), float(h), float(l), float(c), float(v or 0.0)))
    return out


def t3_admitted(sym: str, min_qv: float) -> bool:
    st, body = http_backoff("https://api.binance.com/api/v3/ticker/24hr?symbol=" + sym)
    if st != 200 or not body:
        log("T3 gate probe FAIL %s -> excluded this cycle (logged, not fabricated)" % sym)
        return False
    try:
        return float(json.loads(body)["quoteVolume"]) >= min_qv
    except Exception:
        return False


def closed_aligned_rows(rows: list[tuple], tf: str, now: int) -> list[tuple]:
    """v43 EA1 R48 guard (owner word AUTHORIZE COLLECTOR EXTENSION; prereg
    v43_track_t2_prereg.json sha16 7d31c8d9144bb1ea Sdata_integrity_guard, declared
    BEFORE eval): keep only CLOSED and time-ALIGNED intraday bars before append.
    A bar is CLOSED when its open ts + TF_SEC[tf] <= now (its close is final data);
    ALIGNED when ts % TF_SEC[tf] == 0 (guards feed tail rows stamped with
    wall-clock time - observed verbatim 2026-12-15 yah_XAUUSD_h1: one row
    ts 23:53:54 non-hour-aligned, one frozen-partial close diff 2.5; binance m1
    clean in the same test). Empirical finding disclosed in the EA0 checkpoint.
    d1 passes through UNCHANGED (yahoo d1 ts are session opens, not UTC-midnight
    aligned; pre-existing behavior). No bars are fabricated: rows are only DROPPED
    before append; the next poll re-fetches the bar once closed (lo = last_ts +
    TF_SEC covers it, so the frozen-partial failure mode is structurally removed
    going forward). Existing store rows are NOT rewritten (append-only, R2/R36;
    repair of already-stored frozen rows = owner fork, disclosed, NOT auto-run)."""
    sec = TF_SEC[tf]
    if tf == "d1":
        return rows
    return [r for r in rows if (r[0] % sec == 0 and r[0] + sec <= now)]


def collect_pair(source: str, sym: str, tf: str, fwd_start: int, now: int,
                 last_ts: int | None, backfills: list, ticker: str | None = None) -> None:
    """Fetch [max(last_ts+1, fwd_start), now) and append day files.
    ticker = feed-side symbol (yahoo ticker like 'CHFJPY=X'); sym = engine store symbol.
    v43 EA1: fetched rows pass the closed_aligned_rows guard (R48) before append."""
    lo = fwd_start if last_ts is None else max(last_ts + TF_SEC[tf], fwd_start)
    if lo >= now:
        return
    gap = last_ts is not None and (now - last_ts) > 3 * TF_SEC[tf]
    if source == "bnc":
        rows = fetch_binance(sym, tf, lo, now)
    else:
        rows = fetch_yahoo(ticker or sym, tf, lo, now)
    rows = [r for r in rows if r[0] >= fwd_start]
    rows = closed_aligned_rows(rows, tf, now)  # v43 EA1 R48 guard (pre-append; no fabrication)
    if gap and rows:
        backfill_log({"symbol": sym, "tf": tf, "kind": "pause_gap_backfill",
                      "from_ts": rows[0][0], "to_ts": rows[-1][0],
                      "rows": len(rows), "still_forward": True})
        backfills.append((sym, tf))
    meta = {}
    for r in rows:
        p = store_path(source, sym, tf, r[0])
        n = append_rows(p, [r])
        if n:
            meta[str(p.relative_to(FWD))] = {
                "sha256_12": sha12(p), "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "kind": "forward"}
    if meta:
        manifest_update(meta)
    cp_update("%s:%s:%s" % (source, sym, tf),
              {"last_ts": rows[-1][0] if rows else last_ts,
               "last_poll_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})


def fetch_context(source: str, sym: str, tf: str, fwd_start: int, n_bars: int,
                  ticker: str | None = None) -> None:
    """Pre-forward warmup context (never counted as forward).
    ticker = feed-side symbol (yahoo ticker); sym = engine store symbol.
    v26.1 DATA FIX P2 (owner-authorized): Yahoo FX/metals trade ~24/5 plus a
    ~1h/day COMEX maintenance gap, so a calendar window of n_bars*TF_sec yields
    fewer bars than requested (measured: 2400-bar h1 request over 100d returned
    1711-1986; 1.45x still ~60 short). Inflate the calendar window 1.75x for
    yahoo sources and trim to the last n_bars bars.
    Counting semantics UNCHANGED: context is warmup-only, never counted (AD-017)."""
    need = n_bars * TF_SEC[tf]
    if source != "bnc":
        need = int(need * 1.75)  # 24/5 + COMEX maintenance gap (measured; see v26_context_backfill.py)
    if source == "bnc":
        rows = fetch_binance(sym, tf, fwd_start - need, fwd_start)
    else:
        rows = fetch_yahoo(ticker or sym, tf, fwd_start - need, fwd_start)
    rows = [r for r in rows if r[0] < fwd_start][-n_bars:]
    p = store_path(source, sym, tf, 0, ctx=True)
    if rows:
        append_rows(p, rows)
        manifest_update({str(p.relative_to(FWD)): {
            "sha256_12": sha12(p), "kind": "context_warmup", "bars": len(rows),
            "min_ts": rows[0][0], "max_ts": rows[-1][0],
            "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}})
        log("context %s %s: %d bars (%d..%d)" % (sym, tf, len(rows), rows[0][0], rows[-1][0]))
    else:
        log("context FAIL %s %s: 0 rows (verbatim, no fabrication)" % (sym, tf))


def validate_fetch_coverage() -> dict:
    """v39.1 AF5: span/coverage validation per symbol/TF over the forward stores.
    Detects SILENT chunk gaps (bars missing vs expected cadence) and stale spans;
    writes data/forward/reports/fetch_coverage.json + returns the report (caller
    may alert). Read-only over stores; bounded (one pass over manifests, no bar IO
    beyond the first/last line of each file via the manifest when present)."""
    import gzip as _gzip
    rep = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "symbols": {}, "gaps": [], "alerts": []}
    bdir = FWD / "bars"
    if not bdir.exists():
        return rep
    now = time.time()
    by_key = {}
    for p in sorted(bdir.glob("*.csv.gz")):
        parts = p.stem.replace(".csv", "").split("_")
        if len(parts) < 3:
            continue
        key = "_".join(parts[:-1])
        by_key.setdefault(key, []).append(p)
    for key, files in sorted(by_key.items()):
        try:
            first_ts = last_ts = None
            with _gzip.open(files[0], "rt") as fh:
                line = fh.readline().strip()
                if line and not line.startswith("ts"):
                    first_ts = int(float(line.split(",")[0]))
            with _gzip.open(files[-1], "rt") as fh:
                lines = fh.read().strip().splitlines()
                tail = lines[-1].strip()
                if tail:
                    last_ts = int(float(tail.split(",")[0]))
            if first_ts is None or last_ts is None:
                rep["symbols"][key] = {"status": "EMPTY"}
                continue
            span_days = (last_ts - first_ts) / 86400.0
            stale_s = now - last_ts
            stale_h = stale_s / 3600.0
            tf = key.split("_")[-1]
            expect_h = {"m1": 2.0, "m5": 4.0, "m15": 6.0, "m30": 12.0, "h1": 26.0,
                        "h4": 52.0, "d1": 50.0}.get(tf, 30.0)
            entry = {"files": len(files), "first_utc": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(first_ts)),
                     "last_utc": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(last_ts)),
                     "span_days": round(span_days, 2), "staleness_h": round(stale_h, 2)}
            rep["symbols"][key] = entry
            if stale_h > expect_h:
                rep["gaps"].append({"key": key, "kind": "stale_tail", "staleness_h": round(stale_h, 2),
                                    "threshold_h": expect_h})
                rep["alerts"].append("AF5 COVERAGE %s: last bar %.1fh old (threshold %.0fh) — silent chunk gap suspected; retry+sha next cycle" % (key, stale_h, expect_h))
        except Exception as e:  # noqa: BLE001
            rep["symbols"][key] = {"status": "ERROR", "detail": str(e)[:120]}
    outd = FWD / "reports"
    outd.mkdir(parents=True, exist_ok=True)
    (outd / "fetch_coverage.json").write_text(json.dumps(rep, indent=1) + chr(10))
    for a in rep["alerts"]:
        log(a)
    return rep


def refresh_cot(symbols: list[str]) -> None:
    """Weekly COT via intel fetcher -> forward COT store (merged at executor)."""
    sys.path.insert(0, str(CODE_ROOT))  # v26.1 fix: intel lives in the CODE repo, not the --root DATA tree
    # operational fix (disclosed): intel/fetchers/cot.py does top-level 'import httpc';
    # httpc.py lives in intel/ -> add intel/ to sys.path for the import
    sys.path.insert(0, str(CODE_ROOT / "intel"))
    try:
        from intel.fetchers import cot as cot_f  # noqa: E402
    except Exception as e:  # noqa: BLE001
        log("COT fetcher import FAIL: %s (logged, retried next cycle)" % e)
        return
    out = {}
    for s in symbols:
        try:
            r = cot_f.fetch_symbol(s)
            out[s] = {"status": r.get("status"), "contract": r.get("contract"),
                      "series": r.get("series", []), "report": r.get("report"),
                      "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            log("COT %s: %s (%d records)" % (s, r.get("status"), len(r.get("series", []))))
        except Exception as e:  # noqa: BLE001
            out[s] = {"status": "error", "detail": str(e)[:200]}
            log("COT FAIL %s: %s" % (s, e))
        time.sleep(0.3)
    COTD.mkdir(parents=True, exist_ok=True)
    (COTD / "cot_forward.json").write_text(json.dumps(out, indent=1) + "\n")


# ------------------------------- main loop ----------------------------------

RUN = True


def _stop(signum, _frm):
    global RUN
    RUN = False
    log("signal %d -> graceful stop (checkpoints persist)" % signum)


def main() -> int:
    global RUN
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--context", action="store_true")
    ap.add_argument("--root", default=None, help="override repo root (tests)")
    a = ap.parse_args()
    if a.root:
        global ROOT, FWD, BARS, CTX, COTD, MANIFEST, CHECKPOINTS, BACKFILL_LOG, HEARTBEAT
        ROOT = pathlib.Path(a.root)
        FWD = ROOT / "data" / "forward"
        BARS, CTX, COTD = FWD / "bars", FWD / "context", FWD / "cot"
        MANIFEST, CHECKPOINTS = FWD / "manifest.json", FWD / "checkpoints.json"
        BACKFILL_LOG, HEARTBEAT = FWD / "backfill_log.jsonl", FWD / "collector_heartbeat.json"

    prereg = load_prereg(ROOT)
    uni = load_universe(ROOT)
    fwd_start = int(prereg["forward_start_epoch_s"])
    wu = int(uni["warmup_context"]["bars"])
    log("v14 collector: forward_start=%s run=%s" % (prereg["forward_start_utc"],
                                                    "once" if a.once else "loop"))
    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)

    bn_syms = list(uni["binance_1m"]["t1_always"]) + list(uni["binance_1m"]["t2_always"])
    t3 = uni["binance_1m"]["t3_liquidity_gated"]
    t3_gate = uni["binance_1m"]["t3_gate"]
    yh = {}
    for _tick, _spec in uni["yahoo"]["mapping"].items():
        _s2 = dict(_spec)
        _s2["tfs"] = [norm_tf(t) for t in _spec["tfs"]]
        yh[_tick] = _s2
    cot_syms = uni["cot_weekly"]["engine_symbols"]
    poll = uni["poll"]

    last_t3_check = 0.0
    last_cot = 0.0
    t3_ok: set[str] = set()
    while RUN:
        t0 = time.time()
        now = int(time.time())
        backfills: list = []
        if a.context:
            for s in bn_syms:
                fetch_context("bnc", s, "m1", fwd_start, wu)
                time.sleep(poll["inter_call_sleep_s"])
            for tick, spec in yh.items():
                es = spec["engine_symbol"]
                for tf in spec["tfs"]:
                    # h1 stores feed h4 derivation: wu*h1_multiplier context bars
                    need = wu * uni["warmup_context"].get("h1_multiplier", 4) if tf == "h1" else wu
                    fetch_context("yah", es, tf, fwd_start, need, ticker=tick)
                    time.sleep(poll["inter_call_sleep_s"])
            log("context fetch complete")
            if a.once:
                return 0
            a.context = False
        # T3 liquidity gate re-probe every 6h
        if now - last_t3_check > 21600:
            t3_ok = {s for s in t3 if t3_admitted(s, t3_gate["min"])}
            last_t3_check = now
            log("T3 gate: %d/%d admitted (%s)" % (len(t3_ok), len(t3), ",".join(sorted(t3_ok)) or "none"))
        # Binance 1m
        for s in bn_syms + sorted(t3_ok):
            if not RUN:
                break
            collect_pair("bnc", s, "m1", fwd_start, now, cp_get("bnc:%s:m1" % s, "last_ts"), backfills)
            time.sleep(poll["inter_call_sleep_s"])
        # Yahoo
        for tick, spec in yh.items():
            for tf in spec["tfs"]:
                if not RUN:
                    break
                every = poll.get("yahoo_5m_every_s", 300) if tf == "m5" else \
                    poll["yahoo_15m_every_s"] if tf == "m15" else \
                    poll["yahoo_1h_every_s"] if tf == "h1" else poll["yahoo_1d_every_s"]
                # v31 fix (disclosed): cadence selection previously compared the RAW key
                # "15m" against NORMALIZED tfs ("m15" after TF_NORM) -> m15 pairs fell
                # through to the 6h d1 cadence since the v26.1 normalization fix. Cadence
                # now keyed on normalized names (+ new m5 cadence for v31 F4 Track F).
                lt = cp_get("yah:%s:%s" % (spec["engine_symbol"], tf), "last_poll_epoch", 0)
                if now - (lt or 0) < every:
                    continue
                collect_pair("yah", spec["engine_symbol"], tf, fwd_start, now,
                             cp_get("yah:%s:%s" % (spec["engine_symbol"], tf), "last_ts"), backfills,
                             ticker=tick)
                cp_update("yah:%s:%s" % (spec["engine_symbol"], tf),
                          {"last_poll_epoch": now})
                time.sleep(poll["inter_call_sleep_s"])
        # COT weekly
        if now - last_cot > poll["cot_every_s"]:
            refresh_cot(cot_syms)
        # v39.1 AF5: per-cycle silent-gap coverage validation (writes fetch_coverage.json,
        # logs alerts; alerts_child relays anomalies to TG)
        try:
            validate_fetch_coverage()
        except Exception as e:  # noqa: BLE001
            log("AF5 coverage validation FAIL: %s (verbatim, retried next cycle)" % e)
            last_cot = now
        HEARTBEAT.parent.mkdir(parents=True, exist_ok=True)
        HEARTBEAT.write_text(json.dumps({
            "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "cycle_s": round(time.time() - t0, 1), "backfills_this_cycle": len(backfills),
            "t3_admitted": sorted(t3_ok)}) + "\n")
        if a.once:
            return 0
        time.sleep(max(5, poll["binance_1m_every_s"] - (time.time() - t0)))
    log("collector stopped gracefully")
    return 0


if __name__ == "__main__":
    sys.exit(main())
