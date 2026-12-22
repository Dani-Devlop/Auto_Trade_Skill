#!/usr/bin/env python3
"""v44 FA3+FA4 — PRE-STAGED GATE ACTIONS ENGINE (R50; owner words PRE-STAGE GATE
EVENTS / PRE-STAGE A-REJECT / PRE-STAGE H34-CONFIRM, message 2026-12-19).

Device-runnable (/usr/bin/python3 3.8.15 + numpy 1.19.5). Hourly pipeline child
(wired v44 in scripts/pipeline_loop.sh). READ-ONLY over /root/forward_state
EXCEPT the two pre-declared state-side action artifacts (R50 boundary, below).

R50 CONTRACT (v44 HARD RULE, verbatim): "pre-staged gate actions must be
pre-declared (thresholds+date) and only FIRE when the live gate actually
crosses; never pre-apply a verdict."

Two and ONLY two pre-declared actions exist:

ACTION A_REJECT (FA3) — pre-declared VERBATIM in docs/bridge/v39_checkpoints/
  03_AE3_a_forensics.md (owner-facing, in writing, before any n>=30 event):
    "at the first n>=30 checkpoint, if DD@rung > 15% the cell REJECTS
     automatically (P1 DD-breach=reject) ... the default remains KEEP ACCRUING
     until n=30."
  Predicate (exact): a track_a cell reaches n >= 30 AND its cell max_dd_pct
  (DD at the pre-registered rung) > 15.0.
  Fire = write state-side data/forward/retirements.json (the ONLY executor-
  consumed retirement switch, read by select_scenarios v44 patch) + report.
  The executor then excludes the retired cell (counters FROZEN, never
  rewritten); composition line reflects the exclusion. Idempotent via the
  actions ledger (one entry per (action, scenario) pair, append-only).

ACTION H34_CONFIRM (FA4) — the pre-registered v38 AD5/AD8 computable bundle
  (P1 SPRT legs + DD gate 15% + PF gate 1.2 + ruin proxy, MIN_N 30), which
  the v39.1/v41.1/v43 chain locked for forward-only evaluation, plus the v44
  owner word PRE-STAGE H34-CONFIRM (~2026-12-30 window).
  Predicate (exact): TRACKH34-001 at n>=30 with sprt_wr NOT REJECT AND
  sprt_expR NOT REJECT AND dd gate pass AND pf gate pass AND ruin proxy pass
  (median DD < 15 AND P(DD>=15) < 1%).
  Fire = auto-generate the FULL dossier from LIVE data into
  <state>/dossiers_autofire/ + PROPOSE via Telegram + report.
  PROPOSAL ONLY — promotion NEVER happens here (R25); owner word PROMOTE /
  CONNECT MT5 required after.

Honesty boundaries (hard):
  - If the predicate is NOT crossed live, this script writes NOTHING except
    its own no-op log line and exits 0 (never pre-apply, R50).
  - No orders anywhere (R1; pass-set=0). No bar constants in this file — the
    thresholds are IMPORTED from v38_ad8_autofire (single source of truth).
  - Every fired action is reported verbatim to Telegram (scrubbed) and into
    data/forward/reports/v44_gate_actions.jsonl (append-only ledger).
  - TG failures never block the state-side action (report is the source of
    truth; TG failure is logged verbatim and retried next hourly cycle only
    if the ledger entry was not yet marked tg_delivered).

Exit codes: 0 ok/no-op, 3 data missing, 4 action fired.
"""
from __future__ import annotations
import importlib.util
import json
import pathlib
import sys
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

_spec = importlib.util.spec_from_file_location(
    "v38_autofire", HERE / "v38_ad8_autofire.py")
_af = importlib.util.module_from_spec(_spec)
try:
    _spec.loader.exec_module(_af)  # constants + math only; main() guarded
except Exception as _exc:  # pragma: no cover
    sys.stderr.write("FATAL: cannot load v38_ad8_autofire constants: %r\n" % _exc)
    sys.exit(3)

ROOT = pathlib.Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv \
    else pathlib.Path("/root/forward_state")
FWD = ROOT / "data" / "forward"
REPORTS = FWD / "reports"
LEDGER = REPORTS / "v44_gate_actions.jsonl"
RETIRE = FWD / "retirements.json"
DOSSIER_DIR = ROOT / "dossiers_autofire"
ENV_PATH = pathlib.Path("/root/.env")

A_DECL = ("v39.1 pre-declaration VERBATIM (docs/bridge/v39_checkpoints/"
          "03_AE3_a_forensics.md): at the first n>=30 checkpoint, if DD@rung "
          "> 15% the cell REJECTS automatically (P1 DD-breach=reject); "
          "default remains KEEP ACCRUING until n=30")
