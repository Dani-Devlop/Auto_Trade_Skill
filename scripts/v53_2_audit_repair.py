#!/usr/bin/env python3
"""v53.2 audit repair + appends (v313k_audit_repair precedent, disclosed).

DEFECT (disclosed verbatim): the v53 cycle (bdd5c40, 2026-12-24T15:22:45Z)
CLAIMED audit appends seq 111..115 in its checkpoint text, but the COMMITTED
ledger ends at seq 110 — the appends were written to the repo working tree and
never staged; this cycle's tree cleanup (git checkout on the mirror ledger)
removed the unstaged rows. No artifact was lost (all underlying actions are
committed as checkpoints/commits); only the ledger ROWS were lost. Repair:
re-record the v53 actions as a single consolidated REPAIR entry (seq 111) +
append the 4 v53_2 cycle entries (seq 112..115). Chain verified after every
append. Second defect disclosed: the LIVE state-tree ledger
(/root/forward_state/data/forward/audit/v36k_ledger.jsonl) is STALE at seq 85
(last write 2026-12-23, v47.1 era) — v53-era writers used the repo tree; a
one-time live-tree resync is flagged for an owner-worded repair cycle (R51: not
silently rewritten now).
"""
import hashlib
import json
import pathlib
import time

MIRROR = pathlib.Path("/root/ats/data/forward/audit/v36k_ledger.jsonl")
ACTOR = "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>"


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha(prev, core):
    return hashlib.sha256((prev + canon(core)).encode("utf-8")).hexdigest()


def read_entries(p):
    out = []
    for line in p.read_text().splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def append(p, action, note, refs, commit):
    entries = read_entries(p)
    last = entries[-1]
    assert "seq" in last and "prev" in last and "sha" in last, "tail not chained"
    core = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "action": action, "actor": ACTOR, "note": note, "refs": refs, "commit": commit}
    rec = {"seq": last["seq"] + 1, "prev": last["sha"], "sha": sha(last["sha"], core), **core}
    with p.open("a") as fh:
        fh.write(canon(rec) + "\n")
    return rec


def verify(p):
    prev = "0" * 64
    n = 0
    for raw in p.read_text().splitlines():
        raw = raw.strip()
        if not raw:
            continue
        rec = json.loads(raw)
        assert rec.get("seq") == n and rec.get("prev") == prev, (n, rec.get("seq"))
        core = {k: rec[k] for k in ("utc", "action", "actor", "note", "refs", "commit") if k in rec}
        assert rec.get("sha") == sha(prev, core), "sha mismatch at %d" % n
        prev = rec["sha"]
        n += 1
    return {"ok": True, "lines": n, "last_seq": n - 1}


ENTRIES = [
    ("v53_audit_repair_rows_111_115",
     "DEFECT DISCLOSED: v53 (bdd5c40) checkpoint claimed audit appends seq 111..115 (AA0 bind-cs, AA1 backfill, "
     "AA2/3/4 accel+reconcile+hold-ap, AB/AC/AD/AE batch, AF/AG final) but the committed ledger ended at seq 110 "
     "(rows written unstaged to the repo working tree, then removed by this cycle's tree cleanup). All underlying "
     "actions ARE committed as checkpoints+commits (AA0_bind_cs.md, AA1_data_backfill.md, AA2_accel_measurement.md, "
     "AA3_reconcile_parity.md, AA4_hold_ap.md, AB/AC/AD/AE/AF/AG md files; commits f4257e8 a7accbf aa0d7bf 00022b7 "
     "bdd5c40). This entry re-records those five actions as ONE consolidated ledger row; no artifact lost; "
     "SECOND DEFECT: live state-tree ledger stale at seq 85 (2026-12-23, v47.1 era writer duality) — one-time "
     "resync flagged for an owner-worded repair cycle (R51: not silently rewritten now).",
     ["docs/bridge/v53_checkpoints/AA0_bind_cs.md", "docs/bridge/v53_checkpoints/AA1_data_backfill.md",
      "docs/bridge/v53_checkpoints/AA2_accel_measurement.md", "docs/bridge/v53_checkpoints/AA3_reconcile_parity.md",
      "docs/bridge/v53_checkpoints/AA4_hold_ap.md", "docs/bridge/v53_checkpoints/AG_tests_rubric_forks_contingency.md"],
     "bdd5c40"),
    ("v53_2_AG_BA_steady_state",
     "AG-RESUME verified (AG1..AG6 complete at bdd5c40; suite 713/0 re-run in BF1) + BA1-BA6: forward rates measured "
     "(A 1.84/d, K-002 2.35/d, H34 1.32/d), ETAs (A~12-29 prestaged-REJECT, K-002~12-30 first-confirm candidate), "
     "first-confirm ABSENT, dossier v5 CHAIN UNMET; fwd=22 res=116",
     ["docs/bridge/v53_checkpoints/v53_2_AG_resume_verification.md",
      "docs/bridge/v53_checkpoints/v53_2_BA_steady_state.md",
      "data/forward/reports/v53_2_gate_distances.json"], "a0f5366"),
    ("v53_2_BB_BC_BD_readiness",
     "production 31/31+21/21 (pin 244->338 R163), MOCK rehearsal PASS on current code + rc7 x2, 10k MC re-run "
     "BUILD-ONLY investable=0 REFUSE, red-team fresh REJECT (poison/alignment/rc7), chaos PASS md5-identical, "
     "reconcile MISMATCH=0, dashboard fresh",
     ["docs/bridge/v53_checkpoints/v53_2_BB_production_demo.md",
      "docs/bridge/v53_checkpoints/v53_2_BC_portfolio_risk.md",
      "docs/bridge/v53_checkpoints/v53_2_BD_redteam_chaos.md"], "7937fac"),
    ("v53_2_BE_BF_research_tests",
     "BE1 round-3: prereg 7299a1db3f1afdb8 BEFORE run, N=1024 -> 8 passers -> 3 BH survivors INERT ENQUEUED (no bind; "
     "composition 338); BF1 suite 713/0 after conftest isolation fix (9ee30b6); rubric 93.0 campaign / 88.5 standalone "
     "disclosed",
     ["docs/bridge/v53_checkpoints/v53_2_BE_research.md",
      "docs/bridge/v53_checkpoints/v53_2_BF_tests_obs.md",
      "data/preregistration/trackbe1_cells_v53_2.json"], "e291564"),
    ("v53_2_BG_predemo_gate_blocked",
     "PRE-DEMO GATE (R165) verdict BLOCKED: BG0 FAIL (first-confirm ABSENT, ETA~2026-12-30 K-002), BG6 FAIL (no demo "
     "fills), BG1-BG5+BG7-BG12 PASS w/ owner-gated items disclosed; blockers verbatim; PATH TO READY documented; "
     "rc=7 LOCKED; no demo without owner word",
     ["docs/bridge/v53_checkpoints/v53_2_BG_predemo_gate.md",
      "docs/bridge/v53_checkpoints/v53_2_FINAL.md"], "edc5715"),
]

mirror = read_entries(MIRROR)
print("mirror entries:", len(mirror), "last seq:", mirror[-1]["seq"])
assert mirror[-1]["seq"] == 110, mirror[-1]["seq"]
for action, note, refs, commit in ENTRIES:
    rec = append(MIRROR, action, note, refs, commit)
    print("appended seq", rec["seq"], action, "->", rec["sha"][:16])
print("MIRROR verify:", json.dumps(verify(MIRROR)))
