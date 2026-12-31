#!/usr/bin/env python3
"""v73 FG8/FG9 — MF-leg harvest (clone of v75_md_harvest with MF paths).
Same gates; ledger cycle tag 'v75-mf'; zero-delete append-only."""
import json, math, pathlib, time
ROOT = pathlib.Path("/root/ats")
RES = ROOT / "data/universe/grid_v75mf_results.jsonl"
rows = []
for ln in RES.read_text().splitlines():
    try:
        rows.append(json.loads(ln))
    except Exception:
        pass
evald = [r for r in rows if r.get("n") is not None and r.get("n", 0) >= 0]


def passes(r, wr, pf, dd, n):
    return (r.get("n", 0) >= n and (r.get("wr") or 0) > wr and
            (r.get("pf") or 0) > pf and (r.get("dd_pct_at_rung", 100) or 100) < dd)


binding = [r for r in evald if passes(r, 0.55, 1.5, 15.0, 30)]
triage = [r for r in evald if passes(r, 0.45, 1.3, 20.0, 30) and (r.get("exp_R") or 0) > 0]
ps = []
for r in evald:
    n = r.get("n", 0); wr = r.get("wr") or 0
    if n >= 30:
        z = (wr - 0.5) / math.sqrt(0.25 / n)
        from math import erf, sqrt
        p = 0.5 * (1 - erf(z / sqrt(2)))
        ps.append((r.get("candidate_id"), max(p, 1e-12)))
ps.sort(key=lambda x: x[1])
m = len(ps)
run = 1.0
bh_pass = 0
for i in range(m - 1, -1, -1):
    cid, p = ps[i]
    q = min(run, p * m / (i + 1))
    run = q
    if q <= 0.05:
        bh_pass += 1
summary = {
    "schema": "v75-mf-harvest", "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "rows_in_results": len(rows), "evaluated": len(evald),
    "binding_bar_passers": len(binding),
    "binding_bar": {"wr": 0.55, "pf": 1.5, "dd": 15.0, "n": 30},
    "md5_triage_passers": len(triage),
    "bh_fdr": {"method": "binomial-WR p0=0.5 normal-approx (disclosed)", "n_tested": m, "q_le_0.05": bh_pass},
}
(ROOT / "data/universe/v75_mf_harvest.json").write_text(json.dumps(summary, indent=1))
enq = ROOT / "data/universe/v75_mf_enqueue.jsonl"
seen = set()
if enq.exists():
    for ln in enq.read_text().splitlines():
        try:
            seen.add(json.loads(ln)["candidate_id"])
        except Exception:
            pass
added = 0
with enq.open("a") as fh:
    for r in binding:
        cid = r.get("candidate_id")
        if not cid or cid in seen:
            continue
        fh.write(json.dumps({"candidate_id": cid, "status": "ENQUEUED_WF",
                             "n": r.get("n"), "wr": r.get("wr"), "pf": r.get("pf"),
                             "exp_R": r.get("exp_R"), "dd_pct_at_rung": r.get("dd_pct_at_rung"),
                             "tf": r.get("tf"), "symbol": r.get("symbol"), "style": r.get("style"),
                             "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n")
        added += 1
led = ROOT / "data/universe/universe_ledger_v75.jsonl"
with led.open("a") as fh:
    for r in evald:
        cid = r.get("candidate_id")
        st = "GRID_BAR_PASS" if r in binding else "GRID_EVAL"
        fh.write(json.dumps({"cell": cid, "status": st, "cycle": "v75-mf",
                             "n": r.get("n"), "wr": r.get("wr"), "pf": r.get("pf"),
                             "exp_R": r.get("exp_R")}) + "\n")
print(json.dumps(summary))
print("enqueued_new=%d ledger_lines_total=%d" % (added, sum(1 for _ in led.open())))
