#!/usr/bin/env python3
"""v37 AC5 — PAPER-TRADING HARNESS: high-fidelity tick replay through
mt5_bridge_v1.py (PAPER backend).

Fidelity disclosure (verbatim, no fabrication): the device holds NO true tick
archive. Highest available fidelity = m15 bars (Yahoo GC=F via collector
stores). Ticks are SYNTHESIZED per m15 bar (4 ticks: O/H/L/C, conservative
intrabar order: up bar O->L->H->C, down bar O->H->L->C). m30 strategy bars are
derived from the same m15 stream with the engine's 1800s left-closed rule
(v27.1 Track E semantics) — the deployed TRACKM-001 cell TF.

Strategy under replay: Track M base = registry V10-002209 (breakout_pullback,
XAUUSD m30, long, range regime ADX<20) — engine-exact primitive + masks, entry
at next m30 bar open (first tick of that bar), SL = level - 0.8*ATR (engine),
exits engine be1r_t (BE at +1R MFE, 24-bar time stop) evaluated on the m30
stream, engine cost model applied per trade.

Demonstrations logged: heartbeat cadence, ORDER_REQUEST, FILL_CONFIRM,
IDEMPOTENT_DEDUPE (deliberate duplicate), SPREAD_SHOCK abort (deliberate shock
quote), LOSS_PAUSE arithmetic, R19 graceful shutdown marker.
Bounded: hard wall-clock budget (R19), ~6 days of market time compressed.
"""
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, "/root/ats/scripts")
sys.path.insert(0, "/root")
sys.path.insert(0, "/root/v37_bridge")
import v10_battery as vb           # noqa: E402
import v14_executor as ve          # noqa: E402
import p2b_primitives as prim      # noqa: E402
from mt5_bridge_v1 import MT5BridgeV1, load_spread_history   # noqa: E402

FWD = pathlib.Path("/root/forward_state/data/forward")
OUT_LOG = FWD / "reports" / "paper_trade_log_v37.txt"
OUT_SUM = pathlib.Path("/root/v37_data/ac5_paper_summary.json")
ATS = pathlib.Path("/root/ats")
ve.FWD = FWD
ve.ROOT = pathlib.Path("/root/forward_state")

RISK = 0.01
EQUITY = 3000.0
WALL_BUDGET_S = 100.0
HB_EVERY = 25           # m30 bars per heartbeat


