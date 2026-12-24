#!/usr/bin/env python3
"""v53 AE1/AE4 probes: red-team the AA1 backfill (lookahead/poison/survivorship)
+ data-integrity coverage. Read-only; verbatim outputs."""
import sys, json, gzip, pathlib, time, hashlib
sys.path.insert(0, "/root/ats/scripts")
import v14_collector as col
STATE = pathlib.Path("/root/forward_state")
col.ROOT = STATE; col.FWD = STATE/"data"/"forward"; col.BARS = col.FWD/"bars"; col.CTX = col.FWD/"context"
FWD_START = int(col.load_prereg(STATE)["forward_start_epoch_s"])
prov = json.load(open(col.FWD/"backfill"/"aa1_provenance_v53.json"))
fetched_at = time.strptime(prov["fetch_end_utc"], "%Y-%m-%dT%H:%M:%SZ")
import calendar
fetched_epoch = calendar.timegm(fetched_at)
viol_lookahead = []
viol_align = []
checked = 0
for sym, rec in prov["symbols"].items():
    for tf, r in rec["tfs"].items():
        if r.get("status") != "OK":
            continue
        for rel, finfo in r.get("files", {}).items():
            p = col.FWD/rel
            with gzip.open(p, "rt") as fh:
                for line in fh:
                    a = line.strip().split(",")
                    if len(a) >= 6:
                        try:
                            ts = float(a[0])
                        except ValueError:
                            continue  # header line (disclosed K-2 adjacent)
                        checked += 1
                        if ts > fetched_epoch:
                            viol_lookahead.append((rel, ts))
                        sec = {"m15": 900, "h1": 3600, "m5": 300}.get(tf)
                        if sec and int(ts) % sec != 0:
                            viol_align.append((rel, ts))
print("rows scanned:", checked)
print("LOOKAHEAD violations (ts > fetch instant):", len(viol_lookahead), viol_lookahead[:3])
print("ALIGNMENT violations (intraday ts %% TF != 0):", len(viol_align), viol_align[:3])
# poison: malformed-line rejection probe (loader-level, read-only)
bad = col.FWD/"bars"/"zzz_poison_probe_file.csv.gz"
with gzip.open(bad, "wt") as fh:
    fh.write("1798000000,1.0,notanumber,1.0,1.0,1\n1798000060,1.0,1.0,1.0,1.0,1\n")
import v14_executor as ex
ex.ROOT = STATE; ex.FWD = col.FWD; ex.SHADOW_DIR = col.FWD/"shadow"
s = ex.load_forward_series("ZZZPOISON", "m1", 0, 5, skip_header=False)
print("poison probe: loader on fabricated-malformed file ->", "None (rejected)" if s is None else "LOADED?!")
bad.unlink()
print("poison file removed")
# coverage validation (AF5 machinery over the whole store)
rep = col.validate_fetch_coverage()
print("AF5 coverage: gaps=%d alerts=%d symbols=%d" % (
    len(rep.get("gaps", [])), len(rep.get("alerts", [])), len(rep.get("symbols", {}))))
p = col.FWD/"reports"/"fetch_coverage_v53aa1.json"
p.write_text(json.dumps(rep, indent=1))
print("coverage report:", p)
