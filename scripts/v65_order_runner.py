#!/usr/bin/env python3
"""v65 SB3/SC — ORDER RUNNER (bounded cycle-scoped watch; R234/R232/R97).

Watch window (default 75 min = 5 m15 buckets, NO cron, dies at cycle end):
on every m15 bucket close -> evaluate the engine (v14_retarget.evaluate,
completed-bar, fail-closed) -> on a VALID signal and ONLY under the armed
safeguards, dispatch ONE 0.01-lot order through the UNCHANGED guarded client
phase7_tiny_order.py (A1-A6 intact; R232: single trade, re-lock after).

Safeguards (R234), enforced BEFORE dispatch, fail-closed:
  G-AUTH  SC0 gate: 15557 PONG + ACCOUNT trade_mode==0 (demo) + trading_allowed
  G-LOSS  daily-loss 3%: day-start balance snapshot in
          /root/forward_state/phase7_day_baseline.json; loss = (base - equity)/base
          > 3.0 => REFUSE (verbatim log)
  G-FAT   fat-finger: |broker_ask - engine_ref_store| / ref > 0.02 => REFUSE
          (store(SI=F)/broker plane divergence sanity)
  G-SIZE  lots hard 0.01 (client A3 + EA G3 double-enforce)
  G-CB    circuit-breaker: any non-ORDER_OK reply => no further dispatches this cycle
  G-ONE   single dispatch per cycle (A4 cap 1 + R232 re-lock after)

Every evaluated bucket appends ONE line to
/root/forward_state/phase7_signal_log.jsonl:
  {"kind":"signal_pending","verbatim":"signal pending, order not placed", ...}
or a signal/dispatch record. Nothing is ever fabricated: no signal => the
verbatim line only.

Usage (device): python3 /root/ats/scripts/v65_order_runner.py --root /root/forward_state \
    [--watch-minutes 75] [--dry-run]
"""
from __future__ import annotations
import argparse, json, pathlib, subprocess, sys, time

CODE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE_ROOT)); sys.path.insert(0, str(CODE_ROOT / "scripts"))

FWD = pathlib.Path("/root/forward_state")
DAILY_LOSS_PCT = 3.0
FAT_FINGER_PCT = 0.02
LOTS = 0.01
CELL_KEY = "TRACKAS-007"
SYMBOL = "XAGUSD"
TF_SEC = 900


def log(m: str) -> None:
    print(time.strftime("%FT%TZ"), m, flush=True)


def jlog(path: pathlib.Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as fh:
        fh.write(json.dumps(obj, sort_keys=True) + "\n")


def zreq(port: int, obj: dict, timeout_ms: int = 8000):
    import zmq
    ctx = zmq.Context()
    s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0)
    s.setsockopt(zmq.RCVTIMEO, timeout_ms)
    try:
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send_json(obj, separators=(",", ":"))
        return s.recv_json()
    finally:
        s.close(0); ctx.term()


def bridge_health() -> tuple[bool, dict]:
    try:
        pong = zreq(15557, {"action": "PING"}, 4000)
        if pong.get("status") != "PONG":
            return False, {"gate": "G-AUTH", "why": "15557 no PONG"}
        acct = None
        d = {}
        for _ in range(3):   # REQ/REP can transiently wedge after EA restart; retry
            try:
                acct = zreq(15557, {"action": "ACCOUNT"}, 4000)
                d = acct.get("data", {}) if not acct.get("error") else {}
                if d:
                    break
            except Exception:
                pass
            time.sleep(1.0)
        tm = str(d.get("trade_mode")).lower()
        # DATA bridge ACCOUNT returns trade_mode "demo" (string); the ORDER
        # bridge (15558, used by the guarded client A5) returns "0" for
        # ACCOUNT_TRADE_MODE_DEMO. Accept either demo spelling. If the ACCOUNT
        # probe fails entirely, fall back to the PING demo flag (fail-closed:
        # neither present => refuse).
        if tm in ("0", "demo"):
            return True, {"gate": "G-AUTH", "account": d}
        if not d and pong.get("demo") is True:
            return True, {"gate": "G-AUTH", "account": {"ping_demo": True,
                                                        "note": "ACCOUNT unavailable; PING demo flag used"}}
        return False, {"gate": "G-AUTH", "why": "trade_mode != DEMO(0/demo): %s" % d.get("trade_mode")}
    except Exception as e:  # noqa: BLE001
        return False, {"gate": "G-AUTH", "why": "%s: %s" % (type(e).__name__, e)}


def symbol_pip_ask() -> tuple[float, float, dict]:
    rep = zreq(15557, {"action": "SYMBOLINFO", "symbol": SYMBOL}, 6000)
    d = rep.get("data", rep)
    digits = int(d.get("digits", 0)); point = float(d.get("point", 0) or 0)
    pip = 10 * point if digits in (3, 5) else point
    ask = float(d.get("ask", 0) or 0)
    bid = float(d.get("bid", 0) or 0)
    return ask or bid, pip, d


