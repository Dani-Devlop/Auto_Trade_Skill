#!/usr/bin/env python3
"""v53 AA1 DATA BACKFILL (R161; owner word AUTHORIZE DATA BACKFILL, v53
2026-12-24). Repairs the FX/metals/indices 2026 store gap with REAL public
data via the collector's own machinery (fetch_yahoo + closed_aligned_rows R48
guard + append_rows + manifest + cp), so feed semantics are identical to the
standing pipeline (COMEX futures proxy GC=F/SI=F/ES=F for XAUUSD/XAGUSD/SPXUSD
— disclosed since 2B; FX pairs XXXYYY=X; Nikkei 225 index ^N225 for JPXJPY —
research series was HistData JPXJPY index M1, same underlying index, source
difference disclosed).

HONESTY (R161):
- REAL data only (Yahoo chart API v8 = the store's standing FX/metals feed);
  provenance logged per file (source, range, sha256, rows, fetched_at).
- Warmup/context-only: ctx rows (ts < forward_start) are warmup never counted
  (AD-017); forward rows (ts >= forward_start) join the live tail; counted
  entries remain ONLY ts >= each track's bind instant (executor R114 filter) —
  no fabricated forward trades.
- NO lookahead: closed_aligned_rows keeps only CLOSED, time-ALIGNED intraday
  bars; d1 capped at completed sessions (ts < now-36h margin); fetch end =
  fetch instant (no future rows exist to fetch).
- Fail-closed preserved: windows with residual fetch failures are disclosed
  verbatim (no rows invented); _v52_gap_ok still blocks any window spanning a
  real outage (53h intraday / 4d d1 after the AA1 weekend-aware calibration).
- Counters untouched by this script; the executor recomputes idempotently and
  counters stay monotonic.
"""
import gzip
import hashlib
import json
import pathlib
import sys
import time

sys.path.insert(0, "/root/ats/scripts")
import v14_collector as col  # noqa: E402

STATE = pathlib.Path("/root/forward_state")
col.ROOT = STATE
col.FWD = STATE / "data" / "forward"
col.BARS = col.FWD / "bars"
col.CTX = col.FWD / "context"
col.MANIFEST = col.FWD / "manifest.json"
col.CHECKPOINTS = col.FWD / "checkpoints.json"
col.BACKFILL_LOG = col.FWD / "backfill_log.jsonl"

FWD_START = int(col.load_prereg(STATE)["forward_start_epoch_s"])
NOW = int(time.time())
END = NOW  # fetch boundary = fetch instant (no future rows exist)
PROV = {"schema": "v53-aa1-backfill-provenance", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "rule": "R161 (owner word AUTHORIZE DATA BACKFILL)",
        "source": "Yahoo chart API v8 (query1.finance.yahoo.com/v8/finance/chart) via the collector's own fetch_yahoo/_fetch_yahoo_window",
        "url_template": "https://query1.finance.yahoo.com/v8/finance/chart/{TICKER}?interval={YH_TF}&period1={p1}&period2={p2}&includePrePost=false",
        "forward_start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(FWD_START)),
        "fetch_end_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(END)),
        "warmup_only": "ctx rows ts < forward_start (warmup, never counted, AD-017); forward rows join the live tail; counted entries remain ONLY ts >= each track bind instant (executor R114 filter)",
        "no_lookahead": "closed_aligned_rows R48 guard (closed + time-aligned intraday); d1 capped at completed sessions (ts < now-36h margin); no future rows fetched",
        "counters_untouched": True,
        "symbols": {}}

