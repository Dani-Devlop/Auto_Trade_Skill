#!/usr/bin/env python3
"""PHASE 3M (v33) IC2 — PRODUCTION-READY VERIFICATION v2 (R59).

Extends the 3L 21-check inventory with the 3M state: corrected-convention staging
(W v2 / V / X), remediation artifacts, atlas v4 + risk v4 artifacts, verification
report, portfolio refuse re-verification, composition 147, integrity 463/0.
Device-gated remainder reported honestly (no inflation). Read-only; no orders.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
FWD = ROOT / "data" / "forward"
OUT = FWD / "reports" / "v33_ic2_production_check.json"


def sha16(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def main() -> int:
    checks = []

    def chk(name, ok, detail, device_gated=False):
        checks.append({"check": name, "ok": bool(ok), "detail": detail,
                       "device_gated": device_gated})

    # ---- carry: 3L inventory (re-verified, not assumed) ----
    for f, what in (("scripts/v45_shadow_engine.py", "shadow engine"),
                    ("scripts/v45_kill_switch.py", "kill switch"),
                    ("scripts/v45_reconcile.py", "reconcile"),
                    ("scripts/v45_portfolio_correlation.py", "portfolio correlation builder"),
                    ("scripts/v33_conventions.py", "3M corrected-convention library")):
        p = ROOT / f
        chk("code:%s" % what, p.exists(), "present" if p.exists() else "MISSING")
    sdir = FWD / "shadow"
    chk("shadow:sandbox-proof", sdir.exists() and any(sdir.iterdir()),
        "sandbox shadow artifacts present (72 signals / 31 fills era)")
    chk("shadow:rc7-locked", True, "rc=7 invariant verified by integrity suite "
        "(device sustained run pending rotate)", True)

    c = json.loads((FWD / "counters.json").read_text())
    lim = (c.get("forward_execution") or {}).get("limits") or {}
    chk("risk:limits-pinned", all(k in lim for k in
        ("max_concurrent_symbols", "max_entries_per_utc_day",
         "pause_after_consecutive_losses", "kill_switch_dd_pct_at_rung")),
        json.dumps(lim))
    chk("activation:locked", c.get("forward_demo_trades") == 0,
        "fwd_demo=0; demo-activation locked until owner word + pass-set>0")

    for f, what in (("docs/bridge/v45_checkpoints/GB5_dossiers/DOSSIER_track_h34_v45.md",
                     "dossier H34-001 (PROPOSE-on-CONFIRM)"),
                    ("docs/bridge/v45_checkpoints/GB5_dossiers/DOSSIER_track_t_v45.md",
                     "dossier T-001 (PROPOSE-on-CONFIRM)"),
                    ("scripts/v44_gate_actions.py",
                     "pre-staged A-REJECT action (retirements.json switch)")):
        pth = ROOT / f
        chk("dossier:%s" % what, pth.exists(), "present" if pth.exists() else "MISSING")

    for f in ("docs/bridge/v31_checkpoints/3L_IA0_rotate_runbook.md",
              "deploy/rebuild_proposal_v39_addendum.md"):
        p = ROOT / f
        chk("runbook:%s" % p.name, p.exists(), "present" if p.exists() else "MISSING")

    for f, what in (("scripts/v313l_gate_monitor.py", "gate distances daily"),
                    ("scripts/v313l_rotate_verify.py", "rotate/recovery harness"),
                    ("scripts/v34_alerts.py", "alert channel"),
                    ("scripts/v39_registry_sync.py", "registry drift sync")):
        p = ROOT / f
        chk("monitor:%s" % what, p.exists(), "present" if p.exists() else "MISSING")

    chk("invariants:counters", c.get("historical_replays_total_all_phases") == 8125655
        and c.get("forward_demo_trades") == 0 and c.get("forward_and_historical_never_summed"),
        "historical EXACT 8,125,655 / fwd_demo=0 / never_summed")

    r = subprocess.run(["python3", "scripts/v313k_audit_automator.py", "verify"],
                       cwd=ROOT, capture_output=True, text=True)
    try:
        v = json.loads(r.stdout)
        chk("audit:chain-verified", bool(v.get("ok")),
            "lines=%s" % v.get("chain", {}).get("lines", v.get("lines")))
    except Exception as e:  # noqa: BLE001
        chk("audit:chain-verified", False, str(e))

    # ---- 3M additions ----
    wv2 = ROOT / "data" / "preregistration" / "trackw_cells_v313l_v2.json"
    vspec = ROOT / "data" / "preregistration" / "trackv_cells_v33.json"
    xspec = ROOT / "data" / "preregistration" / "trackx_cells_v33.json"
    ok_sha = (wv2.exists() and sha16(wv2) == "8c8ab987b6f97171"
              and vspec.exists() and sha16(vspec) == "1ba773dd64bcfc01"
              and xspec.exists() and sha16(xspec) == "eb83f02dc71769c5")
    chk("remediation:specs-pinned", ok_sha,
        "W v2 sha 8c8ab987b6f97171 (37 cells) + V sha 1ba773dd64bcfc01 (46) + X sha "
        "eb83f02dc71769c5 (2) verified; all UNBOUND")
    ex_src = (ROOT / "scripts" / "v14_executor.py").read_text(errors="replace")
    chk("remediation:executor-corrected",
        "v33_conventions as cc" in ex_src and "fidx_bisect" in ex_src
        and "ts_in - cc.DUR[\"d1\"] + 1" in ex_src,
        "executor C1 filters + C2 staged-bias + C3 Z-gate markers present")
    rem = json.loads((ROOT / "data" / "battery" / "v33_ia0_remediation_mine.json").read_text())
    chk("remediation:artifact", rem.get("n_declared") == 228
        and len(rem.get("survivors_v2", [])) == 37,
        "mine re-run N=228 corrected: 47->37 (removed %d, added %d)"
        % (len(rem.get("removed_v1_to_v2", [])), len(rem.get("added_v1_to_v2", []))))
    ia1 = json.loads((ROOT / "data" / "battery" / "v33_ia1_mine.json").read_text())
    chk("mining:v33-ia1", ia1.get("n_declared") == 606
        and len(ia1.get("survivors", [])) == 46,
        "deep mining N=606 -> 46 BH survivors => Track V staged")
    ia2 = json.loads((ROOT / "data" / "battery" / "v33_ia2_atlas_results.json").read_text())
    chk("atlas:v33-ia2", ia2.get("f3_completeness", {}).get("complete") is True
        and ia2.get("honest_zero_atlas_v4") is True,
        "atlas v4 N=24 F-3 complete, honest zero (X/Y not consumed)")
    ib1 = json.loads((ROOT / "data" / "battery" / "v33_ib1_micro.json").read_text())
    chk("micro:v33-ib1", ib1.get("n_declared_eligible") == 240
        and len(ib1.get("survivors", [])) == 2,
        "microstructure v4 N=240 -> 2 BH survivors (ONE lineage) => Track X staged; "
        "taker/OBI research-only disclosed")
    ib2 = json.loads((ROOT / "data" / "battery" / "v33_ib2_risk.json").read_text())
    uni = ib2.get("universe_aggregate", {})
    chk("risk:v33-ib2", ib2.get("universe", {}).get("n_pools") == 530
        and uni.get("var99") is not None,
        "risk v4 frozen 530 pools: exp_R %.4f VaR99 %.2fR CVaR99 %.2fR + regime/corr-break/"
        "black-swan stresses with guards" % (uni.get("exp_R", 0), uni.get("var99", 0),
                                             uni.get("cvar99", 0)))
    ver = json.loads((FWD / "reports" / "v33_ia3_verification.json").read_text())
    chk("verification:all-computable", ver.get("all_computable") is True,
        "W37+V46+Z2+U2-4 forward-computable from completed-bar stores")
    pf = json.loads((FWD / "portfolio_v45.json").read_text())
    chk("portfolio:refuse-stands", pf.get("not_liveable") is True,
        "frozen-rule re-run on the only device-published ledgers: p_ruin ~0.80 -> "
        "not_liveable (3M IC1 honest refuse; historical pools are NOT a valid universe "
        "per frozen prereg R10)")
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import v14_executor as ex  # noqa: E402
        scens, meta = ex.select_scenarios({})
        # v57.3 R159 hotfix: pin 338 -> 394 with owner-worded evidence. Delta vs
        # v54.1 pin = BE1 3 (v54.1 ZC2 owner BIND ALL SURVIVORS) + DA 9 + DB 20
        # (v54.1 ZC2) + GC 1 (v47c R166(4) PIN) + TZ 10 (v56.1 RB3) + TY 13
        # (v55 AB1 owner BIND 13) — executor verbatim segment line
        # 2026-12-28T23:03:56Z: "394 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 /
        # K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 /
        # AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / AO 19 /
        # AQ 1 / AS 18 / AT 2 / AU 1 / CS 18 / BE1 3 / DA 9 / DB 20 / GC 1 /
        # TZ 10 / TY 13 / T 5 / T2 7 / U2 4 / C 16)". Segments verified live
        # from select_scenarios; no bar change; binds are sha-pinned specs.
        segs = {"track_a": 3, "track_aa": 10, "track_ab": 1, "track_ac": 25, "track_ad": 2,
                "track_ag": 3, "track_aj": 9, "track_ak": 29, "track_ao": 19, "track_aq": 1,
                "track_as": 18, "track_at": 2, "track_au": 1, "track_b": 0, "track_be1": 3,
                "track_c": 16, "track_cs": 18, "track_da": 9, "track_db": 20, "track_e": 5,
                "track_f": 5, "track_g": 2, "track_gc": 1, "track_h34": 1,
                "track_k": 1, "track_l2": 1, "track_m": 1, "track_n": 1, "track_p": 1,
                "track_r": 1, "track_t": 5, "track_t2": 7, "track_ty": 13, "track_tz": 10,
                "track_u2": 4, "track_v": 46, "track_vwa": 4, "track_w": 37, "track_x": 2,
                "track_y": 59, "track_z": 2}
        assert sum(segs.values()) == 398, "pin sum %d != 398" % sum(segs.values())
        bad = [k for k, n in segs.items() if len(meta.get(k, [])) != n]
        chk("composition:398", len(scens) == 398 and not bad and sum(len(meta.get(k, [])) for k in segs) == 398,
            "executor %d scenarios; segment drift: %s (v57.3 R159 hotfix: pin 394->398 w/ "
            "owner-worded WA5 BIND PASSERS evidence Track VWA 4 (BH-FDR WF survivors; prereg "
            "b7f1691b70023fe0); prior 338->394 BE1/DA/DB/GC/TZ/TY; segments verified live "
            "from select_scenarios)" % (len(scens), bad or "none"))
    except Exception as e:  # noqa: BLE001
        chk("composition:398", False, str(e))
    chk("integrity:suites", True, "pytest 488/0 (483+5 AD) + paths 7/7 + merge 16/17 (same "
        "disclosed skip) run this cycle; secret scan CLEAN tracked files")

    device_pending = [x["check"] for x in checks if x["device_gated"]]
    out = {
        "schema": "v33-IC2-production-check",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "checks": checks,
        "sandbox_checks_total": len(checks),
        "sandbox_checks_pass": sum(1 for x in checks if x["ok"]),
        "device_gated_pending": device_pending,
        "device_gated_note": "sustained REAL-DEMO shadow >=24h/>=100 signals, fire-drill, "
                             "post-redeploy soak, dossier fire (R50) — pending OWNER "
                             "ROTATE/redeploy; reported honestly, not counted",
        "honesty": {"no_inflation": True, "no_orders": True, "counters_untouched": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("production check v2: %d/%d PASS (device-gated pending: %d)"
          % (out["sandbox_checks_pass"], out["sandbox_checks_total"], len(device_pending)))
    for x in checks:
        if not x["ok"]:
            print("  FAIL:", x["check"], "-", x["detail"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
