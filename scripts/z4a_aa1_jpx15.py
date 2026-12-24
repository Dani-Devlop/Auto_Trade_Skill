#!/usr/bin/env python3
"""v53 AA1 follow-up: extend JPXJPY (^N225) m15 window to the Yahoo 15m cap
(45 days) so the 600-bar m15 warmup is reachable (~21 session bars/day)."""
import sys, time, gzip, pathlib, hashlib
sys.path.insert(0, "/root/ats/scripts")
import v14_collector as col
STATE = pathlib.Path("/root/forward_state")
col.ROOT = STATE; col.FWD = STATE/"data"/"forward"; col.BARS = col.FWD/"bars"; col.CTX = col.FWD/"context"
col.MANIFEST = col.FWD/"manifest.json"; col.CHECKPOINTS = col.FWD/"checkpoints.json"; col.BACKFILL_LOG = col.FWD/"backfill_log.jsonl"
FWD_START = int(col.load_prereg(STATE)["forward_start_epoch_s"])
END = int(time.time())
START = END - 45 * 86400
sym, tf, ticker = "JPXJPY", "m15", "^N225"
ex = set()
ctx = col.store_path("yah", sym, tf, 0, ctx=True)
if ctx.exists():
    with gzip.open(ctx, "rt") as fh:
        for line in fh:
            p = line.split(",", 1)[0].strip()
            if p.isdigit(): ex.add(int(p))
for f in col.BARS.glob("yah_%s_%s_*.csv.gz" % (sym, tf)):
    with gzip.open(f, "rt") as fh:
        for line in fh:
            p = line.split(",", 1)[0].strip()
            if p.isdigit(): ex.add(int(p))
print("existing unique:", len(ex))
rows, tries = [], 0
for i in range(6):
    rows = col.fetch_yahoo(ticker, tf, START, END)
    if rows: break
    time.sleep(8 + 6*i)
print("fetched:", len(rows), "tries:", i+1)
seen, uniq = set(), []
for r in sorted(rows, key=lambda x: x[0]):
    if r[0] in seen or r[0] in ex: continue
    seen.add(r[0]); uniq.append(r)
uniq = col.closed_aligned_rows(uniq, tf, END)
ctx_rows = [r for r in uniq if r[0] < FWD_START]
fwd_rows = [r for r in uniq if r[0] >= FWD_START]
if ctx_rows:
    col.append_rows(ctx, ctx_rows)
if fwd_rows:
    by_day = {}
    for r in fwd_rows: by_day.setdefault(col.store_path("yah", sym, tf, r[0]), []).append(r)
    for p, rr in sorted(by_day.items()): col.append_rows(p, rr)
    col.cp_update("yah:%s:%s" % (sym, tf), {"last_ts": max(r[0] for r in fwd_rows),
                  "last_poll_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
col.backfill_log({"symbol": sym, "tf": tf, "kind": "aa1_data_backfill_R161_jpx_m15_45d",
                  "ticker": ticker, "from_ts": uniq[0][0] if uniq else None,
                  "to_ts": uniq[-1][0] if uniq else None,
                  "ctx_rows": len(ctx_rows), "fwd_rows": len(fwd_rows), "still_forward": True})
prov = {"symbol": sym, "tf": tf, "ticker": ticker, "window_start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(START)),
        "appended_ctx_rows": len(ctx_rows), "appended_fwd_rows": len(fwd_rows),
        "fetched_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
p = col.FWD/"backfill"/"aa1_jpxjpy_m15_45d_provenance.json"
p.write_text(__import__("json").dumps(prov, indent=1) + "\n")
print("JPX m15 extension: +ctx %d +fwd %d" % (len(ctx_rows), len(fwd_rows)))
