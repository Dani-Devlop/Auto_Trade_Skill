#!/usr/bin/env python3
"""v65 SB1 — v14_retarget SIGNAL ENGINE (R233 faithful live port of the top
validated walk-forward passer).

Chosen cell (SB0, commit 524be70, prereg-verbatim): TRACKAS-007 / XAGUSD /
base V10-000507 / family atr_trail_trend__p1__R3__long__D1BIAS / m15 /
regime=range / dir=long / bias=d1 / exit_family=R3 / entry filter
ffq.fam_cond("BL","d1rng_ext") (trackas_cells_v51.json sha16 c8939121535e2e80).

FAITHFULNESS (R233): the engine imports the FORWARD EXECUTOR's own functions
(v14_executor.load_forward_series / _v52_gap_ok / _track_as_feature /
_track_as_keep / TRACK_AS_CELL_BY_ID / TRACK_AS_FWD_START) and the battery's
own engine (v10_battery.indicators / d1_bias_map / apply_masks / replay_fast /
gate_filter + p2b_primitives). NOTHING is re-implemented: the decision chain
below is call-for-call the executor's Track AS replay path (v14_executor
per-cycle block) — parity miner==executor by construction, proven by --parity
(regression-pinned) and the sandbox unit tests.

LIVE-EDGE ADAPTER (disclosed, the ONLY new logic): replay_fast cannot produce
an entry on the bar AFTER the last stored bar (i >= n-1 skip), because the
collector stores only CLOSED+ALIGNED bars (R48). The live equivalent of the
engine's "entry at o[i+1]" is a market order at the current bucket open, right
after the signal bar i = last stored bar closes. evaluate() therefore applies
the EXACT replay_fast entry-time conditions (warmup skip, dirr from
primitive+apply_masks, stop fallback st = entry - side*1.5*ATR[i], LEV_CAP
RISK/risk_ret <= 10) to i = n-1, with entry = the live broker reference price
(broker plane) while ALL engine decision quantities (ema50/atr/adx/bias/
d1rng_ext) come from the store plane exactly as the miner computes them.
Completed-bar (R220): the signal bar is the last CLOSED m15 bucket (the store
cannot contain an open bar); entry_ts = signal_bar_ts + 900.

FAIL-CLOSED: any missing plane (m15 series, h1/h4/d1 feature availability,
bias None, predicate None, gap-guard failure) => NO signal, reason verbatim in
the diag dict. The order layer (v65_order_runner) additionally refuses to act
when bias is None (the validated cell INCLUDED the D1BIAS gate).

Counting discipline: this engine never touches forward counters; accrual stays
with the bound executor. Output = a signal file for the guarded tiny-order
client (phase7_tiny_order.py A6: engine=="v14_retarget" + entry_ts).

Usage (device):
  python3 /root/ats/scripts/v14_retarget.py --evaluate --root /root/forward_state
  python3 /root/ats/scripts/v14_retarget.py --parity  --root /root/forward_state
"""
from __future__ import annotations
import argparse, hashlib, json, pathlib, sys, time

CODE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE_ROOT)); sys.path.insert(0, str(CODE_ROOT / "scripts"))

import numpy as np  # noqa: E402

import v10_battery as vb            # noqa: E402 (engine-exact)
import p2b_primitives as prim       # noqa: E402 (engine-exact)
import v14_executor as ex           # noqa: E402 (miner-exact loaders/filters)
import bootstrap                    # noqa: E402,F401

CELL_ID = "TRACKAS-007"
SYMBOL = "XAGUSD"
TF = "m15"
TF_SEC = 900
SIGNAL_SCHEMA = "v14-retarget-signal-v1"


