#!/usr/bin/env python3
"""2H-v13 REPLAY-PAPER runner (M7 fallback mode).

Runs the PRE-REGISTERED Track A cells + Track C research universe through the
UNCHANGED v10 engine on the most recent real published broker-grade data
(histdata M1 -> derived TFs). Everything here is labeled REPLAY-PAPER:
- NEVER counted toward the >=10,000 forward demo trades (counters untouched);
- NEVER populates forward evidence or pass logic (AD-017);
- overlapping selection-period data is disclosed (this batch doubles as the
  engine-semantics verification: Track A pool must reproduce the v11 artifact
  exactly when run on the same published data at the same rung).

Batch 1 window: 2024-2025 (most recent published histdata years; 2026 not yet
published by histdata — documented). Forward counters stay 0 until a real demo
feed exists (owner Windows VPS per M7).
"""
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np  # noqa: E402
import v10_battery as vb  # noqa: E402

RUNG_FRAC = 0.0010          # Track A pre-registered rung (0.10% per trade)
DEMO_EQUITY = 3000.0        # v13 CONFIG demo deposit (USD)
LABEL = "REPLAY-PAPER"

TRACK_A_IDS = {"V10-017850", "V10-017900", "V10-017853"}
TRACK_C_FAMS = [
    "squeeze_break__p1__mm__long",
    "vol_breakout_lowvol__p0__R3__long",
    "sr_test_hold__p1__be1r_t__long",
    "profile_extreme_fade__p1__be1r_t__long",
    "round_number_fade__p0__be1r_t__long",
]
V11_ARTIFACT = {"n": 1361, "wr": 0.576, "pf": 1.9216}


def load_cost_engine() -> vb.CostEngine:
    ce = vb.CostEngine()
    vb.FUND_P90.clear()
    for sym, d in ce.funding.items():
        rates = d[1]
        vb.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    f = json.loads(vb.FUND.read_text())
    ce.funding = {}
    for sym, d in f.get("symbols", {}).items():
        ce.funding[sym] = ([r["t"] for r in d["series"]],
                           [r["r"] for r in d["series"]])
    return ce


def pool_rows(cells: list[dict]) -> np.ndarray | None:
    rows = []
    for c in cells:
        tf_name = c.get("trades_file")
        if not tf_name:
            continue
        p = vb.TRADES / tf_name
        if not p.exists():
            continue
        A = np.load(p)["trades"]
        rows.append(A)
    if not rows:
        return None
    A = np.vstack(rows)
    order = np.argsort(A[:, 0], kind="stable")
    return A[order]


def pool_metrics(A: np.ndarray, pool_cells: list[dict] | None = None) -> dict:
    pnl = A[:, 7]
    n = len(pnl)
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.empty(n + 1)
    eq[0] = DEMO_EQUITY
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + RUNG_FRAC * pnl[i])  # 0.10% rung sizing only;
    # trade set itself is the evidence-faithful set (LEV_CAP skip at 1% basis)
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    src = pool_cells if pool_cells is not None else CELLS_META
    syms = len({c["symbol"] for c in src if c.get("n")})
    regs = len({("mid", "trend", "range")[int(r)] for r in A[:, 12]})
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4) if n else 0.0,
            "dd_pct_at_rung_3k": round(dd, 2), "symbols": syms, "regimes": regs,
            "final_equity_3k": round(float(eq[-1]), 2)}


CELLS_META: list[dict] = []


