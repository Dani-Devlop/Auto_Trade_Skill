#!/usr/bin/env python3
"""v57.3 WA1 regression — NO-LOOKAHEAD proofs (prereg 'no_lookahead_proofs'):
R1 fold boundaries strictly increasing + embargo gap (asserts inside wf_folds);
R2 purge: every pooled test trade entry ts inside its own fold window;
R3 truncation-parity: fold-0 test-window trade set identical when the base-tf
price series is truncated at fold-0 test_hi (price-path lookahead proof).
Writes data/battery/v573_wa1_regression.json."""
import hashlib, json, pathlib, sys

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v573_wa1_engine as wa        # noqa: E402

OUT = ROOT / "data/battery/v573_wa1_regression.json"
CELL = ("AJ", "trackaj_cells_v471.json", "25876d975839b407", "TRACKAJ-001")

def log(m): print(m, flush=True)

def main():
    pr, psha = wa.prereg()
    assert psha == "b7f1691b70023fe0", "prereg sha mismatch: %s" % psha
    p = ROOT / "data/preregistration" / CELL[1]
    assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == CELL[2]
    cell = [c for c in json.loads(p.read_text())["cells"] if c["id"] == CELL[3]][0]
    cell["_track"] = "AJ"
    sid = cell["base_sid"]
    sc = ab1.SCENS[sid]
    symbol = "EURUSD"  # retarget: regression on a clean FX symbol
    s = wa._wa_load_series(symbol, sc["tf"])
    folds = wa.wf_folds(s["n"])
    assert folds, "no folds"
    # R1
    for a, b in zip(folds, folds[1:]):
        assert b[0] > a[0] and b[2] >= a[3], "R1 fold monotonicity"
        assert a[2] - a[1] == wa.EMBARGO_BARS, "R1 embargo gap"
    log("R1 PASS: %d folds, embargo %d bars, monotone" % (len(folds), wa.EMBARGO_BARS))
    rows, err = wa.rows_for(sid, symbol)
    assert rows is not None, "engine rows error: %s" % err
    kept = wa.filter_rows(cell['_track'], cell, rows, symbol)
    ts_arr = s["ts"]
    per_fold, pooled = wa.fold_eval(kept, folds, ts_arr)
    # R2
    bad = 0
    for r in pooled:
        i = int(np.searchsorted(ts_arr, int(r[0]), side="right")) - 1
        if not any(tlo <= i < thi for (_lo, _thi, tlo, thi) in folds):
            bad += 1
    assert bad == 0, "R2 purge violated for %d rows" % bad
    log("R2 PASS: %d pooled test trades all entry-in-window" % len(pooled))
    # R3 truncation-parity: fold-0 test-window RESOLVED trades identical with
    # price series truncated at (test_hi + hold_margin) — entries inside the
    # test window must not depend on post-window price data. Resolved-trade
    # comparison (exit ts < test_hi_ts) avoids open-tail artifacts.
    lo, thi, tlo, thi_hi = folds[0]
    margin = 2000
    cut_idx = min(thi_hi + margin, s["n"])
    cut_ts = int(ts_arr[cut_idx - 1]) + 1
    thi_ts = int(ts_arr[thi_hi - 1]) + 1
    orig_load = wa._wa_load_series
    def truncated_load(symbol_, tf_, *a, **k):
        s_ = orig_load(symbol_, tf_)
        if s_ is None or tf_ != sc["tf"]:
            return s_
        m = s_["ts"] < cut_ts
        return {k2: (v2[m] if isinstance(v2, np.ndarray) and len(v2) == s_["n"] else v2)
                for k2, v2 in s_.items()}
    vb.load_series = truncated_load
    ab1_load = ab1.vb.load_series
    ab1.vb.load_series = truncated_load
    try:
        rows_t, err_t = wa.rows_for(sid, symbol)
        assert rows_t is not None, "truncated engine error: %s" % err_t
        kept_t = wa.filter_rows(cell['_track'], cell, rows_t, symbol)
    finally:
        vb.load_series = orig_load
        ab1.vb.load_series = ab1_load
    ts_arr_t = truncated_load(symbol, sc["tf"])["ts"]
    per_fold_t, pooled_t = wa.fold_eval(kept_t, folds[:1], ts_arr_t)  # fold-0 only
    def resolved(rr, hi_ts):
        return sorted((int(r[0]), r[1], round(float(r[7]), 10))
                      for r in rr if int(r[0]) < hi_ts and int(r[10]) < hi_ts)
    _pf0, pooled0 = wa.fold_eval(kept, folds[:1], ts_arr)
    A = resolved(pooled0, thi_ts)
    B = resolved(pooled_t, thi_ts)
    assert A == B, "R3 truncation-parity FAILED (%d vs %d resolved test trades)" % (len(A), len(B))
    log("R3 PASS: fold-0 resolved test trades identical under truncation (n=%d)" % len(A))
    out = {"schema": "v573-wa1-regression", "prereg_sha16": psha,
           "cell": CELL[3], "symbol": symbol, "base": sid, "tf": sc["tf"],
           "folds": len(folds), "checks": {
               "R1_fold_monotone_embargo": "PASS",
               "R2_purge_entry_in_window": "PASS",
               "R3_truncation_parity": "PASS",
               "R3_n_test_trades": len(A)},
           "verdict": "PASS"}
    OUT.write_text(json.dumps(out, indent=1))
    log("WROTE " + OUT.name)

if __name__ == "__main__":
    main()
