# PHASE 2O-EXT (v24.1) — CYCLE-1 PHASE SUMMARY

Date: 2026-12-16 (cycle window ~11:47–13:10 UTC). Branch main; final HEAD at push time.

## Completed (checkpoint files in this dir)
1. **Y1** spread sweep ON-DEVICE (public ZMQ stays unreachable): 2 sessions sampled
   (london 11:53Z, london_ny_overlap 13:03Z); CONFIG probe unlocked metals/CHFJPY
   quotes (bounded 1 try; ERR_SUCCESS x3); CONFIG subscriptions are SESSION-SCOPED
   (honest finding; re-probe after any restart). 37 records append-only.
2. **Y2** cost_model_broker.json built: rt=2*spread*point vs v10 — EURUSD 0.67x /
   XAUUSD 1.11x / XAGUSD 0.46x / CHFJPY 1.06x; Track A re-priced at 1x/2x real cost
   (linear algebra on committed sensitivity artifact; all shifts <±0.09R; none flips
   negative); 9/14 Track B scenarios honestly NOT-REPRICED (no own artifact entry;
   deferred to engine rerun). swap MEASURED per symbol; commission NOT-EXPOSED (band used).
3. **Y3** AgentBridge M1: COMPILED on try 2/2 (enum patch SYMBOL_TICK_*→SYMBOL_TRADE_TICK_*,
   0 errors; ex5 35000 B sha aac51b05...) + ATTACH-TEST PASS (heartbeat demo=true
   DATA-ONLY; 4 real closed M1 EURUSD bars via file-IPC) + FULL RESTORE verified
   (ejtraderMT back, 15557 LISTEN, sweep ok). TRUE wine FILE_COMMON path documented.
   Broker bars remain CALIBRATION-ONLY (AD-017); wiring needs owner word ACTIVATE BROKER SOURCE.
4. **Y4** pipeline continued LIVE (sandbox): restarted after recycle; collector rc0 /
   executor rc0, 35 scenarios (A 3 / B 14 / C 18); pusher committed+pushed every ~5min;
   forward_paper_trades=0, research_trades=50; historical 8,125,655 never summed.
5. **Y5** profitable-trade anatomy: trade-level on 50 real forward trades
   (CROSS-CHECK MATCH vs counters: wr .36 / pf .5842 / exp_R −.7064) + scenario-level
   on 29,586 committed battery rows (5,506,988 trades behind, no survivorship filter).
   Findings: asia-session + sun/fri losses; higher TFs degrade less (d1 positive);
   meanrev worst, breakout best; limitations disclosed (no historical trade corpus on
   this env; no MAE/MFE/VWAP/pattern features in tuple schema).
6. **Y6** correction loop: N=2 variants (D1 asia-skip, D2 sun/fri-skip — rule-exact,
   within user locks); both BLOCKED-BACKTEST-DATA honestly (no historical bars here);
   NO Track-D enqueue (no OOS evidence); ≤20 cap respected; no prereg edits (R10).
7. **Y7** learning ledger: lessons 9–12 appended to Learned4BookAfterBackTest.md.
8. **Y8** demo ladder: Stage0 ACTIVE (paper-only, pass-set=0); Stage1–3 LOCKED with
   exact blockers documented; owner decision points queued.

## Not done (honest)
- Y6 variant backtests (no historical bars in this environment — V1 legacy).
- Session coverage beyond 2 sessions (asia/ny accrue across future cycles).
- Broker M1 continuous ingestion (v14_mt5_bridge.py not wired — AD-017 isolation until
  ACTIVATE BROKER SOURCE; also bootstrap ENABLE_BRIDGE path mapping needs the corrected
  FILE_COMMON path when wired).

## Owner decision points queued (awaiting words; nothing self-executed)
ACTIVATE BROKER SOURCE / CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE /
PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / STOP CAMPAIGN / ROTATE NOW.

## System changes (R4 verbatim, all on our instance-2 / own tooling)
- mt5_login.ini Expert swap → AgentBridge.ex5 → restored to ejtraderMT.ex5 (backup kept:
  /root/src/mt5_login.ini.ejtrader.bak, chmod 600). 2 instance-2 kill+relaunch cycles
  (absolute wine path). AgentBridge.ex5 + compile logs written on device.
- CONFIG Market-Watch subscriptions applied (EURUSD/XAUUSD/XAGUSD/CHFJPY).
- Sandbox: bootstrap re-run appended 5 gitignore entries (data/forward/bars|context,
  data/forward/mt5, collector/forward_service/bridge logs — idempotent behavior).
- supervisord services untouched; root password untouched; no secrets printed.