# engine_symbol -> (yahoo_ticker, [tfs], disclosure)
AA1_UNIVERSE = {
    "AUDJPY": ("AUDJPY=X", ["m15", "h1", "d1"], "FX pair (Yahoo AUDJPY=X)"),
    "GBPJPY": ("GBPJPY=X", ["m15", "h1", "d1"], "FX pair (Yahoo GBPJPY=X)"),
    "USDJPY": ("USDJPY=X", ["m15", "h1", "d1"], "FX pair (Yahoo USDJPY=X); h1+m5 already live"),
    "USDCAD": ("USDCAD=X", ["h1", "d1"], "FX pair (Yahoo USDCAD=X); h1 base for CS-001/002"),
    "CADJPY": ("CADJPY=X", ["m15", "h1", "d1"], "FX pair (Yahoo CADJPY=X)"),
    "USDCHF": ("USDCHF=X", ["m15", "h1", "d1"], "FX pair (Yahoo USDCHF=X)"),
    "XAUUSD": ("GC=F", ["m15", "h1", "d1"], "COMEX gold futures proxy (standing feed since 2B); ctx ends 2025-12-31"),
    "XAGUSD": ("SI=F", ["m15", "h1", "d1"], "COMEX silver futures proxy (standing feed since 2B); ctx ends 2025-12-31"),
    "SPXUSD": ("ES=F", ["m15", "h1", "d1"], "CME E-mini S&P 500 futures proxy (standing feed); h1 live since 12-13"),
    "JPXJPY": ("^N225", ["m15", "h1", "d1"], "Nikkei 225 index (Yahoo ^N225); research series was HistData JPXJPY index M1 — same underlying index, source difference disclosed"),
}

# per-tf requested window starts (UTC epoch)
D1_START = 1766880000  # 2025-12-28T00:00:00Z (bridges the ctx boundary at 2025-12-31; dedup vs existing)
H1_START = 1766880000  # same start (full-year h1 repair; also covers the 620h warmup need)
M15_START = FWD_START - 680 * 1800  # 600-bar m30 derivation warmup + margin
NEED_START = {"d1": D1_START, "h1": H1_START, "m15": M15_START}
TF_SEC = col.TF_SEC


def read_existing_ts(sym: str, tf: str) -> set:
    ts = set()
    ctx = col.store_path("yah", sym, tf, 0, ctx=True)
    if ctx.exists():
        with gzip.open(ctx, "rt") as fh:
            for line in fh:
                p = line.split(",", 1)[0].strip()
                if p.isdigit():
                    ts.add(int(p))
    for f in col.BARS.glob("yah_%s_%s_*.csv.gz" % (sym, tf)):
        with gzip.open(f, "rt") as fh:
            for line in fh:
                p = line.split(",", 1)[0].strip()
                if p.isdigit():
                    ts.add(int(p))
    return ts


def fetch_with_retry(ticker: str, tf: str, s0: int, s1: int, tries: int = 6):
    rows = []
    for i in range(tries):
        rows = col.fetch_yahoo(ticker, tf, s0, s1)
        if rows:
            return rows, i + 1
        col.log("aa1 retry %d/%d %s %s [%d..%d] empty" % (i + 1, tries, ticker, tf, s0, s1))
        time.sleep(8 + 6 * i)
    return rows, tries


