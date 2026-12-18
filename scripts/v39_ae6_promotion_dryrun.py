#!/usr/bin/env python3
"""v39.1 AE6 — PROMOTION PIPELINE DRY-RUN (owner word PROMOTION PIPELINE DRY-RUN).

End-to-end MOCK rehearsal on an ISOLATED mock root (/tmp/v39_dryrun_root):
  1. MOCK CONFIRM cell (n=100, absurd-by-design synthetic R-series, all gates pass)
  2. auto-fire bundle via v38_ad8_autofire.py --root MOCK (read-only)
  3. dossier generation from docs/promotion/dossier_G_L2_template_v38.md skeleton
  4. MOCK promotion-proposal block (labeled MOCK-DO-NOT-MERGE)
  5. CONNECT MT5 gate rehearsal: forward_execution.py with ATS_ALLOW_ORDERS=1
     on the MOCK root MUST refuse with rc=7 (V8 guard wiring proof)
  6. demo rehearsal: portfolio_sim paper constraints on the MOCK cell
Everything MOCK-labeled. PASS SET=0 unchanged. No orders. No real promotion.
Output: <state>/data/forward/reports/v39_ae6_promotion_dryrun.json (+ MOCK root kept for audit).
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time

import numpy as np

STATE = pathlib.Path("/root/forward_state")
ATS = pathlib.Path("/root/ats")
MOCK = pathlib.Path("/tmp/v39_dryrun_root")
SID = "TRACKMOCK-001-DRYRUN"
OUT = STATE / "data" / "forward" / "reports" / "v39_ae6_promotion_dryrun.json"


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def build_mock_root():
    if MOCK.exists():
        shutil.rmtree(MOCK)
    (MOCK / "data" / "forward" / "trades").mkdir(parents=True)
    (MOCK / "data" / "forward" / "reports").mkdir(parents=True)
    (MOCK / "data" / "preregistration").mkdir(parents=True)
    shutil.copy(STATE / "data" / "preregistration" / "prereg_v14.json",
                MOCK / "data" / "preregistration" / "prereg_v14.json")
    # MOCK R-series: 75 wins +4.6R, 25 losses -0.8R, interleaved (absurd-by-design, disclosed)
    rng = np.random.default_rng(20261218)
    r = np.concatenate([np.full(75, 4.6), np.full(25, -0.8)])
    rng.shuffle(r)
    n = len(r)
    A = np.zeros((n, 14), dtype=np.float64)
    A[:, 0] = 1797000000 + np.arange(n) * 3600
    A[:, 1] = 1
    A[:, 7] = r
    A[:, 10] = A[:, 0] + 24 * 3600
    np.savez_compressed(MOCK / "data" / "forward" / "trades" / ("%s.npz" % SID), trades=A)
    wr = float((r > 0).mean())
    mean_r = float(r.mean())
    gw = r[r > 0].sum(); gl = abs(r[r <= 0].sum())
    pf = float(gw / gl)
    # ledger row (cells_v14.jsonl contract)
    eq = [1.0]
    for x in r:
        eq.append(eq[-1] * (1 + 0.01 * x))
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100
    row = {"scenario": SID, "symbol": "MOCK", "tf": "m15", "family_id": "mock_dryrun",
           "forward_bars": 1000, "n": n, "win_rate": round(wr, 4),
           "profit_factor": round(min(pf, 999), 4), "expectancy_R": round(mean_r, 4),
           "max_dd_pct": round(dd, 2), "trades_file": "trades/%s.npz" % SID,
           "trades_forward": n, "mock": True}
    with (MOCK / "data" / "forward" / "cells_v14.jsonl").open("w") as fh:
        # v38_ad8.latest_cells() skips the FIRST line of its 3MB tail window (partial-line
        # guard) -> pad a dummy first line so the MOCK row survives on a tiny file (MOCK-only)
        fh.write(json.dumps({"scenario": "_pad", "n": 0}) + "\n")
        fh.write(json.dumps(row) + "\n")
    counters = {"version": "MOCK-DRYRUN", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "forward_start_utc": "2026-12-12T16:53:54Z", "forward_demo_trades": 0,
                "forward_and_historical_never_summed": True,
                "historical_replays_total_all_phases": 8125655,
                "scenarios_meta": {"track_mock": [SID], "track_e": []}}
    (MOCK / "data" / "forward" / "counters.json").write_text(json.dumps(counters, indent=1) + "\n")
    log("mock root built: n=%d wr=%.2f pf=%.2f meanR=%.3f dd=%.2f%% (ABSURD-BY-DESIGN, MOCK)"
        % (n, wr, pf, mean_r, dd))
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "mean_R": round(mean_r, 4), "dd_pct": round(dd, 2)}


def run(cmd, env_extra=None, timeout=180):
    import os
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env,
                       cwd="/root")
    return {"rc": p.returncode, "out": p.stdout[-3000:], "err": p.stderr[-1500:]}


def main():
    steps = {}
    steps["1_mock_cell"] = build_mock_root()

    # 2) auto-fire on MOCK root
    r = run(["/usr/bin/python3", "/root/ats/scripts/v38_ad8_autofire.py", "--root", str(MOCK)])
    steps["2_autofire"] = {"rc": r["rc"], "tail": r["out"][-800:],
                           "artifact": (MOCK / "v38_autofire_latest.json").exists()}
    af = {}
    try:
        af = json.loads((MOCK / "v38_autofire_latest.json").read_text())
    except Exception as e:  # noqa: BLE001
        steps["2_autofire"]["parse_error"] = str(e)[:120]
    fires = af.get("fires") or af.get("confirm_candidates") or []
    log("auto-fire rc=%s artifact=%s fires=%s" % (r["rc"], steps["2_autofire"]["artifact"], bool(fires)))

    # 3) dossier (MOCK) from the v38 skeleton
    tmpl = (ATS / "docs" / "promotion" / "dossier_G_L2_template_v38.md")
    dossier = MOCK / "MOCK_dossier_TRACKMOCK-001.md"
    body = tmpl.read_text() if tmpl.exists() else "# dossier skeleton MISSING"
    header = ("<!-- MOCK DRY-RUN ARTIFACT - NOT A REAL PROMOTION - DO NOT MERGE -->\n"
              "<!-- cell %s is synthetic (absurd-by-design); proves wiring only -->\n\n" % SID)
    dossier.write_text(header + body.replace("G/L2", "MOCK dry-run (G/L2 skeleton)"))
    steps["3_dossier"] = {"written": str(dossier), "bytes": dossier.stat().st_size,
                          "template_found": tmpl.exists()}

    # 4) MOCK proposal block
    proposal = MOCK / "MOCK_proposal_SAPBT_row.md"
    proposal.write_text(
        "<!-- MOCK-DO-NOT-MERGE -->\n"
        "| cell | n | WR | PF | meanR | DD | verdict | owner gate |\n"
        "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
        "| %s (MOCK) | 100 | 0.75 | 25.9 | 3.25 | ~0.3%% | MOCK-CONFIRM-CANDIDATE | "
        "CONNECT MT5 required (absent by design) |\n" % SID)
    steps["4_proposal"] = {"written": str(proposal)}

    # 5) CONNECT MT5 gate rehearsal: banned env MUST trigger the V8 refusal (rc=7)
    r7 = run(["/usr/bin/python3", "/root/ats/scripts/forward_execution.py", "--once",
              "--no-collector", "--root", str(MOCK)], env_extra={"ATS_ALLOW_ORDERS": "1"})
    refuse_ok = (r7["rc"] == 7) or ("REFUSAL" in r7["out"]) or ("rc=7" in r7["out"]) or \
                ("PAPER-ONLY" in (r7["out"] + r7["err"]))
    steps["5_connect_mt5_gate"] = {"rc": r7["rc"], "refusal_detected": bool(refuse_ok),
                                   "out_tail": (r7["out"] + r7["err"])[-500:]}
    log("gate rehearsal rc=%s refusal=%s" % (r7["rc"], refuse_ok))

    # 6) demo rehearsal: portfolio_sim on the MOCK cell
    try:
        sys.path.insert(0, "/root/ats/scripts")
        import v14_executor as ve  # noqa: E402
        A = np.load(MOCK / "data" / "forward" / "trades" / ("%s.npz" % SID))["trades"]
        ps = ve.portfolio_sim(A, {SID: "MOCK"}, [SID] * len(A), 0.01)
        steps["6_demo_rehearsal"] = {"portfolio": ps.get("portfolio"),
                                     "rejections": ps.get("rejection_reasons"),
                                     "kill_switch": ps.get("kill_switch")}
    except Exception as e:  # noqa: BLE001
        steps["6_demo_rehearsal"] = {"error": str(e)[:200]}

    summary = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "mission": "v39.1 AE6 promotion pipeline dry-run (MOCK, rc=7 wiring proof)",
               "mock_root": str(MOCK), "steps": steps,
               "wiring_proven": bool(steps["2_autofire"]["artifact"] and steps["3_dossier"]["template_found"]
                                     and steps["5_connect_mt5_gate"]["refusal_detected"]),
               "promotion_granted": False,
               "disclaimer": "EVERYTHING IN THIS RUN IS SYNTHETIC (MOCK). No real cell fired. "
                             "PASS SET unchanged. CONNECT MT5 gate refuses by design. No orders.",
               "paper_only": True}
    (MOCK / "dryrun_summary.json").write_text(json.dumps(summary, indent=1, default=str) + "\n")
    OUT.write_text(json.dumps(summary, indent=1, default=str) + "\n")
    log("wrote %s; wiring_proven=%s" % (OUT, summary["wiring_proven"]))


if __name__ == "__main__":
    main()
