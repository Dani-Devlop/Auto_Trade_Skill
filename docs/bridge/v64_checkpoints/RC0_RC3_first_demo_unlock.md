# v64 RC0-RC3 — FIRST DEMO TRADE PATH (R232 UNLOCK) — UNLOCKED→VERIFIED→RE-LOCKED, 0 ORDERS

## RC0 — config + strategy selection (device files saved)

- `/root/forward_state/phase7_tiny_config.json`: position_size_lots=0.01,
  risk_per_trade_pct=0.5, daily_loss_limit_pct=3.0, max_lots_hard_cap=0.01
  (TINY_SIZE_ACK sizing; enforced client A3 + EA G3).
- `/root/forward_state/phase7_rc0_selection.json`: **selected = TRACKAS-007 / XAGUSD /
  V10-000507 (atr_trail_trend__p1__R3__long__D1BIAS, m15, range, long)**.
  Selection rule: highest exp_R among NON-thin cells — AS-007 2.2841 > AS-013 1.8622 >
  AK-015 1.487; AK-005 (3.8443) EXCLUDED thin_n=true (n_test 15 < 30).
  Basis verification: device `/root/ats/data/battery/v573_wa_run.json` sha16
  `ede5732cadd0b9f7` == pass_set.json `run_sha256` prefix ✓; grid row
  (TRACKAS-007, XAGUSD) = `PASS_pending_BH n_test=59 wr=0.8814 pf=16.3515
  exp_R=2.2841 dd_pct_at_rung=0.5 sharpe_pt=1.7432 p_t=0.0 bar_tests=18916
  per_fold_n=[12,47]` == pass_set cell ✓ (cell ids are (cell,symbol) pairs in a
  65-symbol grid — the EURUSD FAIL rows of the same cell id are DIFFERENT rows).

## RC1 — unlock executed (all R232 preconditions met), evidence verbatim

Preconditions: AUTONOMOUS_DEMO (v64 OWNER WORDS EXACT) + TINY-SIZE-ACK (v64 words +
device phase7_owner_words.json 07:50:00Z) + IB4=BRIDGE_OK (RB checkpoint).

Unlock actions:
1. Global AutoTrading toggled ON (was `trading_allowed:false`) — bridge ACCOUNT
   confirms `trading_allowed:true` after toolbar toggle.
2. **ATS_BridgeV9Order attached** via headless UI automation (Navigator double-click;
   screenshots at every hop): Replace-prompt for the EURUSD chart answered **No**
   (DATA bridge must stay untouched); new chart opened (resolved to **XAUUSD,M1** —
   a G4-allowlist member; order symbol is request-bound, chart symbol display-only);
   dialog: Dependencies **Allow DLL imports** ticked; Inputs **InpEnableOrders:
   false→true** (bool cell double-click toggle); Common **Allow Algo Trading** ✓
   (pre-checked); OK.
3. Probe verbatim (18:29:57Z, guarded client on device):
   - `DATA15557: {"status":"PONG",...,"port":15557,"demo":true}`
   - `ORDER15558: {"status":"PONG","demo":true,"orders_enabled":true,"max_lots":0.01,"port":15558}`
   - `ACCOUNT: {"status":"OK","data":{"login":"10013976002","server":"MetaQuotes-Demo",
     "currency":"USD","balance":3000.0,"equity":3000.0,"trade_mode":"0"}}`
4. Guards armed at attach: G1 demo-only, G2 orders_enabled=true, G3 lots≤0.01,
   G4 symbols USDJPY,XAUUSD,XAGUSD, G5 max 1 magic position (Magic 700700).

Two guard-correctness fixes shipped during unlock (both committed):
- `df767b7` client compact-JSON: V9Order `ExtractField` pattern `"action":` + value
  quote is NOT whitespace-tolerant; default `send_json` emits `"action": "PING"`
  ⇒ empty action ⇒ `unknown_or_forbidden_action` (verbatim first probe). DATA bridge
  parser is whitespace-tolerant — hence 15557 PONG worked all along.
- `5b0d1bd` **A5 inverted-guard FIX**: MQL5 `ACCOUNT_TRADE_MODE_DEMO == 0`
  (CONTEST=1, REAL=2); original client compared `"2"` ⇒ REFUSED the demo account and
  would have ACCEPTED a REAL account. Now fail-closed: require exactly `"0"`.

## RC2 — no signal this cycle: VERBATIM "signal pending, order not placed"

`/root/forward_state/phase7_demo_trades.json` = `{"count":0,"trades":[],
"signal_pending_verbatim":"signal pending, order not placed", ...}`.

Why no order (honest): the `v14_retarget` signal ENGINE does not exist anywhere
(TD5 shipped EA+client only; verified by repo-wide grep — only docstring references).
The client A6 refuses any signal file without `engine=v14_retarget` + `entry_ts`, and
the session NEVER invents signals (hard rule). Building a faithful live port of the
WA survivor's strategy inside this cycle was rejected as fabrication-risk (no
implementation to diff against). Unlock evidence archived at
`/root/forward_state/phase7_unlock_v64.json` with `"orders_placed": 0`.

## RC3 — re-lock (cycle-scoped unlock; fail-safe)

V9Order removed via Expert List (chart context menu → Expert List → Remove);
`netstat` verbatim after: **15558 DARK, 15557 LISTEN** (DATA bridge untouched).
System returned to the locked posture (order path = build-only again). The unlock→
attach→verify→remove cycle is fully documented with screenshots/coordinates so a
future authorized cycle can re-attach in minutes (Insert/Navigator path, Allow DLL +
InpEnableOrders=true + Allow Algo Trading → OK → probe PONG/orders_enabled).
`fwd_demo_trades` remains **0**; counters untouched; no fabricated orders.
