"""PHASE 3Y (v51.1) YF STAGING PINS (INERT; R55/R25/lesson-26): spec sha16s,
mechanical ids, shared-module predicates, prereg sha16, composition UNCHANGED
299 (INERT staging adds NO executor cells), executor-absence pins, honest
zeros (YF3/YF4/YF5/YF8), meta-label determinism, RVOL drift disclosure."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _sha16(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()[:16]


def test_as_spec_frozen_inert():
    p = ROOT / "data/preregistration/trackas_cells_v51.json"
    assert _sha16(p) == "c8939121535e2e80"
    spec = json.loads(p.read_text())
    assert spec["n_survivors"] == 18 and len(spec["cells"]) == 18
    assert [c["id"] for c in spec["cells"]] == ["TRACKAS-%03d" % i for i in range(1, 19)]
    assert spec["prereg_sha16"] == "8f46abb730d4d64c"
    import v51_families_q as ffq
    for c in spec["cells"]:
        assert c["tag"] in ffq.TAGS and c["k"] in ffq.TAG2KS[c["tag"]]


def test_at_spec_frozen_inert_with_drift_disclosure():
    p = ROOT / "data/preregistration/trackat_cells_v51.json"
    assert _sha16(p) == "e9ce7255136a4c21"
    spec = json.loads(p.read_text())
    assert spec["n_survivors"] == 2 and len(spec["cells"]) == 2
    assert "COMPUTABILITY ZERO" in spec["drift_disclosure"]
    import v51_regime_rvol as rv
    import v10_battery as vb
    s = vb.load_series("XAGUSD", "h1")
    s["_ind"] = vb.indicators(s)
    st, fr = rv.vol_state(s, int(s["ts"][600]))
    assert st in ("vol_lo", "vol_mid", "vol_hi") and fr in ("fresh", "stale")


def test_au_spec_frozen_deterministic_weights():
    p = ROOT / "data/preregistration/trackau_cells_v51.json"
    assert _sha16(p) == "2ecb5b40d776eafe"
    spec = json.loads(p.read_text())
    assert len(spec["weights_w6_plus_bias"]) == 7
    assert spec["cells"][0]["threshold"] == 0.5
    assert spec["gate"] == "PASS" and spec["auc_cv"] >= 0.60
    assert sum(1 for a in spec["folds_auc"] if a >= 0.55) >= 3


def test_executor_inert_absence_pins():
    # SUPERSEDED v52.1 ZB0-ZB2 (owner words BIND AS/AT/AU; R158): the v51.1
    # INERT absence pin is replaced by the authorized-bind pin — fail-closed
    # spec loads + lesson-26 observed bind instant (audit seq 108/109).
    src = (ROOT / "scripts/v14_executor.py").read_text()
    for needle in ('hexdigest()[:16] == "c8939121535e2e80"',
                   'hexdigest()[:16] == "e9ce7255136a4c21"',
                   'hexdigest()[:16] == "2ecb5b40d776eafe"',
                   'TRACK_AS_FORWARD_START_UTC = "2026-12-24T11:05:24Z"',
                   'TRACK_AT_FORWARD_START_UTC = "2026-12-24T11:05:24Z"',
                   'TRACK_AU_FORWARD_START_UTC = "2026-12-24T11:05:24Z"'):
        assert needle in src, "BIND pin missing: %s" % needle
    import v14_executor as ex
    scens, meta = ex.select_scenarios({})
    assert len(scens) == 398  # MOVED 394->398 owner word BIND PASSERS v57.3 WA5 (Track VWA 4 = 4 BH-FDR walk-forward survivors of prereg sha16 b7f1691b70023fe0 / run v573_wa_run.json 5460 combos bar_tests 14,380,660; NO-LOOKAHEAD regression R1/R2/R3 PASS; composition 398 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; R158 accrual-ONLY; forward gates R142/R145 UNCHANGED) # MOVED 358->378 owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS (R167 bind immediately; Track DB 20 round-5 survivors; pins 2026-12-24T18:44:19Z verbatim executor.log '378 scenarios' db_bound=UNBOUND then pinned db_bound=2026-12-24T18:44:19Z verified; R158 accrual-ONLY; R167 target 37/50 honest) # MOVED 338->358 owner word BIND ALL SURVIVORS v54.1 ZC2 (BE1 3 + DA 17; pins 2026-12-24T17:50:21Z verbatim executor.log '358 scenarios' be1/da_bound=UNBOUND then pinned be1/da_bound=2026-12-24T17:50:21Z verified 17:56:58Z; R158/R167 accrual-ONLY; R167 target >=50 survivors NOT MET: 17 honest disclosed) # MOVED 320->338 owner word BIND CS v53 AA0 (CS 18; first post-patch cycle 2026-12-24T14:01:14Z verbatim executor.log '338 scenarios' cs_bound=UNBOUND then pinned cs_bound=2026-12-24T14:01:14Z verified 14:03:23Z; audit seq 111; R162 accrual-ONLY; R159 21 staging tests 0 fail) MOVED 299->320 owner words BIND AS/AT/AU v52.1 (AS 18 + AT 2 + AU 1; pins 2026-12-24T11:05:24Z verbatim executor.log '320 scenarios'; audit seq 108/109; R158 accrual-ONLY; AP HELD)  # composition 299 verbatim (staging INERT) # MOVED 379->381 owner words RE-QUALIFY + BIND 10 (v56.1 RB1/RB3: Track DA 17->9 — 8 cells VOIDED by the I-54.6 completed-bar re-qualification, R221 retire/freeze verbatim; Track TZ 10 forward-only staged v54.3 TE1 mined completed-bar; composition 381 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation PENDING) # MOVED 381->394 owner word ALL BINDS v55 AB1 (Track TY 13 — the v56.1 RE1 Y-series BH-FDR survivors staged tracky_cells_v561.json sha16 27a1f82b7db491b0 forward-only, mined POST-I-54.6-fix completed-bar; composition 394 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation in progress v55 AA pipeline start)


def test_yf_honest_zeros_verbatim():
    run = json.loads((ROOT / "data/battery/v51_yf_research_runs.json").read_text())
    assert run["sections"]["yf3"]["survivors"] == []
    assert run["sections"]["yf4"]["survivors"] == []
    assert run["sections"]["yf5"]["survivors"] == []
    yf8 = run["sections"]["yf8"]
    assert yf8["pass"] is False and yf8["gates"]["n"] > 0  # honest verdict on real rows
