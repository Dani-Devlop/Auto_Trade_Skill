# v76 SA — PIPELINE DIAGNOSIS CHECKPOINT (SSH-dark gate; evidence as available)

Phase: 10A (v76) — SIGNAL PIPELINE DIAGNOSIS + FIX + FIRST DEMO TRADE
Owner words in effect: SIGNAL-PIPELINE-FIX ; FIRST-DEMO-TRADE ; DEMO-LEARNING ; KEEP BAR ; RUBRIC HONEST
Date: 2026-12-31 UTC
Executor: autonomous agent (paper/demo only)

## EXECUTION BLOCKER (verbatim, R286 disclosure)

- SSH planes DARK since 2026-12-31 ~13:09Z (v73 FL scorecarried incident, unchanged):
  - reseau.proxy.rlwy.net:36034 — TCP accept + immediate reset, no SSH banner (raw-probe + paramiko x20+)
  - carried yamabiko.proxy.rlwy.net:57900 — TCP hold + no banner
  - VNC turntable.proxy.rlwy.net:28066 answers RFB 003.008 → container ALIVE
  - Owner v76 CONFIG states MT5 connected + EA attached + 15557 PONG → MT5 plane healthy
  - sshd is NOT a supervised program (supervisord LKG conf: slim/x11vnc/dbus/envstart/metatrader only)
    → sshd cannot self-recover; one-time owner action required (VNC terminal: /usr/sbin/sshd)
  - Owner notified via TG with recovery instructions + explicit DO-NOT-REDEPLOY warning
    (Redeploy risks wiping device-resident results: /root/ats + /root/forward_state).
- All device commands therefore UNEXECUTED as of this checkpoint version. SA0-SA5 will run
  verbatim on reconnect. NO fabricated evidence; watcher log retained locally.

## PRE-BUILT EXECUTION PACK (committed locally, deployed on reconnect)

| artifact | purpose |
|---|---|
| scripts/v76_sa_recon.sh | SA0-SA3 one-pass read-only recon (supervisord/ps/15557 PING+SYMBOLINFO+M1 ages/wire mtimes/engine_state+last_sources bridge counts/inboxes/decisions+today skip breakdown/15558 PING+ACCOUNT+POSITIONS/ladder+counters/tier) |
| scripts/v76_sa5_relaunch.sh | SA5 idempotent relaunch-if-dead (engine 24h bounded + v70_watch 24h bounded; bracket-trick dedup; R97) |
| scripts/v76_force_harness.py | SB1/SB2 scan + SC1 FORCE-FIRST-DEMO-ORDER via device code paths (v701_forward_engine.build_series/scen_for_entry/fresh_entries + v70_dispatcher gates + place_order); EA-truth PONG gate; fail-closed |
| scripts/v76_tests/test_v76_signal_pipeline.py | SE0 pin: allowlist 17 / completed-bar guard / EQ DEMO 0.45 / N=100 |
| scripts/v76_tests/test_v76_dispatcher_active.py | SE0 pin: dispatcher state contract (enabled, max_lot<=0.01, non-live, 4 safeguards) |
| scripts/v76_tests/test_v76_force_first_order.py | SE0 pin: MAX_LOT 0.01 / idempotency / msg shape / side / DEMO guard |

## PIPELINE MAP (from repo HEAD 467191c — verified against committed device code)

| stage | component | paths/verbs |
|---|---|---|
| 1 collector | MT5 ATS_Bridge EA (15557 DATA, PING/SYMBOLINFO/M1, median spread) + wire writer v45_sa3_quote_poller (5min, broker/wire/M1_<SYM>.csv) + engine live top-up | zreq(15557,{"action":"M1"...}) |
| 2 executor | v701_forward_engine.py --loop 60s --hours 24 → FORWARD_SIGNAL to LEGACY shadow/signals_inbox.jsonl + FRESH v70_dispatch/engine_inbox.jsonl; state v70_dispatch/engine_state.json | series = static histdata + wire + collector + live bridge top-up; R220 completed-only |
| 3 dispatcher | v70_dispatcher.py --once per-minute INSIDE v70_watch.py; gates G0-G9 (rc=7 adversarial; demo trade_mode=0; lots<=0.01; allowlist v2 93 cells; idempotent dispatched keys; G5 completed+stale 2*tf+1800s; daily-loss 3% + cap 5 + max 3 open; G7 cost-floor sl>=2*(spread+0.5*spread) AND expR>=2*costR; G8 entry-quality DEMO 0.45; G9 fat-finger) | decisions.jsonl ORDER_PLACED/SKIP; tg_queue.jsonl |
| 4 order bridge | V9Order EA (15558 ORDER; v1 allow_syms {USDJPY,XAUUSD,XAGUSD}; v2_dedup allow_syms 14 FX+XAU/XAG; InpMaxLots 0.01; InpMaxOpen 1; magic 700700; PONG carries EA-truth) | {"action":"ORDER","side","symbol","lots","sl_pips","tp_pips","key"} |
| 5 deals | decisions.jsonl ORDER_PLACED/PAPER_EXIT (equity-delta exits) + ladder_counters.json + counters.json fwd_demo | R262 |

## STAGE TABLE — TO FILL ON RECONNECT (SA4)

| # | Stage | Result | Evidence |
|---|---|---|---|
| 1 | Collector 15557 + M1 age<120s | PENDING | recon [STAGE1] |
| 2 | Executor signals | PENDING | recon [STAGE2] |
| 3 | Dispatcher eval | PENDING | recon [STAGE3] |
| 4 | V9Order 15558 | PENDING | recon [STAGE4] |
| 5 | Deals/fills | PENDING | recon [STAGE5] |

## HONESTY

- counts verbatim from device logs on reconnect; no fabricated signals/orders/fills
- LIVE rc=7 lock UNCHANGED; demo-only 0.01; no scheduled tasks created (R97)
- 8,125,655 historical replays NEVER summed with forward counters