def main():
    t0wall = time.time()
    prereg = json.loads((ATS / "data" / "preregistration" / "prereg_v14.json").read_text())
    fwd_start = int(prereg["forward_start_epoch_s"])
    warmup = int(json.loads((FWD / "v14_universe.json").read_text())["warmup_context"]["bars"])
    s15 = ve.load_forward_series("XAUUSD", "m15", fwd_start, warmup)
    assert s15 is not None, "no m15 stores"
    sym = "XAUUSD"
    spread_hist, spread_src = load_spread_history(sym, fallback_rt=0.27)
    bridge = MT5BridgeV1(sym, OUT_LOG, spread_history=spread_hist, pip=0.01,
                         max_quote_age_s=1e9, paper=True)
    bridge.log("PAPER_LOOP_START fidelity=synthesized_ticks_from_m15 (verbatim disclosure) spread_src=%s" % spread_src)

    # ---- stateful m30 derivation + engine-exact strategy -------------------
    o30, h30, l30, c30, ts30 = [], [], [], [], []
    cur = {"bucket": None, "o": None, "h": None, "l": None, "c": None, "v": 0.0}
    pending_entry = None     # dict(side, sl, risk_ret, sig_bar_ts, k)
    stats_holder = {"signals_seen": 0, "suppressed_signals": 0}
    open_trade = None        # dict(cid, side, entry, risk_ret, be_done, entry_k, sig_bar_ts, k, lots)
    closed, aborted, dedupes, shocks = [], 0, 0, 0
    m30_bars = 0
    TICKS_PER_BAR = 4
    dedupe_done = False
    demo_done = {"d1": False, "d2": False}

    def flush_m30(bkt):
        nonlocal m30_bars
        ts30.append(bkt)
        o30.append(cur["o"]); h30.append(cur["h"]); l30.append(cur["l"]); c30.append(cur["c"])
        cur["bucket"] = None
        m30_bars += 1

    def engine_bar_close(k):
        """Called after each completed m30 bar (index k). Runs the engine signal
        + mask on the prefix, arms entries for the next bar, manages open trade
        exits per be1r_t (BE at +1R MFE, 24-bar time stop, SL)."""
        nonlocal pending_entry, open_trade
        n = k + 1
        sa = {"ts": np.array(ts30), "o": np.array(o30), "h": np.array(h30),
              "l": np.array(l30), "c": np.array(c30), "v": np.ones(n), "n": n,
              "symbol": sym, "tf": "m30"}
        if n < 40:
            return
        ind = vb.indicators(sa)
        P = {"n_break": 20, "retest_bars": 12, "_tf": "m30"}
        sig = prim.PRIMITIVES["breakout_pullback"](sa["o"], sa["h"], sa["l"], sa["c"],
                                                   sa["v"], sa["ts"], P, ind)
        scen = {"id": "TRACKM-001-RNG2-XAUUSD", "symbol": sym, "tf": "m30", "dir": "long",
                "bias": None, "session": "all", "regime": "range", "intel_gate": "none"}
        dirr = vb.apply_masks(sa, scen, sig, ind, None, None)
        if dirr[k] != 0:
            stats_holder["signals_seen"] += 1
        # exits first (be1r_t on the completed bar k)
        if open_trade is not None:
            ot = open_trade
            j = ot["entry_k"] + 1
            mfe = sa["h"][k] - ot["entry"] if ot["side"] == 1 else (ot["entry"] - sa["l"][k])
            if (not ot["be_done"]) and mfe >= ot["risk_ret"] * ot["entry"]:
                ot["st"] = ot["entry"]
                ot["be_done"] = True
            ex, kind = None, None
            hit_sl = (sa["l"][k] <= ot["st"]) if ot["side"] == 1 else (sa["h"][k] >= ot["st"])
            if hit_sl:
                ex, kind = ot["st"], "sl"
            elif k - j >= 24:
                ex, kind = sa["c"][k], "time_stop"
            if ex is not None:
                gross = ot["side"] * (ex - ot["entry"]) / ot["entry"]
                cost = CE.trade_cost_frac(sym, ot["entry"], int(sa["ts"][j]), int(sa["ts"][k]), 1.0)
                net_r = (gross - cost) / ot["risk_ret"]
                bridge.report_fill_result(ot["cid"], net_r)
                closed.append({"cid": ot["cid"], "net_r": round(net_r, 4), "kind": kind,
                               "ts_out": int(sa["ts"][k]), "hold_bars": k - j})
                open_trade = None
        # entries: engine fills at o[i+1] -> arm for next bar's first tick
        sig_idx = np.nonzero(dirr)[0]
        if sig_idx.size and sig_idx[-1] == k and not (open_trade is None and pending_entry is None):
            stats_holder["suppressed_signals"] += 1
        if sig_idx.size and sig_idx[-1] == k and open_trade is None and pending_entry is None:
            st = sig["stop"][k]
            if not (np.isfinite(st) and st > 0 and st < sa["c"][k]):
                a = ind["atr"][k]
                if not (np.isfinite(a) and a > 0):
                    return
                st = sa["c"][k] - 1.5 * a
            risk_ret = (sa["c"][k] - st) / sa["c"][k]
            if risk_ret <= 1e-9 or RISK / risk_ret > 10.0:
                return
            pending_entry = {"side": int(dirr[k]), "sl": float(st), "risk_ret": float(risk_ret),
                             "sig_bar_ts": int(sa["ts"][k]), "k": len(closed) + aborted}

    # cost engine (executor preamble)
    vb.COT = ve.merged_cot_file()
    vb.TRADES = FWD / "trades"
    global CE
    CE = vb.CostEngine()

    # ---- tick loop ---------------------------------------------------------
    sim_ts = {"t": int(s15["ts"][0])}
    hb_marker = {"b": -1}
    bridge.sim_clock = lambda: sim_ts["t"]
    n = s15["n"]
    for i in range(1, n):
        if time.time() - t0wall > WALL_BUDGET_S:
            bridge.log("WALL_BUDGET_REACHED s=%d (R19 bounded stop)" % int(time.time() - t0wall))
            break
        bt, bo, bh, bl, bc = (int(s15["ts"][i]), s15["o"][i], s15["h"][i], s15["l"][i], s15["c"][i])
        # close previous m30 bucket if crossed
        if cur["bucket"] is not None and (bt // 1800) != cur["bucket"]:
            flush_m30(cur["bucket"] * 1800)
            engine_bar_close(len(ts30) - 1)
        path = [bo, bl, bh, bc] if bc >= bo else [bo, bh, bl, bc]
        for ti, px in enumerate(path):
            ts_t = bt + ti * (900 // TICKS_PER_BAR)
            sim_ts["t"] = ts_t
            spread = float(np.median(spread_hist)) if spread_hist else 0.27
            if i == n // 2 and ti == 0:
                spread = 0.60          # deliberate SPREAD_SHOCK demonstration (2x baseline)
            bridge.set_quote(ts_t, px - spread / 2.0, px + spread / 2.0)
            # bucket bookkeeping
            b = ts_t // 1800 * 1800
            if cur["bucket"] is None:
                cur.update({"bucket": b, "o": px, "h": px, "l": px, "c": px, "v": 0.0})
            else:
                cur["h"] = max(cur["h"], px); cur["l"] = min(cur["l"], px); cur["c"] = px
                cur["v"] += 0.0
            # m30 bar open tick: fill pending engine entry at THIS price (o[i+1])
            if pending_entry is not None and b > pending_entry["sig_bar_ts"]:
                pe = pending_entry
                pending_entry = None
                lots = round(RISK * EQUITY / (pe["risk_ret"] * 100.0), 2)
                status, rec = bridge.place_order(pe["side"], lots, sl=pe["sl"],
                                                 ref_price=px, ts_in=pe["sig_bar_ts"],
                                                 k=pe["k"])
                if status == "FILLED":
                    open_trade = {"cid": rec["client_order_id"], "side": pe["side"],
                                  "entry": rec["fill"]["price"], "risk_ret": pe["risk_ret"],
                                  "st": pe["sl"], "be_done": False,
                                  "entry_k": len(ts30) - 1,
                                  "sig_bar_ts": pe["sig_bar_ts"], "k": pe["k"],
                                  "lots": lots}
                elif status == "ABORT_SPREAD_SHOCK":
                    shocks += 1
                else:
                    aborted += 1
            # IDEMPOTENCY demonstration: resend the SAME client_order_id once
            if (not dedupe_done) and open_trade is not None and i == n // 2 + 3:
                dedupe_done = True
                ot = open_trade
                lots2 = round(RISK * EQUITY / (ot["risk_ret"] * 100.0), 2)
                st2, _ = bridge.place_order(ot["side"], lots2, sl=ot["st"],
                                            ref_price=px, ts_in=ot["sig_bar_ts"],
                                            k=ot["k"])
                if st2 == "FILLED":
                    bridge.log("IDEMPOTENCY_FAILURE duplicate cid re-filled (must never happen)")
                    aborted += 1
                else:
                    dedupes += 1
        if cur["bucket"] is not None and m30_bars > 0 and m30_bars % HB_EVERY == 0 and hb_marker["b"] != m30_bars:
            hb_marker["b"] = m30_bars
            bridge.heartbeat()
        if m30_bars == 200 and not demo_done["d1"]:
            demo_done["d1"] = True
            ts_d = int(ts30[-1])
            seq0 = bridge.ledger_seq
            st3, _ = bridge.place_order(+1, 0.01, sl=0.0, ref_price=px, ts_in=ts_d, k=900001)
            st4, _ = bridge.place_order(+1, 0.01, sl=0.0, ref_price=px, ts_in=ts_d, k=900001)
            # success criterion: dedupe returns the ORIGINAL result and does NOT
            # append a second ledger entry (ledger_seq unchanged after the resend)
            if bridge.ledger_seq == seq0 + 1 and st4 == st3:
                dedupes += 1
                bridge.log("IDEMPOTENCY_DEMO_OK cid k=900001 status=%s ledger_seq unchanged (%d)" % (st3, bridge.ledger_seq))
            else:
                bridge.log("IDEMPOTENCY_FAILURE ledger_seq %d->%d st3=%s st4=%s" %
                           (seq0, bridge.ledger_seq, st3, st4))
                aborted += 1
        if m30_bars == 220 and not demo_done["d2"]:
            demo_done["d2"] = True
            bridge.set_quote(sim_ts["t"], px - 0.30, px + 0.30)   # spread 0.60 > 2x baseline
            st5, _ = bridge.place_order(+1, 0.01, sl=0.0, ref_price=px, ts_in=int(ts30[-1]), k=900002)
            if st5 == "ABORT_SPREAD_SHOCK":
                shocks += 1
            else:
                bridge.log("SPREAD_SHOCK_NOT_TRIGGERED status=%s baseline=%s" % (st5, bridge.spread_baseline()))

    # final bar
    if cur["bucket"] is not None:
        flush_m30(cur["bucket"] * 1800)
        engine_bar_close(len(ts30) - 1)
    bridge.heartbeat(note="final")
    bridge.log("PAPER_LOOP_SUMMARY m30_bars=%d closed=%d aborted=%d dedupes=%d shock_aborts=%d wall_s=%.1f" %
               (m30_bars, len(closed), aborted, dedupes, shocks, time.time() - t0wall))
    sumr = float(sum(c["net_r"] for c in closed))
    summary = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "symbol": sym, "m30_bars": m30_bars, "trades_closed": len(closed),
               "sum_net_r": round(sumr, 4),
               "signals_seen_m30": stats_holder["signals_seen"],
               "signals_suppressed_by_open_position": stats_holder["suppressed_signals"],
               "idempotent_dedupes_demonstrated": dedupes,
               "spread_shock_aborts_demonstrated": shocks,
               "guard_aborts_other": aborted,
               "spread_baseline_source": spread_src,
               "fidelity_disclosure": "synthesized ticks from m15 (no tick archive on device; verbatim)",
               "strategy": "TRACKM-001 base = V10-002209 breakout_pullback m30 long range(ADX<20), engine-exact primitive+masks+costs",
               "trades": closed,
               "log": str(OUT_LOG)}
    OUT_SUM.write_text(json.dumps(summary, indent=1) + "\n")
    bridge.graceful_shutdown(reason="paper loop complete (R19 graceful)")
    print(json.dumps({k: v for k, v in summary.items() if k != "trades"}, indent=1))


if __name__ == "__main__":
    main()
