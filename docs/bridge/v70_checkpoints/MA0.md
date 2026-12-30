# v70 MA0 — RESTORE + DEVICE TRUTH RE-ADJUDICATION (2026-12-30)

Session: PHASE 9A-MASTER (v70) cycle-1. Endpoint drift resolved: SSH moved
yamabiko:57900 -> reseau.proxy.rlwy.net:36034 (per v70 spec; verified live).
R250 redelivery ruling: v68 artifacts verified on origin/main 8333b2b
(2026-12-30T06:07:34Z "v68 FINAL") — byte-verified where claimed; never redone.

## Device truth (verified live 2026-12-30T10:07-10:18Z)

| Item | Carried truth | Verified | Evidence |
| --- | --- | --- | --- |
| SSH endpoint | reseau.proxy.rlwy.net:36034 | PASS | paramiko connect OK, uptime 11d16h |
| MT5 terminal64 (wine) | running | PASS | pid 68438, 40:59 CPU, ports bound |
| VNC stack (slim/X/x11vnc) | 13/13 durable | PASS | sampler verdict: sup_running=13 sup_fatal=0 over 75 samples, self-terminated clean (v68_uptime_probe.jsonl) |
| Bridge 15557 DATA | ATS_Bridge PONG | PASS | {"status":"PONG","ea":"ATS_Bridge","demo":true,"server":"MetaQuotes-Demo"} |
| Bridge 15558 V9Order | PONG enabled max0.01 demo | PASS | {"status":"PONG","demo":true,"orders_enabled":true,"max_lots":0.01} (compact-JSON protocol required; quirk documented in phase7_tiny_order.py) |
| M1/SYMBOLINFO verbs | live | PASS | XAUUSD M1 bars current; SYMBOLINFO digits/point/bid/ask/spread_median real |
| Universe ledger | 13,866 (LP0/R53/IR36) | PASS | 13,866 lines: REPAIRED 53 / REPAIRABLE 13,757 / IRREPARABLE 36 / NEW 20 / LIVE-PASS 0; zero delete |
| Pass-set | 4 cells, pass_set=4 | PASS | TRACKAS-013 USDJPY, TRACKAK-015 XAUUSD, TRACKAS-007 XAGUSD, TRACKAK-005 XAUUSD |
| Owner words | ACCEPT_WALK_FORWARD + TINY_SIZE_ACK | PASS | phase7_owner_words.json both true |
| Demo trades | fwd_demo 0 | PASS | phase7_demo_trades.json count=0; counters forward_paper_trades=9 (shadow fills, separate namespace) |
| Historical replays | 8,125,655 never summed | PASS | counters.json forward_and_historical_never_summed=true |
| Audit chain | seq158 / 159 entries | PASS (repo plane) | data/forward/audit/v36k_ledger.jsonl: 159 lines, last seq 158 v68_cycle1_final_stop 2026-12-30T05:31:33Z |
| Tests | 918/0 | PASS | v68_pytest.log "918 passed, 46 warnings" (rerun gated to MK0) |
| Rubric | canonical 77.0 honest | PASS | carried; no recompute claimed this cycle (RUBRIC HONEST) |
| v68 watch verdict | dirr=0, 17 signal pending, 0 orders | PASS | origin 8333b2b commit body; deadline self-term 06:05:28Z |
| LIVE lock | rc=7 | PASS (structure) | A1 rc7 path in order client; adversarial re-proof re-run gated to MA1 |

## Divergences disclosed (verbatim, no concealment)

1. DEVICE audit plane behind: device-side v36k_ledger.jsonl has 148 entries
   (last seq 147, v58-era 2026-12-29T11:25:41Z). v66-v68 cycles appended on the
   repo/sandbox plane only. Canonical chain = repo plane (seq158). Device-side
   appends MUST rebase on repo chain before next device append.
2. Shadow emission freeze: emitted.json / signals_inbox.jsonl /
   shadow_journal.jsonl last write 2026-12-28T17:37:45Z (46h+ before cycle).
   Processes ALIVE (manual v45_shadow_engine --run rc=0 n=66; executor log
   fresh 10:15:56Z; collector backfilling crypto m1 + COT 10:14-10:15Z).
   Zero NEW FORWARD_SIGNAL since freeze -> this is the R251 signal-drought
   object of study (mission MC0 A/B diagnosis). Processes healthy; emissions
   stopped. Heartbeat files stale at the same instant (forward_service_heartbeat
   + collector_heartbeat = 2026-12-28T17:37:45Z) while the services demonstrably
   run — heartbeat write path is event-gated, not cycle-gated; noted, not fixed
   blindly (root cause owned by MC0).
3. Device repo had 8 modified runtime files + untracked v68_tg.py (pusher
   commits every 300s; last device commit 2026-12-30T10:07:33Z — pusher healthy).
4. Quote poller: 3 crypto SYMBOLINFO failures (BTCUSDT/ETHUSDT/XRPUSDT) per
   cycle — MT5 demo symbol absence, pre-existing, disclosed (historically known).
5. Executor log: repeated "yah_*_context.csv.gz: header/malformed line skipped"
   — Yahoo context files malformed; stored-skip is fail-safe verbatim; MB2 pin
   owns integrity guard.

## MA0 deliverables

- docs/bridge/v70_checkpoints/MA0.md (this file)
- data/universe/v70_paper_allowlist.json — 34 klass allowlist derived from
  53 REPAIRED ledger entries (sha256 of source ledger embedded) + 4 pass_set
  cells; per-signal gates (entry-quality DEMO 0.45, cost-floor R252,
  completed-bar R220, stale-skip, breakers) still apply at dispatch time.
- MA0 TG sent (scrubbed).

No orders placed. fwd_demo stays 0. LIVE rc=7 untouched. STOP not yet (cycle continues).
