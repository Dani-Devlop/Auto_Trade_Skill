#!/usr/bin/env python3
"""v53 AA1: ingest the sandbox-fetched ^N225 deep history (720d h1+d1; device
Yahoo was rate-limited). Payload rows re-split by the REAL forward_start,
deduped against the live store, appended via the collector's own machinery.
Same provenance discipline (R161)."""
import sys, time, gzip, pathlib, json, hashlib, base64
sys.path.insert(0, "/root/ats/scripts")
import v14_collector as col
STATE = pathlib.Path("/root/forward_state")
col.ROOT = STATE; col.FWD = STATE/"data"/"forward"; col.BARS = col.FWD/"bars"; col.CTX = col.FWD/"context"
col.MANIFEST = col.FWD/"manifest.json"; col.CHECKPOINTS = col.FWD/"checkpoints.json"; col.BACKFILL_LOG = col.FWD/"backfill_log.jsonl"
FWD_START = int(col.load_prereg(STATE)["forward_start_epoch_s"])
END = int(time.time())
def existing(sym, tf):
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
    return ex
PROV = {"schema": "v53-aa1-jpxjpy-deep-ingest", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "Yahoo chart API v8 (^N225) fetched SANDBOX-side (device Yahoo rate-limited; disclosed), uploaded via SSH+base64",
        "forward_start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(FWD_START)), "windows": {}}
sym, ticker = "JPXJPY", "^N225"
for tf in ("h1", "d1"):
    raw = json.loads(gzip.decompress(open("/tmp/jpx_%s.b64" % tf, "rb").read()).decode())  # deploy3 wrote decoded gz binaries under .b64 names
    rows = [tuple(r) for r in (raw["ctx"] + raw["fwd"])]
    rows = sorted(set(rows), key=lambda x: x[0])
    ex = existing(sym, tf)
    seen, uniq = set(), []
    for r in rows:
        if r[0] in seen or r[0] in ex: continue
        seen.add(r[0]); uniq.append(r)
    ctx_rows = [r for r in uniq if r[0] < FWD_START]
    fwd_rows = [r for r in uniq if r[0] >= FWD_START]
    if ctx_rows:
        col.append_rows(col.store_path("yah", sym, tf, 0, ctx=True), ctx_rows)
    if fwd_rows:
        by_day = {}
        for r in fwd_rows: by_day.setdefault(col.store_path("yah", sym, tf, r[0]), []).append(r)
        for p, rr in sorted(by_day.items()): col.append_rows(p, rr)
        col.cp_update("yah:%s:%s" % (sym, tf), {"last_ts": max(r[0] for r in fwd_rows),
                      "last_poll_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    col.backfill_log({"symbol": sym, "tf": tf, "kind": "aa1_data_backfill_R161_jpx_deep_sandboxfetch",
                      "ticker": ticker, "from_ts": uniq[0][0] if uniq else None,
                      "to_ts": uniq[-1][0] if uniq else None,
                      "ctx_rows": len(ctx_rows), "fwd_rows": len(fwd_rows), "still_forward": True})
    PROV["windows"][tf] = {"payload_rows": len(rows), "dedup_skipped": len(rows)-len(uniq),
                           "appended_ctx_rows": len(ctx_rows), "appended_fwd_rows": len(fwd_rows),
                           "new_unique_total": len(ex)+len(uniq),
                           "window_start_utc": raw["window_start_utc"] if "window_start_utc" in raw else None}
    print("JPXJPY %s ingest: +ctx %d +fwd %d (dedup skipped %d, total ~%d)" % (
        tf, len(ctx_rows), len(fwd_rows), len(rows)-len(uniq), len(ex)+len(uniq)))
p = col.FWD/"backfill"/"aa1_jpxjpy_deep_provenance.json"
p.write_text(json.dumps(PROV, indent=1) + "\n")
print("provenance written")