def main() -> int:
    global CELLS_META
    t0 = time.time()
    print(f"[{LABEL}] 2H-v13 batch start; rung={RUNG_FRAC:.4f} (user cap 0.01); "
          "forward counters UNTOUCHED", flush=True)
    # TRADE-SET FIDELITY (AD-016 semantics, disclosed in the pre-registration):
    # the engine keeps RISK=0.01 for the LEV_CAP trade-selection basis so the
    # trade set is IDENTICAL to the v10/v11 evidence pool (the v11 sizing
    # ladder asserted n/WR/PF invariance across rungs — the rung changes
    # position sizing/equity walk only, never the trade universe).
    # The 0.10% rung is applied in pool_metrics() via the equity walk below.
    prereg = json.loads((ROOT / "data" / "preregistration" / "prereg_v13.json").read_text())

    scens = []
    for s in vb.load_registry():
        if s["id"] in TRACK_A_IDS:
            scens.append(s)
        elif s.get("family_id") in TRACK_C_FAMS and s.get("symbol") in ("XAUUSD", "XAGUSD", "CHFJPY"):
            scens.append(s)
    print(f"scenarios selected: {len(scens)} "
          f"(Track A {len(TRACK_A_IDS)} + Track C universe on local symbols)", flush=True)

    cost_eng = load_cost_engine()
    out_cells = ROOT / "data" / "battery" / "v13_replay_cells.jsonl"
    done: set = set()
    if out_cells.exists():
        for line in out_cells.read_text().splitlines():
            try:
                done.add(json.loads(line)["scenario"])
            except Exception:
                pass
    stats = {"done": 0, "errors": 0, "total": len(scens)}
    vb.run_scenarios(scens, cost_eng, out_cells, done, {}, stats, save_npz=True)
    print(f"engine pass: done={stats['done']} errors={stats['errors']} "
          f"({time.time() - t0:.1f}s)", flush=True)

    cells = [json.loads(l) for l in out_cells.read_text().splitlines()
             if l.strip() and json.loads(l).get("n")]
    CELLS_META = cells

    # ---- Track A pool + semantics verification vs v11 artifact -------------
    ta = [c for c in cells if c["scenario"] in TRACK_A_IDS]
    ta_A = pool_rows(ta)
    ta_rep = pool_metrics(ta_A, ta) if ta_A is not None else {"n": 0}
    ta_rep["artifact_v11"] = V11_ARTIFACT
    ta_rep["semantics_match"] = (ta_rep.get("n") == V11_ARTIFACT["n"]
                                 and abs(ta_rep.get("wr", 9) - V11_ARTIFACT["wr"]) < 5e-4
                                 and abs(ta_rep.get("pf", 9) - V11_ARTIFACT["pf"]) < 5e-4)
    ta_rep["cells"] = [{k: c.get(k) for k in ("scenario", "symbol", "tf", "session",
                                              "n", "win_rate", "profit_factor",
                                              "max_dd_pct")} for c in ta]

    # ---- Track C pools ------------------------------------------------------
    tc = {}
    for fam in TRACK_C_FAMS:
        cs = [c for c in cells if c["family_id"] == fam]
        if not cs:
            tc[fam] = {"n": 0, "note": "no cells on local symbols this batch"}
            continue
        A = pool_rows(cs)
        tc[fam] = pool_metrics(A, cs) if A is not None else {"n": 0}

    report = {
        "phase": "2H-v13",
        "mode": LABEL,
        "label_rules": [
            "never counted toward >=10,000 forward demo trades",
            "never populates forward evidence or pass logic (AD-017)",
            "forward_and_replay_never_summed",
        ],
        "window": "2024-2025 histdata published years (selection-overlap DISCLOSED; "
                  "batch doubles as engine-semantics verification)",
        "rung_frac": RUNG_FRAC,
        "demo_equity_usd": DEMO_EQUITY,
        "engine": "v10_battery UNCHANGED (RISK overridden to rung); primitives p2b_primitives UNCHANGED",
        "cost_model": "v10 ASSUMED-TYPICAL (cost_model_broker.json NOT available without M6)",
        "forward_demo_trades": 0,
        "replay_paper_trades": sum(c["n"] for c in cells),
        "track_a": ta_rep,
        "track_c": tc,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_s": round(time.time() - t0, 1),
    }
    out_rep = ROOT / "data" / "battery" / "v13_replay_paper_report.json"
    out_rep.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"track_a": ta_rep, "track_c": {k: v.get("n") for k, v in tc.items()},
                      "semantics_match": ta_rep["semantics_match"]}, indent=1))
    print(f"[{LABEL}] report -> {out_rep.relative_to(ROOT)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