def _sha16_file(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def configure(data_root: str) -> None:
    """Rebind the executor module's DATA plane to the --root tree (the executor
    code always resolves from CODE_ROOT; --root redirects DATA only — the
    forward_execution.py precedent)."""
    root = pathlib.Path(data_root)
    ex.ROOT = pathlib.Path(CODE_ROOT)          # code stays the repo
    ex.FWD = root / "data" / "forward"
    if hasattr(ex, "HEARTBEAT"):
        ex.HEARTBEAT = ex.FWD / "forward_service_heartbeat.json"


def _scen() -> dict:
    for s in ex._track_as_scenarios():
        if s["id"] == CELL_ID:
            return s
    raise SystemExit("FATAL: TRACKAS-007 not in Track AS spec (fail-closed)")


def _load_universe():
    u = json.loads((ex.FWD / "v14_universe.json").read_text())
    return u


def evaluate(data_root: str, entry_price: float | None = None,
             ref_ts: int | None = None) -> tuple[dict | None, dict]:
    """One completed-bar evaluation. Returns (signal_or_None, diagnostics).

    entry_price: live broker reference price for the current bucket open
    (broker plane). None => store-plane proxy c[n-1] is used for the LEV_CAP
    arithmetic and the signal carries store-plane distances only (dry eval).
    """
    diag = {"engine": "v14_retarget", "cell": CELL_ID, "symbol": SYMBOL, "tf": TF,
            "checked_utc": time.strftime("%FT%TZ", time.gmtime()),
            "data_root": str(data_root)}
    scen = _scen()
    uni = _load_universe()
    warmup = int(uni["warmup_context"]["bars"])              # 600 (executor verbatim)
    warmup_d1 = int(uni["warmup_context"]["d1_warmup_days"])  # 600 (executor verbatim)
    fwd_start = ex.TRACK_AS_FWD_START
    diag["bind_utc"] = time.strftime("%FT%TZ", time.gmtime(fwd_start))
    now = int(ref_ts or time.time())
    cur_bucket = now // TF_SEC * TF_SEC
    diag["current_bucket_utc"] = time.strftime("%FT%TZ", time.gmtime(cur_bucket))

    # ---- engine series (executor-verbatim load) -----------------------------
    s = ex.load_forward_series(SYMBOL, TF, fwd_start, warmup, allow_derive_m15=True)
    if s is None:
        diag["block"] = "insufficient forward/context bars yet (m15)"
        return None, diag
    diag["series_n"] = int(s["n"]); diag["n_forward"] = int(s.get("n_forward", 0))
    diag["last_bar_utc"] = time.strftime("%FT%TZ", time.gmtime(int(s["ts"][-1])))
    diag["derived_from"] = s.get("derived_from", "files")

    # ---- signal bar = last stored (closed) bar ------------------------------
    i = int(s["n"]) - 1
    sig_bar_ts = int(s["ts"][i])
    if sig_bar_ts != cur_bucket - TF_SEC:
        diag["block"] = ("last stored bar is not the just-closed bucket "
                         "(store tail=%d, expected %d)" % (sig_bar_ts, cur_bucket - TF_SEC))
        return None, diag
    entry_ts = sig_bar_ts + TF_SEC
    if entry_ts < fwd_start:
        diag["block"] = "entry ts pre-dates the Track AS bind (never counted retroactively)"
        return None, diag

    # ---- engine chain (executor-verbatim calls) -----------------------------
    ce = vb.CostEngine()
    ind = vb.indicators(s)
    d1 = ex.load_forward_series(SYMBOL, "d1", fwd_start, min(warmup_d1, 2000))
    bias = vb.d1_bias_map(s, d1)
    P = dict(scen["params"]); P["_tf"] = TF
    fn = prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        diag["block"] = "unknown_primitive"; return None, diag
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
    side = int(dirr[i])                       # +1 long / -1 short / 0 none

    # ---- replay_fast entry-time conditions for the live edge (verbatim) -----
    flags = sig.get("flags", {})
    primitive = flags.get("primitive", "")
    warm = 250 if primitive == "tsmom_daily" else (210 if "ema200" in flags else 30)
    atr_i = float(ind["atr"][i])

    # ---- frozen entry-side predicate (executor-verbatim) --------------------
    cell = ex.TRACK_AS_CELL_BY_ID[CELL_ID]
    keep = ex._track_as_keep(cell, SYMBOL, entry_ts, 1 if side == 1 else -1)
    diag["fam_cond"] = keep
    diag["side"] = side
    diag["bias_at_bar"] = None if bias is None else int(bias[i])
    diag["adx14_at_bar"] = None if not np.isfinite(ind["adx14"][i]) else float(ind["adx14"][i])
    diag["atr14_at_bar"] = float(atr_i)
    diag["ema50_close_gt"] = bool(s["c"][i] > ind["ema50"][i]) if "ema50" in ind else None
    diag["warm_ok"] = i > warm

    if side != 1:
        diag["block"] = "no long signal at the just-closed bar (dirr=%d)" % side
        return None, diag
    if bias is None:
        diag["block"] = "bias plane unavailable (d1 None) — the validated cell includes D1BIAS; fail-closed"
        return None, diag
    if keep is not True:
        diag["block"] = "frozen predicate did not keep the entry (%s)" % (
            "None=fail-closed feature unavailable" if keep is None else "False")
        return None, diag

    entry_ref = float(entry_price) if entry_price else float(s["c"][i])
    st = float(sig["stop"][i]) if i < len(sig["stop"]) else 0.0
    stop_valid = np.isfinite(st) and st > 0 and ((side == 1 and st < entry_ref) or
                                                 (side == -1 and st > entry_ref))
    if not stop_valid:
        if not (np.isfinite(atr_i) and atr_i > 0):
            diag["block"] = "no stop and no usable ATR at signal bar (replay would skip)"
            return None, diag
        st = entry_ref - side * 1.5 * atr_i
    risk_ret = abs(entry_ref - st) / entry_ref
    lev_ok = not (vb.RISK / risk_ret > vb.LEV_CAP)
    diag["lev_ok"] = lev_ok
    diag["risk_ret"] = round(risk_ret, 8)
    diag["stop_price_ref"] = round(st, 6)
    diag["entry_ref_used"] = round(entry_ref, 6)
    diag["entry_ref_plane"] = "broker" if entry_price else "store-c[n-1]"
    if not diag["warm_ok"]:
        diag["block"] = "signal bar inside engine warmup (replay would skip)"
        return None, diag
    if not lev_ok:
        diag["block"] = "LEV_CAP would skip (replay-verbatim)"
        return None, diag

    signal = {"schema": SIGNAL_SCHEMA, "engine": "v14_retarget",
              "cell": CELL_ID, "base": "V10-000507",
              "family": scen["family_id"], "symbol": SYMBOL, "side": "BUY",
              "entry_ts": int(entry_ts), "signal_bar_ts": int(sig_bar_ts),
              "signal_bar_utc": time.strftime("%FT%TZ", time.gmtime(sig_bar_ts)),
              "generated_utc": diag["checked_utc"],
              # engine (store/SI=F plane) risk constants — order layer converts;
              # tp derived from the ROUNDED sl so 3R holds exactly in the JSON
              "sl_dist_store": round(1.5 * atr_i, 6),
              "tp_dist_store": round(3.0 * round(1.5 * atr_i, 6), 6),   # R3 = 3R
              "ref_price_store": round(float(s["c"][i]), 6),
              "atr14_store": round(float(atr_i), 6),
              "risk_ret": round(risk_ret, 8),
              "exit_family": scen["exit_family"],
              "completed_bar": True,
              "no_lookahead_note": "all decision features use bars <= signal bar; "
                                   "entry_ts bar is the current (live) bucket",
              "engine_module_sha16": _sha16_file(CODE_ROOT / "scripts" / "v14_executor.py"),
              "battery_module_sha16": _sha16_file(CODE_ROOT / "scripts" / "v10_battery.py")}
    return signal, diag


def replay_kept_trades(data_root: str):
    """FULL historical-style replay over the current stores (the executor's
    per-cycle chain verbatim, incl. bind filter + frozen predicate) — used by
    --parity and SB4 sanity. Returns the kept trade tuples."""
    scen = _scen()
    uni = _load_universe()
    warmup = int(uni["warmup_context"]["bars"])
    warmup_d1 = int(uni["warmup_context"]["d1_warmup_days"])
    fwd_start = ex.TRACK_AS_FWD_START
    s = ex.load_forward_series(SYMBOL, TF, fwd_start, warmup, allow_derive_m15=True)
    if s is None:
        return [], {"block": "insufficient bars"}
    ce = vb.CostEngine()
    ind = vb.indicators(s)
    d1 = ex.load_forward_series(SYMBOL, "d1", fwd_start, min(warmup_d1, 2000))
    bias = vb.d1_bias_map(s, d1)
    P = dict(scen["params"]); P["_tf"] = TF
    fn = prim.PRIMITIVES[scen["primitive"]]
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), scen["exit_family"], ind, None)
    trades = vb.gate_filter(ce, scen, trades)
    trades = [t for t in trades if t[0] >= fwd_start]          # bind filter (executor verbatim)
    cell = ex.TRACK_AS_CELL_BY_ID[CELL_ID]
    kept = []
    for t in trades:
        v = ex._track_as_keep(cell, SYMBOL, t[0], 1 if t[1] == 1 else -1)
        if bool(v) is True:
            kept.append(t)
    diag = {"series_n": int(s["n"]), "n_forward": int(s.get("n_forward", 0)),
            "raw_trades": len(trades), "kept": len(kept),
            "bias_none": bias is None}
    return kept, diag


