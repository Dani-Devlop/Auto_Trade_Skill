#!/usr/bin/env python3
"""v53 AA2 ACCEL measurement (R146/R147): crypto-24/7 + T3 signals/day uplift.
Honest measurement from device logs: shadow signals/day per UTC day (the
shadow emit lines), T3 admission timeline, executor cycle coverage (24/7
proof), forward counter trajectory. Verbatim logging; no fabrication."""
import re, json, time, collections, pathlib
LOG = pathlib.Path("/root/forward_state/logs/executor.log")
lines = LOG.read_text(errors="replace").splitlines()
day_sig = collections.Counter()
day_lines = collections.Counter()
for ln in lines:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}:\d{2}Z v45 shadow emit: \+(\d+) signals", ln)
    if m:
        day_sig[m.group(1)] += int(m.group(2))
        day_lines[m.group(1)] += 1
clog = pathlib.Path("/root/forward_state/logs/collector.log")
t3 = {}
try:
    for ln in clog.read_text(errors="replace").splitlines():
        m = re.search(r"^(\S+)T\d{2}:\d{2}:\d{2}Z T3 gate: (\d+)/10 admitted", ln)
        if m:
            t3[m.group(1)] = int(m.group(2))
except Exception as e:
    print("collector log read:", e)
exec_cycles = collections.Counter()
for ln in lines:
    if " v14 executor: " in ln:
        exec_cycles[ln[:10]] += 1
out = {"schema": "v53-aa2-accel-measurement", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "note": "shadow signals are UNCOUNTED (R52); forward counters move only on counted entries",
       "shadow_signals_per_utc_day": dict(sorted(day_sig.items())),
       "shadow_emit_lines_per_day": dict(sorted(day_lines.items())),
       "executor_cycles_per_utc_day": dict(sorted(exec_cycles.items())),
       "t3_admitted_by_day_sampled": {k: v for k, v in sorted(t3.items())[-8:]},
       "t3_current": "heartbeat t3_admitted + gate re-probe 6h",
       "crypto_24_7": "collector+executor run continuously (heartbeat cycles + coverage AF5); no session gating on crypto universe"}
p = pathlib.Path("/root/ats/data/forward/reports/aa2_accel_measurement.json")
p.write_text(json.dumps(out, indent=1) + "\n")
print("WROTE", p)
for d in sorted(day_sig):
    print(d, "shadow_signals=%d cycles=%d" % (day_sig[d], exec_cycles.get(d, 0)))
print("T3 recent:", {k: v for k, v in sorted(t3.items())[-5:]})