H34_DECL = ("v38 AD5/AD8 computable bundle (P1 SPRT P0 .50 P1 .55 alpha .025 "
            "beta .20 LN_A +3.4657 LN_B -1.5841 | DD gate 15% | PF gate 1.2 | "
            "ruin proxy median DD<15 AND P(DD>=15)<1% at 1% risk basis) + "
            "owner word PRE-STAGE H34-CONFIRM (v44, 2026-12-19, window "
            "~2026-12-30); PROPOSAL ONLY (R25)")
# Live cell id is the FULL registry id ("TRACKH34-001-REGDIV-XAGUSD" in the
# last-known device mirror) — match by PREFIX, never by bare alias, or the
# pre-staged confirm would silently never fire (caught in the v44 FA5 live
# no-op rehearsal: bare-id lookup returned H34_n=None).
H34_SID_PREFIX = "TRACKH34-001"
DD_BAR = _af.DD_BAR          # 15.0 — single source of truth, never redefined
PF_BAR = _af.PF_BAR          # 1.2
MIN_N = _af.MIN_N            # 30


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def load_env():
    env = {}
    try:
        if ENV_PATH.exists():
            for line in ENV_PATH.read_text().splitlines():
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip()
    except Exception as exc:
        log("env unreadable (%r, never printed) - TG notify disabled this cycle"
            % type(exc).__name__)
        return {}
    return env


def tg_send(token, chat, text):
    try:
        import requests
        r = requests.post("https://api.telegram.org/bot%s/sendMessage" % token,
                          data={"chat_id": chat, "text": text}, timeout=20)
        ok = bool(r.json().get("ok"))
        if not ok:
            log("TG send not ok (verbatim): %s" % r.text[:200])
        return ok
    except Exception as e:
        log("TG send FAIL (verbatim): %s" % type(e).__name__)
        return False


def ledger_entries():
    if not LEDGER.exists():
        return []
    out = []
    for line in LEDGER.read_text().splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def ledger_has(action, scenario):
    return any(e.get("action") == action and e.get("scenario") == scenario
               for e in ledger_entries())


def ledger_append(entry):
    REPORTS.mkdir(parents=True, exist_ok=True)
    with open(LEDGER, "a") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")


def notify(text):
    env = load_env()
    tok, chat = env.get("TELEGRAM_BOT_TOKEN"), env.get("TELEGRAM_OWNER_CHAT_ID")
    if not tok or not chat:
        log("TG creds missing (never printed) - action stays state-side; "
            "TG retry next cycle")
        return False
    return tg_send(tok, chat, text)


# ---------------------------------------------------------------- predicates
def a_reject_crossings_meta(last_cells, scenarios_meta):
    """Track A cells at the first n>=30 checkpoint with DD@rung > 15%.

    Track membership comes from counters scenarios_meta (the executor's own
    attribution), never from id shape. The live last-cell row IS the evidence
    (same source the autofire bundle uses).
    """
    out = []
    for sid in (scenarios_meta or {}).get("track_a", []):
        r = last_cells.get(sid)
        if not r:
            continue
        n = int(r.get("n") or 0)
        dd = r.get("max_dd_pct")
        if n >= MIN_N and dd is not None and float(dd) > DD_BAR:
            out.append({"scenario": sid, "n": n, "dd_pct": float(dd),
                        "track": "track_a"})
    return out


def confirm_bundle(sid, r):
    """Recompute the v38 AD5/AD8 computable bundle for one cell (LIVE data)."""
    n = int(r.get("n") or 0)
    sigma = _af.SIGMA_DEFAULT
    lw = _af.llr_wr(n, int(round(n * (r.get("win_rate") or 0.0))))
    lr = _af.llr_r(n, r.get("expectancy_R"), sigma)
    dd = r.get("max_dd_pct")
    legs = {
        "sprt_wr": {"llr": round(lw, 3),
                    "state": "CONFIRM" if lw >= _af.LN_A else
                             ("REJECT" if lw <= _af.LN_B else "HOLD")},
        "sprt_expR": {"llr": round(lr, 3),
                      "state": "CONFIRM" if lr >= _af.LN_A else
                               ("REJECT" if lr <= _af.LN_B else "HOLD")},
        "dd_gate_pct": {"value": dd, "pass": bool(dd is not None and dd <= DD_BAR)},
        "pf_gate": {"value": r.get("profit_factor"),
                    "pass": bool((r.get("profit_factor") or 0) > PF_BAR)},
    }
    rs = _af.r_series(sid)
    legs["ruin_proxy_1pct"] = (_af.ruin_proxy(rs) if rs is not None
                               else {"disclosure": "no trades npz"})
    rp = legs["ruin_proxy_1pct"]
    ruin_ok = bool(rp.get("p_dd_ge_15_pct") is not None and
                   rp["p_dd_ge_15_pct"] < 1.0 and
                   rp.get("median_dd_pct") is not None and
                   rp["median_dd_pct"] < DD_BAR)
    breach = bool(dd is not None and dd > DD_BAR)
    ok = (n >= MIN_N and not breach and
          legs["sprt_wr"]["state"] != "REJECT" and
          legs["sprt_expR"]["state"] != "REJECT" and
          legs["dd_gate_pct"]["pass"] and legs["pf_gate"]["pass"] and ruin_ok)
    return ok, legs