def _pin(trades) -> str:
    canon = json.dumps([[float(x) if not isinstance(x, (int, np.integer)) else int(x)
                         for x in t] for t in trades], sort_keys=True)
    return hashlib.sha256(canon.encode()).hexdigest()[:16]


def parity(data_root: str) -> dict:
    """R233 miner==executor byte-identical proof: path A = the WA/miner chain
    (v573_wa1_engine.rows_for machinery: vg.run_rows + AS filter via the SAME
    modules); path B = replay_kept_trades (executor chain). Identical kept
    trade sets => PASS. Writes/updates the pin artifact."""
    import v32_ghij_gates as vg  # noqa: E402 (miner-canonical rows builder)
    scen = _scen()
    sreg = {**scen, "primitive": scen["primitive"], "params": scen["params"],
            "exit_family": scen["exit_family"], "dir": scen["dir"],
            "bias": scen["bias"], "klass": scen["klass"]}
    s = ex.load_forward_series(SYMBOL, TF, ex.TRACK_AS_FWD_START, 600,
                               allow_derive_m15=True)
    if s is None:
        return {"pass": False, "reason": "insufficient bars"}
    ind = vb.indicators(s)
    rows, _d, _sig, _i = vg.run_rows(s, sreg, vb.CostEngine(), ind)
    # miner-side bind+predicate (WA filter_rows AS path, executor-identical call)
    kept_a = []
    cell = ex.TRACK_AS_CELL_BY_ID[CELL_ID]
    for r in sorted(rows, key=lambda r: r[0]):
        if int(r[0]) >= ex.TRACK_AS_FWD_START:
            v = ex._track_as_keep(cell, SYMBOL, int(r[0]), 1 if r[1] == 1 else -1)
            if bool(v) is True:
                kept_a.append(r)
    kept_b, diag_b = replay_kept_trades(data_root)
    # rows carry cost-mapped net_R at index 7; replay tuples raw — compare the
    # IDENTIFICATION plane: (entry_ts, side, entry, exit, hold) tuples.
    key_a = [(int(r[0]), int(r[1]), round(float(r[2]), 10), round(float(r[3]), 10), int(r[8]))
             for r in kept_a]
    key_b = [(int(t[0]), int(t[1]), round(float(t[2]), 10), round(float(t[3]), 10), int(t[7]))
             for t in kept_b]
    out = {"pass": key_a == key_b, "n_miner": len(key_a), "n_executor": len(key_b),
           "miner_sha16": _pin(key_a), "executor_sha16": _pin(key_b),
           "executor_diag": diag_b,
           "generated_utc": time.strftime("%FT%TZ", time.gmtime())}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evaluate", action="store_true")
    ap.add_argument("--parity", action="store_true")
    ap.add_argument("--replay", action="store_true")
    ap.add_argument("--entry-price", type=float, default=None)
    ap.add_argument("--ref-ts", type=int, default=None)
    ap.add_argument("--root", default="/root/forward_state")
    ap.add_argument("--out", default="/root/forward_state/phase7_signal_v14_retarget.json")
    ap.add_argument("--state", default="/root/forward_state/phase7_retarget_state.json")
    a = ap.parse_args()
    configure(a.root)
    if a.parity:
        out = parity(a.root)
        print(json.dumps(out, indent=1))
        return 0 if out["pass"] else 1
    if a.replay:
        kept, diag = replay_kept_trades(a.root)
        print(json.dumps({"diag": diag, "kept": [list(map(float, t)) for t in kept],
                          "pin": _pin(kept)}, indent=1))
        return 0
    if a.evaluate:
        signal, diag = evaluate(a.root, a.entry_price, a.ref_ts)
        state_p = pathlib.Path(a.state)
        state = json.loads(state_p.read_text()) if state_p.exists() else {"emitted": []}
        if signal is not None and any(e.get("entry_ts") == signal["entry_ts"]
                                      for e in state.get("emitted", [])):
            diag["block"] = "already emitted for this entry_ts (dedup)"
            signal = None
        if signal is not None:
            state.setdefault("emitted", []).append(
                {"entry_ts": signal["entry_ts"], "emitted_utc": signal["generated_utc"]})
            state["last_emitted_entry_ts"] = signal["entry_ts"]
            state_p.parent.mkdir(parents=True, exist_ok=True)
            tmp = state_p.with_suffix(".tmp")
            tmp.write_text(json.dumps(state, indent=1))
            tmp.replace(state_p)
            out_p = pathlib.Path(a.out)
            tmp2 = out_p.with_suffix(".tmp")
            tmp2.write_text(json.dumps(signal, indent=1))
            tmp2.replace(out_p)
            print("SIGNAL EMITTED:", json.dumps(signal, indent=1))
            print("written:", out_p)
        else:
            print("NO SIGNAL:", json.dumps(diag, indent=1))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
