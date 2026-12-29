# v60 PHASE 7A — AA0 ADJUDICATION: v60 CARRY vs DEVICE/ORIGIN TRUTH (R10/R13)
2026-12-29 cycle | owner words: WALK-FORWARD FIRST-CONFIRM / TINY-SIZE-ACK / DEMO LEARNING / SELF-IMPROVEMENT / AUTO-UPDATE / KEEP BAR / RUBRIC HONEST / CONTINUOUS OPTIMIZATION.

## A.1 Carry-number reconciliation (verbatim, no edits to any artifact)
| v60 claim | device/origin truth | ruling |
|---|---|---|
| composition 398 | CONFIRMED: v57.3 WA bind 394->398 (audit seq 151, first post-patch cycle 2026-12-28T23:26:52Z, pin aa4a067) | ACCEPT |
| tests 796/0 | device bar = 873/0 (v58 FD4, 285.51s) | v60 AH0 target >=796 SUBSUMED; governing bar >=873 (KEEP BAR) |
| rubric 88.5 | CONFIRMED (v58 FD5 recompute-as-no-op) | ACCEPT |
| MT5 connected | CONFIRMED: terminal64 PID 96 `/portable /config:start_bridge.ini`, authorized MetaQuotes-Demo EU 0 11:22:36Z, trading enabled, 13040 symbols, 0 positions | ACCEPT |
| EA attached | REFUTED on device: ss 15557/15558 NOT LISTENING (12:47Z probe); MQL5 Experts log shows NO EA load events after 10:53/11:22 restarts | WAITING_FOR_EA still OPEN -> root cause found (A.2) |
| portfolio REFUSE (governing) | CONFIRMED (v58 FD0/FD1: p_dd>=15% 0.8603 DD-gate fails hard, GOVERNING REFUSE carried, capital TINY owner-gated) | ACCEPT — REFUSE NOT waived; only TINY single-trade demo path in scope |

## A.2 EA-attach root cause (FA-series carry closed by evidence)
- bridge.tpl (2922B): `expertmode=0` + `<expert>name=ATS_Bridge</expert>` with NO `flags=`/`window_num=`
  -> chart loads (terminal log clean, no "error loading chart") but EA NEVER ACTIVATES -> no ZMQ bind.
- MQL5/Logs/20261229.log: only "automated trading is enabled" (10:09/10:16/10:23); no "ATS_Bridge initialized".
- Assets present: ATS_Bridge.ex5 + ATS_BridgeV9Order.ex5 compiled (P7 TD4), MQL5/Libraries/libzmq.dll + libsodium.dll,
  global "automated trading is enabled", auto-login config (start_bridge.ini [StartUp] + [Charts] EURUSD M1 Template_1=bridge).
- REPAIR PLAN (AA4, headless, no owner action): patch template expert-activation flags (expertmode bitmask + expert flags=339
  community-standard for DLL-enabled EA), supervisorctl restart metatrader (wrapper self-heal chaos-drill-proven FD3),
  verify Experts log "initialized" + 15557/15558 LISTEN. All attempts logged; NO counters touched; rc=7 LOCKED unchanged.

## A.3 Gate-set conflict disclosure (KEEP BAR governs)
- v60 R224 text: held-out exp>0, PF>1.3, DD<20%, wr>0.45 (no Sharpe).
- P7 governing R224 gates (already produced pass-set=4, BH-FDR alpha0.05, full grid 5460 combos): exp>0, PF>1.5, DD<15%, wr>0.5, Sharpe>1.0.
- RULING: strict conjunction (P7) is a SUBSET of v60 bar -> strict governs (KEEP BAR; NO bar lowering R-KB).
  AB2/AB4 evaluate BOTH: strict-bar passers = demo-eligible; loose-bar-only delta DISCLOSED for owner fork, never auto-promoted.

## A.4 Pass-set / demo unlock chain (P7_TD1 + FC1 merged, v60 supersession applied)
- pass-set=4 (P7_TD1_passset.json, run sha256 ede5732c... verified repo<->device IDENTICAL):
  TRACKAS-013 x USDJPY (n58 wr0.7241 PF7.5405 exp+1.8622 DD0.62 sh1.0334); TRACKAK-015 x XAUUSD (n56 PF15.4025);
  TRACKAS-007 x XAGUSD (n59 PF16.3515 sh1.7432); TRACKAK-005 x XAUUSD THIN n15 flagged (NOT demo-eligible: thin).
- Owner words ACCEPT_WALK_FORWARD + TINY_SIZE_ACK verified in P7_TD1 (verbatim captured; NO credentials stored).
- v60 R224: walk-forward accepted as equivalent to live first-confirm (bypass live n>=30) -> chain steps 1+2 RESOLVED.
- Remaining for AC5 first demo trade: (a) EA attach repair (A.2) -> 15557/15558 LISTEN; (b) pyzmq on device (AA3);
  (c) market-open + engine signal from a pass-set cell; (d) activation package LOCKED (AC2) + rehearsal (AC3) + safeguards (AC4).
- BG6 portfolio REFUSE NOT waived: TINY 0.01-lot single-trade demo path ONLY; no allocation scaling (SC needs SCALE_UP_ACK).

## A.5 Environment probe (2026-12-29T12:47:42Z-12:5xZ, device)
- supervisor 12/12 RUNNING (confluence dbus envstart gate_loop metatrader news_veto onchain pipeline pusher slim sshd x11vnc).
- Python 3.8.15; numpy 1.19.5; pyzmq MISSING (import fails) -> AA3 auto-update targets it.
- Disk 21.7G free of 24G; v14 pusher streaming origin/main every ~5min (latest 224d419 12:39:20Z).
- accrual ACTIVE namespace: fwd=9 res=39 demo=0 hist=8,125,655 never_summed=true (counters.json 12:39:09Z).