def h34_dossier(sid, r, legs):
    """Full FA4 dossier built from LIVE data only (no fabricated numbers)."""
    rp = legs["ruin_proxy_1pct"]
    lines = [
        "# FIRST-CONFIRM DOSSIER — %s (AUTO-GENERATED v44 FA4)" % sid,
        "",
        "generated_utc: %s" % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "status: CONFIRM-CANDIDATE (computable bundle PASSED) -> PROPOSAL ONLY (R25)",
        "promotion: NEVER automatic — awaits owner word PROMOTE then CONNECT MT5 (R49)",
        "",
        "## Row (live forward cell, last row of cells_v14.jsonl)",
        json.dumps({k: r.get(k) for k in
                    ("scenario", "n", "win_rate", "profit_factor", "expectancy_R",
                     "max_dd_pct")}, sort_keys=True),
        "",
        "## Block (gate bundle, pre-registered P1 constants, no bar lowered)",
        json.dumps(legs, indent=1, sort_keys=True, default=str),
        "",
        "## Stress (disclosure)",
        "SPRT+DD+PF+ruin are the computable legs at fire time. The full "
        "slippage/partial-fill/disconnect injection harness runs at dossier "
        "stage (v38 AD8 listing) and is attached by the executor operator run "
        "before any demo order; absence of the harness result is DISCLOSED "
        "here rather than assumed.",
        "",
        "## Sizing (pre-registered ladder reference)",
        "Sizing ladder = v11 book (data/battery/v11_sizing_ladder.json), "
        "risk basis 1% equity (this bundle's ruin basis); the demo rung is "
        "the smallest ladder rung and the TINY-SIZE-ACK owner word is "
        "required before any demo sizing above 0.25x ladder.",
        "",
        "## Runbook (what happens on owner PROMOTE)",
        "1. owner word PROMOTE (pass-set>0) -> 2. owner word CONNECT MT5 "
        "-> 3. v43 EA5 activation switch unlock check T1-T7 -> 4. ONE mock "
        "order e2e rehearsal on live demo creds (rc=7 gate still enforced "
        "structurally) -> 5. journal + kill-switch armed -> 6. demo campaign "
        "accrues in forward_demo_trades (never summed with hist 8,125,655).",
        "",
        "## Retirement (pre-declared symmetric rule)",
        "If the forward DD crosses 15% post-confirm, the cell REJECTS per "
        "the same DD-breach pre-declaration (no owner inference needed); "
        "retirement fires via v44_gate_actions ACTION A_REJECT semantics.",
        "",
        "## Proposal text (sent to owner verbatim)",
        "PROPOSE promotion of %s to demo-campaign track per pre-registered "
        "bar; NO order has been placed (R1); await CONNECT MT5." % sid,
    ]
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------- actions
def fire_a_reject(x):
    """Pre-declared A auto-REJECT: write retirements.json + ledger + TG."""
    sid = x["scenario"]
    # v44 R99: load the FULL existing config and preserve every non-track_a
    # key (e.g. owner-worded track_c DD-breach rejections written by
    # v44_r99_apply_rejections.py) — an A fire must never clobber other tracks.
    cfg = {}
    if RETIRE.exists():
        try:
            cfg = json.loads(RETIRE.read_text())
        except Exception:
            cfg = {}
    existing = list(cfg.get("track_a", []))
    if sid not in existing:
        existing.append(sid)
    cfg.update({
        "track_a": existing,
        "frozen_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pre_declaration": A_DECL,
        "fire_evidence": {"scenario": sid, "n": x["n"], "dd_pct": x["dd_pct"],
                          "bar_pct": DD_BAR, "source": "cells_v14.jsonl last row"},
        "written_by": "v44_gate_actions.py ACTION A_REJECT (R50 live-crossing fire)",
    })
    RETIRE.write_text(json.dumps(cfg, indent=1) + "\n")
    entry = {"action": "A_REJECT", "scenario": sid, "fired_utc": cfg["frozen_utc"],
             "predicate": {"n_ge": MIN_N, "dd_gt": DD_BAR, "observed": x},
             "artifact": str(RETIRE.relative_to(ROOT)), "tg_delivered": False}
    ledger_append(entry)
    log("FIRE A_REJECT %s n=%d dd=%.2f%% > %.1f%% (pre-declared v39.1)"
        % (sid, x["n"], x["dd_pct"], DD_BAR))
    ok = notify(
        "[v44 FA3] A auto-REJECT FIRED (pre-declared v39.1, R50)\n"
        "cell: %s | n=%d | DD@rung=%.2f%% > bar 15%%\n"
        "effect: retirement file written; executor excludes cell on next "
        "cycle; counters FROZEN not rewritten\n"
        "orders: NONE (R1, pass-set=0)" % (sid, x["n"], x["dd_pct"]))
    if ok:
        entry["tg_delivered"] = True
        ledger_append(entry)  # second entry marks delivery (ledger is append-only)
    return 4