def run_pair(sym: str, ticker: str, tfs: list) -> dict:
    out = {"ticker": ticker, "tfs": {}}
    for tf in tfs:
        rec = {"tf": tf, "requested_start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NEED_START[tf])),
               "requested_end_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(END))}
        ex = read_existing_ts(sym, tf)
        rec["existing_rows"] = len(ex)
        rows, tries = fetch_with_retry(ticker, tf, NEED_START[tf], END)
        rec["fetch_attempts"] = tries
        if not rows:
            rec["status"] = "RESIDUAL_GAP (fetch empty after retries; fail-closed, no fabrication)"
            out["tfs"][tf] = rec
            col.log("aa1 %s %s: RESIDUAL GAP disclosed (0 rows)" % (sym, tf))
            continue
        # dedup within fetched + vs existing (keep first occurrence, sort asc)
        seen, uniq = set(), []
        for r in sorted(rows, key=lambda x: x[0]):
            if r[0] in seen or r[0] in ex:
                continue
            seen.add(r[0])
            uniq.append(r)
        rec["fetched_rows"] = len(rows)
        rec["dedup_skipped"] = len(rows) - len(uniq)
        if tf != "d1":
            # v43 EA1 R48 guard verbatim (closed + time-aligned intraday only)
            uniq = col.closed_aligned_rows(uniq, tf, END)
        if tf == "d1":
            # completed sessions only (avoid frozen-partial day bars; live collector continues)
            uniq = [r for r in uniq if r[0] < END - 36 * 3600]
        ctx_rows = [r for r in uniq if r[0] < FWD_START]
        fwd_rows = [r for r in uniq if r[0] >= FWD_START]
        touched = {}
        if ctx_rows:
            p = col.store_path("yah", sym, tf, 0, ctx=True)
            n = col.append_rows(p, ctx_rows)
            touched[str(p)] = n
        by_day = {}
        for r in fwd_rows:
            by_day.setdefault(col.store_path("yah", sym, tf, r[0]), []).append(r)
        for p, rr in sorted(by_day.items()):
            n = col.append_rows(p, rr)
            touched[str(p)] = n
        prov_files = {}
        for p in touched:
            pp = pathlib.Path(p)
            b = pp.read_bytes()
            prov_files[str(pp.relative_to(col.FWD))] = {
                "sha256": hashlib.sha256(b).hexdigest(), "appended_rows": touched[p],
                "bytes": len(b)}
            col.manifest_update({str(pp.relative_to(col.FWD)): {
                "sha256_12": prov_files[str(pp.relative_to(col.FWD))]["sha256"][:12],
                "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "kind": "context_warmup" if "_context" in pp.name else "forward"}})
        if fwd_rows:
            col.cp_update("yah:%s:%s" % (sym, tf),
                          {"last_ts": max(r[0] for r in fwd_rows),
                           "last_poll_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        col.backfill_log({"symbol": sym, "tf": tf, "kind": "aa1_data_backfill_R161",
                          "ticker": ticker,
                          "from_ts": uniq[0][0] if uniq else None,
                          "to_ts": uniq[-1][0] if uniq else None,
                          "ctx_rows": len(ctx_rows), "fwd_rows": len(fwd_rows),
                          "still_forward": True})
        rec.update({"appended_ctx_rows": len(ctx_rows), "appended_fwd_rows": len(fwd_rows),
                    "min_ts": (uniq[0][0] if uniq else None), "max_ts": (uniq[-1][0] if uniq else None),
                    "status": "OK", "files": prov_files})
        col.log("aa1 %s %s: +ctx %d +fwd %d (dedup skipped %d)"
                % (sym, tf, len(ctx_rows), len(fwd_rows), rec["dedup_skipped"]))
        out["tfs"][tf] = rec
    return out


def main() -> int:
    col.log("aa1 DATA BACKFILL start (R161): fwd_start=%s end=%s"
            % (PROV["forward_start_utc"], PROV["fetch_end_utc"]))
    for sym in sorted(AA1_UNIVERSE):
        ticker, tfs, disc = AA1_UNIVERSE[sym]
        col.log("aa1 %s via %s: %s" % (sym, ticker, disc))
        PROV["symbols"][sym] = {"disclosure": disc}
        PROV["symbols"][sym].update(run_pair(sym, ticker, tfs))
    (col.FWD / "backfill").mkdir(parents=True, exist_ok=True)
    out = col.FWD / "backfill" / "aa1_provenance_v53.json"
    out.write_text(json.dumps(PROV, indent=1, sort_keys=True) + "\n")
    col.log("aa1 provenance written: %s" % out)
    resid = [(s, tf) for s, v in PROV["symbols"].items() for tf, r in v["tfs"].items()
             if str(r.get("status", "")).startswith("RESIDUAL")]
    print("RESIDUAL_GAPS:", json.dumps(resid))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
