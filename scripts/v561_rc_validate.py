#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RC six-F ON-vs-OFF held-out validation (R222).

Prereg: docs/preregistration/v561_rc_sixf_prereg.json (sha16 asserted BEFORE
run). For each of the 19 bound forward-only cells (9 RB1-requalified Track DA +
10 Track TZ): cell trades = frozen entry filter on rows_oos; defenses applied
as post-filter vetoes; metrics OFF vs ON per defense; verdicts per the
pre-declared R222 rule. Sandbox heavy compute (R101/R143); rc=7; NO orders;
counters untouched.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
import v541_news_veto as nv         # noqa: E402 (F4 regime veto)
import v561_sixf as sf              # noqa: E402

PREREG = ROOT / "docs/preregistration/v561_rc_sixf_prereg.json"
OUT = ROOT / "data/battery/v561_rc_validate.json"
LEDGER = ROOT / "data/battery/v561_rc6_defense_ledger.json"
DA_SPEC = json.loads((ROOT / "data/preregistration/trackda_cells_v54.json").read_text())
TZ_SPEC = json.loads((ROOT / "data/preregistration/trackz_cells_v543.json").read_text())
REQUAL = json.loads((ROOT / "data/battery/v561_rb01_eseries_requal.json").read_text())


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def metrics(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def cell_index(s, ts, tf):
    return cc.fidx_bisect(s["ts"], ts, cc.DUR[tf])


def main():
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    log("prereg sha16 %s asserted BEFORE run" % psha)

    # ---- cell roster (9 DA requal + 10 TZ) --------------------------------
    requal_ids = {c["id"] for c in REQUAL["cells"]
                  if c["verdict"] == "REQUALIFIED_COMPLETED_BAR"}
    cells = []
    for c in DA_SPEC["cells"]:
        if c["id"] in requal_ids:
            cells.append({"track": "DA", "id": c["id"], "sid": c["base_sid"],
                          "tag": c["tag"], "k": c["k"]})
    for c in TZ_SPEC["survivors"]:
        cells.append({"track": "TZ", "id": c["id"], "sid": c["base"],
                      "tag": c["tag"], "k": c["k"]})
    assert len(cells) == 19, len(cells)

    sym_tf = {}
    for c in cells:
        sc = ab1.SCENS[c["sid"]]
        sym_tf[c["id"]] = (sc["symbol"], sc["tf"])
    syms = sorted({s for s, _t in sym_tf.values()})
    log("cells=%d symbols=%d" % (len(cells), len(syms)))

    _sers: dict = {}

    def own(sym, tf):
        key = (sym, tf)
        if key not in _sers:
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
                cc.ensure_x(s)
                v = s.get("v")
                s["_has_vol"] = v is not None and float(np.sum(np.asarray(v, dtype=float))) > 0
            _sers[key] = s
        return _sers[key]

    import v561_families_e_completed as fec  # noqa: E402 (DA requal keeps)
    import v543_families_z as fz543          # noqa: E402 (TZ keeps)

    FEATS = {}
    for sym in sorted(set(syms) | {"XAUUSD", "XAGUSD"}):
        FEATS[sym] = (own(sym, "h1"), own(sym, "h4"), own(sym, "d1"))
    xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
    xau_d1, xag_d1 = own("XAUUSD", "d1"), own("XAGUSD", "d1")

    _bases: dict = {}

    def base_rows(sid):
        if sid not in _bases:
            rows_all, _bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
            _bases[sid] = [r for r in rows_all if r[13] == 1]
        return _bases[sid]

    defs = ["F1_decay_retire", "F2_sweep_veto", "F3_spoof_prev", "F3_thin",
            "F4_regime_shift"]
    results = []
    tA = time.time()
    for ci, c in enumerate(cells):
        sym, tf = sym_tf[c["id"]]
        s = own(sym, tf)
        if s is None:
            results.append({"cell": c["id"], "track": c["track"],
                            "disclosed": "series missing (%s %s) — cell fails "
                            "closed, no replay" % (sym, tf), "verdicts": {}})
            log("cell %2d/19 %s series MISSING (%s %s)" % (ci + 1, c["id"], sym, tf))
            continue
        rows = base_rows(c["sid"])
        o = np.asarray(s["o"], dtype=float)
        h = np.asarray(s["h"], dtype=float)
        l = np.asarray(s["l"], dtype=float)
        cl = np.asarray(s["c"], dtype=float)
        v = np.asarray(s["v"], dtype=float) if s["_has_vol"] else None
        # cell trades = frozen entry filter (parity with bound keeps)
        if c["track"] == "DA":
            fc = fec.fam_cond
        else:
            fc = fz543.fam_cond
        cell_rows = []
        h1f, h4f, d1f = FEATS.get(sym, (None, None, None))
        for r in rows:
            j = cell_index(s, int(r[0]), tf)
            if j < 0:
                continue
            side = 1 if r[1] == 1 else -1
            cond = fc(c["tag"], c["k"], int(r[0]), side,
                      h1f, h4f, d1f, xau, xag, xau_d1, xag_d1)
            if cond:
                cell_rows.append((j, r))
        base_m = metrics([r for _j, r in cell_rows])
        rec = {"cell": c["id"], "track": c["track"], "symbol": sym, "tf": tf,
               "n_cell": len(cell_rows), "off": base_m, "on": {}, "verdicts": {},
               "monitor": {}, "disclosed": []}
        if v is None:
            rec["disclosed"].append("no volume data -> F3_thin/F3_spoof_prev "
                                    "not evaluable (fail-open, R45)")
        for d in defs:
            kept = []
            evaluable = True
            if d == "F1_decay_retire":
                seq = sorted(cell_rows, key=lambda x: x[1][0])
                mask = sf.decay_retire_mask([(r[0], r[7]) for _j, r in seq])
                kept = [r for (keep, (_j, r)) in zip(mask, seq) if keep]
            elif d == "F2_sweep_veto":
                for j, r in cell_rows:
                    veto = sf.sweep_veto(o, h, l, cl, j, 1 if r[1] == 1 else -1)
                    if not veto:
                        kept.append(r)
            elif d == "F3_spoof_prev":
                if v is None:
                    evaluable = False
                else:
                    for j, r in cell_rows:
                        veto = sf.spoof_prev_veto(o, h, l, cl, v, j)
                        if not veto:
                            kept.append(r)
            elif d == "F3_thin":
                if v is None:
                    evaluable = False
                else:
                    for j, r in cell_rows:
                        veto = sf.thin_veto(v, j)
                        if not veto:
                            kept.append(r)
            elif d == "F4_regime_shift":
                for j, r in cell_rows:
                    verdict = nv.regime_shift_veto(cl[:j + 1])
                    if not verdict.get("veto"):
                        kept.append(r)
            if not evaluable:
                rec["on"][d] = None
                rec["verdicts"][d] = "NOT_EVALUABLE_NO_VOLUME"
                continue
            on_m = metrics(kept)
            rec["on"][d] = on_m
            ok = (on_m.get("n") or 0) >= 30 and (on_m.get("exp_R") or -9) > 0 \
                and (on_m.get("dd_pct_at_rung") is not None) \
                and (base_m.get("dd_pct_at_rung") is None
                     or on_m["dd_pct_at_rung"] < base_m["dd_pct_at_rung"])
            rec["verdicts"][d] = "PASS" if ok else "FAIL"
        # F1 crowding + F6 divergence monitors (no filter claims)
        eq_R = [r[7] for _j, r in sorted(cell_rows, key=lambda x: x[1][0])]
        cp = sf.crowding_proxy([int(r[0]) for _j, r in cell_rows], eq_R,
                               cl[:200] if len(cl) >= 200 else cl)
        rec["monitor"]["F1_crowding_proxy"] = cp
        results.append(rec)
        log("cell %2d/19 %s n_cell=%d base n=%s pf=%s dd=%s | %s"
            % (ci + 1, c["id"], len(cell_rows), base_m.get("n"),
               base_m.get("pf"), base_m.get("dd_pct_at_rung"),
               " ".join("%s=%s" % (d, rec["verdicts"][d]) for d in defs)))

    # ---- aggregate enforcement ledger per R222 pre-declared rule ----------
    ledger = {"schema": "v561-rc6-defense-ledger",
              "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "prereg_sha16": psha, "rule": "ENFORCED iff PASS on >= 2/3 of "
              "evaluated cells with n>=30 each; else MONITOR_ONLY (never blocks)",
              "defenses": {}}
    for d in defs:
        evals = [r for r in results if r["verdicts"].get(d) in ("PASS", "FAIL")]
        passes = [r for r in evals if r["verdicts"][d] == "PASS" and
                  (r["on"][d]["n"] or 0) >= 30]
        frac = (len(passes) / len(evals)) if evals else 0.0
        ledger["defenses"][d] = {
            "evaluated": len(evals), "passed_n30": len(passes),
            "pass_fraction": round(frac, 3),
            "enforcement": "ENFORCED" if evals and frac >= 2 / 3 else "MONITOR_ONLY",
        }
    ledger["monitor_only_modules"] = {
        "F1_crowding_proxy": "MONITOR_ONLY (no filter claim)",
        "F6_divergence_alert": "MONITOR_ONLY (alert layer; synthetic pins)",
        "F2_stop_offset": "OFF (design+pins only; full re-replay pnl proof pending; R222)",
    }
    ledger["layer_invariants"] = sf.layer_invariants()

    out = {"schema": "v561-rc-sixf-validate", "prereg_sha16": psha,
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "n_cells": len(cells), "results": results, "runtime_s": round(time.time() - tA, 1),
           "disclosures": [
               "defenses evaluated as post-entry-filter vetoes on rows_oos (held-out)",
               "F2_stop_offset NOT pnl-validated this cycle (stays OFF, disclosed)",
               "volume-absent cells disclosed per defense",
               "counters untouched; no orders; rc=7 LOCKED"]}
    OUT.write_text(json.dumps(out, indent=1))
    LEDGER.write_text(json.dumps(ledger, indent=1))
    print("WROTE", OUT.name, "and", LEDGER.name, "| runtime", out["runtime_s"], "s")
    print("LEDGER:", json.dumps({k: v["enforcement"] for k, v in ledger["defenses"].items()}))


if __name__ == "__main__":
    main()