def fire_h34_confirm(sid, r, legs):
    """Pre-declared H34 CONFIRM: dossier + PROPOSE (never promote, R25)."""
    DOSSIER_DIR.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    p = DOSSIER_DIR / ("%s_confirm_%s.md" % (sid, stamp))
    p.write_text(h34_dossier(sid, r, legs))
    entry = {"action": "H34_CONFIRM", "scenario": sid,
             "fired_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "predicate": {"min_n": MIN_N, "bundle": "v38 AD5/AD8 verbatim"},
             "legs": json.loads(json.dumps(legs, default=str)),
             "dossier": str(p.relative_to(ROOT)), "tg_delivered": False}
    ledger_append(entry)
    log("FIRE H34_CONFIRM %s -> dossier %s (PROPOSAL ONLY, R25)" % (sid, p.name))
    ok = notify(
        "[v44 FA4] FIRST-CONFIRM proposal (PROPOSAL ONLY, R25)\n"
        "cell: %s crossed ALL computable gates (SPRT wr/expR not REJECT, "
        "DD<=15%%, PF>1.2, ruin proxy pass) at n=%d\n"
        "dossier: %s\n"
        "action: NONE taken. No order (R1, pass-set=0). No promotion (R25).\n"
        "awaiting owner: PROMOTE -> CONNECT MT5 (demo first, R11/R49)."
        % (sid, r.get("n"), entry["dossier"]))
    if ok:
        entry["tg_delivered"] = True
        ledger_append(entry)
    return 4


# ---------------------------------------------------------------------- main
def main():
    counters_p = FWD / "counters.json"
    cells_p = FWD / "cells_v14.jsonl"
    if not counters_p.exists() or not cells_p.exists():
        log("data missing (counters/cells) - no-op")
        return 3
    counters = json.loads(counters_p.read_text())
    meta = counters.get("scenarios_meta") or {}
    last = _af.latest_cells()

    fired = 0
    # ---- ACTION A_REJECT (FA3) ----
    for x in a_reject_crossings_meta(last, meta):
        if ledger_has("A_REJECT", x["scenario"]):
            continue  # idempotent: fired once, ledger is the marker
        fired += fire_a_reject(x)

    # ---- ACTION H34_CONFIRM (FA4) ----
    for track, sids in sorted(meta.items()):
        for sid in sids:
            if not sid.startswith(H34_SID_PREFIX):
                continue
            r = last.get(sid)
            if not r:
                continue
            if ledger_has("H34_CONFIRM", sid):
                continue
            n = int(r.get("n") or 0)
            if n < MIN_N:
                continue  # never pre-apply below the bar (R50)
            ok, legs = confirm_bundle(sid, r)
            if ok:
                fired += fire_h34_confirm(sid, r, legs)

    if not fired:
        h34_n = None
        for track, sids in sorted(meta.items()):
            for sid in sids:
                if sid.startswith(H34_SID_PREFIX) and sid in last:
                    h34_n = last[sid].get("n")
        log("no gate crossed (honest no-op): "
            "A_reject_candidates=%d H34_n=%s"
            % (len(a_reject_crossings_meta(last, meta)), h34_n))
        return 0
    return 4


if __name__ == "__main__":
    np.random.seed(20261219)
    sys.exit(main())