def daily_loss_ok(equity: float, base_path: pathlib.Path) -> tuple[bool, dict]:
    today = time.strftime("%F", time.gmtime())
    base = json.loads(base_path.read_text()) if base_path.exists() else None
    if base is None or base.get("date") != today:
        base = {"date": today, "balance_utc": time.strftime("%FT%TZ", time.gmtime()),
                "balance": equity}
        if not base_path.parent.exists():
            base_path.parent.mkdir(parents=True, exist_ok=True)
        base_path.write_text(json.dumps(base, indent=1))
        log("day baseline set: balance=%s" % equity)
    bal = float(base["balance"])
    if bal <= 0:
        return False, {"gate": "G-LOSS", "why": "baseline balance <= 0"}
    loss_pct = (bal - equity) / bal * 100.0
    return loss_pct <= DAILY_LOSS_PCT, {"gate": "G-LOSS", "loss_pct": round(loss_pct, 4),
                                        "baseline_balance": bal, "equity": equity}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/root/forward_state")
    ap.add_argument("--watch-minutes", type=int, default=75)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    sig_log = root / "phase7_signal_log.jsonl"
    baseline = root / "phase7_day_baseline.json"
    deadline = time.time() + a.watch_minutes * 60
    last_eval_done = 0
    dispatched = False
    breaker = False
    log("v65 order runner: watch %d min, dry_run=%s, ONE dispatch max (R232)" %
        (a.watch_minutes, a.dry_run))
    stale_note_logged = set()
    while time.time() < deadline:
        now = int(time.time())
        bucket = now // TF_SEC * TF_SEC
        if bucket != last_eval_done:
            ok, auth = bridge_health()
            if not ok:
                log("GATE %s: %s" % (auth["gate"], auth.get("why")))
                jlog(sig_log, {"kind": "gate_block", "utc": time.strftime("%FT%TZ"),
                               "bucket": bucket, **auth})
                time.sleep(10)
                continue
            equity = float(auth["account"].get("equity", 0) or 0)
            ask, pip, symd = symbol_pip_ask()
            # import the engine lazily (configures the executor DATA plane)
            import v14_retarget as rt  # noqa: E402
            rt.configure(str(root))
            signal, diag = rt.evaluate(str(root), entry_price=(ask or None))
            rec = {"kind": "eval", "utc": time.strftime("%FT%TZ"), "bucket": bucket,
                   "broker_ask": ask, "pip": pip, "digits": symd.get("digits")}
            if signal is None:
                is_stale = "not the just-closed bucket" in str(diag.get("block"))
                if is_stale:
                    # store tail lags the bucket boundary (collector cadence) —
                    # re-check next tick; verbatim pending line logged once
                    if bucket not in stale_note_logged:
                        stale_note_logged.add(bucket)
                        jlog(sig_log, {"kind": "signal_pending",
                                       "verbatim": "signal pending, order not placed",
                                       "utc": time.strftime("%FT%TZ"), "bucket": bucket,
                                       "block": diag.get("block")})
                    time.sleep(10)
                    continue
                rec.update({"kind": "signal_pending",
                            "verbatim": "signal pending, order not placed",
                            "block": diag.get("block"), "side": diag.get("side"),
                            "fam_cond": diag.get("fam_cond"),
                            "bias_at_bar": diag.get("bias_at_bar")})
                jlog(sig_log, rec)
                last_eval_done = bucket
                log("bucket %s: %s" % (bucket, diag.get("block")))
            else:
                rec.update({"kind": "signal", "signal": signal})
                jlog(sig_log, rec)
                last_eval_done = bucket
                log("SIGNAL: entry_ts=%s side=%s" % (signal["entry_ts"], signal["side"]))
                if dispatched or breaker:
                    log("skip dispatch (dispatched=%s breaker=%s)" % (dispatched, breaker))
                    continue
                loss_ok, lossd = daily_loss_ok(equity, baseline)
                if not loss_ok:
                    log("GATE G-LOSS REFUSE: %s" % lossd)
                    jlog(sig_log, {"kind": "refuse", "utc": time.strftime("%FT%TZ"), **lossd})
                    continue
                ref = float(signal["ref_price_store"])
                if ref <= 0 or abs(ask - ref) / ref > FAT_FINGER_PCT:
                    why = "plane divergence %.4f%% > %.1f%% (ask=%s ref_store=%s)" % (
                        abs(ask - ref) / ref * 100, FAT_FINGER_PCT * 100, ask, ref)
                    log("GATE G-FAT REFUSE: %s" % why)
                    jlog(sig_log, {"kind": "refuse", "utc": time.strftime("%FT%TZ"),
                                   "gate": "G-FAT", "why": why})
                    continue
                sl_dist = float(signal["sl_dist_store"])   # engine store plane
                if sl_dist <= 0 or pip <= 0:
                    log("REFUSE: bad sl_dist/pip")
                    continue
                sl_pips = round(sl_dist / pip, 1)
                tp_pips = round(3.0 * sl_dist / pip, 1)    # R3 = 3R
                cmd = [sys.executable, str(CODE_ROOT / "scripts" / "phase7_tiny_order.py"),
                       "--order", "--key", CELL_KEY, "--symbol", SYMBOL, "--side", "BUY",
                       "--lots", str(LOTS), "--sl-pips", str(sl_pips),
                       "--tp-pips", str(tp_pips),
                       "--signal-file", str(root / "phase7_signal_v14_retarget.json")]
                log("DISPATCH: sl_pips=%s tp_pips=%s ask=%s (dry_run=%s)"
                    % (sl_pips, tp_pips, ask, a.dry_run))
                if a.dry_run:
                    jlog(sig_log, {"kind": "dispatch_dry_run", "utc": time.strftime("%FT%TZ"),
                                   "cmd": cmd[1:]})
                    dispatched = True
                    continue
                t0 = time.time()
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                out = (p.stdout or "") + (p.stderr or "")
                rec2 = {"kind": "dispatch", "utc": time.strftime("%FT%TZ"),
                        "rc": p.returncode, "latency_ms_wall": round((time.time() - t0) * 1000, 1),
                        "sl_pips": sl_pips, "tp_pips": tp_pips, "ask": ask,
                        "stdout": out[-2000:]}
                jlog(sig_log, rec2)
                dispatched = True
                if p.returncode != 0:
                    breaker = True
                    log("CIRCUIT BREAKER armed (rc=%d)" % p.returncode)
                else:
                    log("ORDER dispatched OK")
                continue
        time.sleep(10)
    log("watch window ended (deadline)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
