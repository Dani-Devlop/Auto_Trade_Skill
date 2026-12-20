#!/usr/bin/env python3
"""v39.1 AF3 — SINGLE SOURCE OF TRUTH REGISTRY SYNC (R37).

Compares the CODE's expected scenario composition (executor select_scenarios,
statically mirrored here so it runs on BOTH sandbox and device) against the
STATE's counters.scenarios_meta. Writes a drift report and emits a drift alarm
line (the alerts relay picks FATAL/anomaly lines up; when run with --tg it
sends directly). Read-only.

Expected composition (frozen, mirrors scripts/v14_executor.py constants):
  track_a 3 / track_b 0 / track_e 5 / track_f 5 / track_g 2 / track_k 2 /
  track_h34 1 / track_l2 1 / track_m 1 / track_n 1 / track_p 1 / track_r 1 /
  track_z 2 (v313l IE1) / track_w 37 v2 (3M IA0) / track_v 46 (v33 IA1) / track_c 18  => total 126
"""
import argparse
import json
import pathlib
import sys
import time

EXPECTED = {
    "track_a": 3, "track_b": 0, "track_e": 5, "track_f": 5, "track_g": 2,
    "track_k": 2, "track_h34": 1, "track_l2": 1, "track_m": 1, "track_n": 1,
    "track_p": 1, "track_r": 1, "track_z": 2, "track_w": 37, "track_v": 46,
    "track_x": 2, "track_ag": 3, "track_y": 59, "track_aa": 10, "track_ab": 1, "track_ac": 25, "track_ad": 2, "track_c": 18,
}
EXPECTED_TOTAL = 228  # 43 + 37 W v2 + 46 V + 2 X + 3 AG (2W LB1) + 59 Y (3L IB1) + 10 AA (3M v38 MB1) + 1 AB (3M v38 MC) + 25 AC (3N v39 IB1) + 2 AD (3N v39 IC) - corrected-convention composition
# staging tracks with CODE counterparts (v40/v43/v38 3J IB3 + v313l IE1) - they appear
# in counters scenarios_meta post-refresh but their sizes are bind-gated separately
KNOWN_TRACKS = set(EXPECTED) | {"track_t", "track_t2", "track_u2"}

def check(state_root: pathlib.Path, code_repo: pathlib.Path) -> dict:
    counters = json.loads((state_root / "data/forward/counters.json").read_text())
    meta = counters.get("scenarios_meta") or {}
    report = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "state_root": str(state_root), "drifts": [], "ok": True}
    # 1. composition drift
    sizes = {t: len(meta.get(t) or []) for t in sorted(set(list(meta.keys()) + list(EXPECTED.keys())))}
    report["sizes"] = sizes
    for t, want in EXPECTED.items():
        got = sizes.get(t, 0)
        if got != want:
            report["drifts"].append({"kind": "composition", "track": t, "expected": want, "actual": got})
    if sum(sizes.get(t, 0) for t in EXPECTED) != EXPECTED_TOTAL:
        report["drifts"].append({"kind": "total", "expected": EXPECTED_TOTAL,
                                 "actual": sum(sizes.get(t, 0) for t in EXPECTED)})
    # 2. UNKNOWN tracks in state (state-side additions without a code counterpart)
    for t in meta:
        if t not in KNOWN_TRACKS and t != "track_c":
            report["drifts"].append({"kind": "unknown_track", "track": t, "ids": len(meta.get(t) or [])})
    # 3. code-side markers (the code must carry every cell id the state knows)
    ex = (code_repo / "scripts/v14_executor.py").read_text(errors="replace")
    for tr, ids in meta.items():
        for sid in ids or []:
            if sid.startswith("V10-"):
                continue  # registry-backed cells (composition check covers them)
            if sid not in ex:
                report["drifts"].append({"kind": "cell_id_missing_in_code", "track": tr, "id": sid})
    # 4. bind consistency: every non-A counted track with a bind constant in code
    for tr in ("track_f", "track_g", "track_k", "track_h34", "track_l2", "track_m",
               "track_n", "track_p", "track_r", "track_z", "track_ag"):
        st_val = counters.get("%s_bound_utc" % tr)
        code_has = ("TRACK_%s_FORWARD_START_UTC" % tr.upper().replace("TRACK_", "")) or ""
        key = "TRACK_%s_FORWARD_START_UTC" % tr.split("_", 1)[1].upper()
        in_code = key in ex
        if st_val and not in_code:
            report["drifts"].append({"kind": "bind_state_without_code", "track": tr})
        if (st_val is None) and in_code and ("%s_FORWARD_START_UTC = None" % key) not in ex \
                and ("= None" not in ex):
            pass  # pin-format handled at refresh time
    report["ok"] = not report["drifts"]
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state-root", default="/root/forward_state")
    ap.add_argument("--code-repo", default="/root/ats")
    ap.add_argument("--out", default=None)
    ap.add_argument("--tg", action="store_true", help="send drift alarm via alerts.reporter")
    a = ap.parse_args()
    rep = check(pathlib.Path(a.state_root), pathlib.Path(a.code_repo))
    out = pathlib.Path(a.out) if a.out else pathlib.Path(a.state_root) / "data/forward/reports/v39_registry_sync.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=1) + "\n")
    if rep["drifts"]:
        print("REGISTRY DRIFT (%d):" % len(rep["drifts"]))
        for d in rep["drifts"]:
            print("  ", json.dumps(d))
        if a.tg:
            import os
            try:
                sys.path.insert(0, str(pathlib.Path(a.code_repo)))
                from alerts.reporter import send_telegram
                send_telegram("ATS REGISTRY DRIFT ALARM (AF3/R37): %d drift(s) — see %s\n%s"
                              % (len(rep["drifts"]), out, json.dumps(rep["drifts"])[:900]))
            except Exception as e:  # noqa: BLE001
                print("TG alarm FAIL:", e)
    else:
        print("registry sync OK: composition %d tracks, total %d, no drift"
              % (len(rep["sizes"]), sum(rep["sizes"].values())))
    sys.exit(0 if rep["ok"] else 3)


if __name__ == "__main__":
    main()
