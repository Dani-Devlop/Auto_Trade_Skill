# v64 RE3 — FINAL REPORT (cycle-1, STOP) — 2026-12-29T18:44Z

Verdict: **CYCLE-1 COMPLETE — STOP honored.** All missions executed or honestly
gated; no fabricated signals or orders; counters untouched; rc-state re-locked.

## Mission scoreboard

| mission | outcome |
|---|---|
| RA0 sync+probe | SYNC_OK (mirror ff 712e611→845b969==origin at cycle start); SSH-NEW reseau:36034 banner+AUTH OK; VNC drift disclosed (acela:50117 no-RFB vs turntable:28066 RFB live); CARRY CORRECTION verbatim: "executor stale since 11:22:27Z" was the LEGACY heartbeat locus (/root/forward_state/*.json, 12-24); live locus /root/ats/data/forward fresh (collector 16:35:08Z, executor 16:35:05Z) |
| RA1 BOOT-DURABLE (R231) | DONE: repo bundle applied 16:48:15Z (wrappers repo-owned incl mt5-run.sh archive; metatrader MANAGED: autorestart=true startsecs=120 startretries=10 stopasgroup=true; envstart oneshot; v62_watchdog supervised); deploy/firstboot.sh step-4.5 auto-applies bundle at EVERY boot; patcher single-pass idempotence fix; **drill FAIL→honest-rewrite→PASS 18:14:23Z** (real wineserver -k kill; X+auth+new-pid+15557+EA-init-after-start; 13/13 RUNNING no FATAL; orders_sent 0); EA auto-attach proven on clean-exit (18:06:27Z INIT OK) AND dirty-kill (18:14Z) |
| RA2 stability | bounded 60×60s sampler started 18:16:56Z; at STOP: **28 samples / 27.5 min continuous — sup_running 13/13 every sample, sup_fatal 0 every sample, p15557 1 every sample** (design window 60 min; ACTUAL window reported, no extrapolation; sampler self-terminates; jsonl pusher-committed); watchdog verified incl. verbatim 16:53:22Z REATTACH_ATTEMPT + ss→netstat fix; RSS/CPU baseline saved |
| RB0-RB4 (R230) | **BRIDGE_OK**: 15557 LISTEN; ACCOUNT verbatim (login 10013976002, MetaQuotes-Demo, demo, balance 3000.0, equity 3000.0); M1 EURUSD age 115.1s <120s (offset-explicit derivation; server_gmt_offset_s=-7199); round-trip PING→PONG 14.9 ms |
| RC0 | config 0.01 lot / 0.5% / 3% saved; **TRACKAS-007 / XAGUSD** selected (exp_R 2.2841, dd 0.5%, n59 non-thin; sha16 ede5732cadd0b9f7 match; grid-row PASS_pending_BH verified; AK-005 excluded thin_n=true) |
| RC1 (R232 unlock) | EXECUTED end-to-end: global AutoTrading ON; **ATS_BridgeV9Order attached via headless UI** (Replace-prompt No protected 15557; XAUUSD,M1 chart — G4 allowlist member; InpEnableOrders=true; allowdll; algo); probes VERBATIM: `ORDER15558 PONG {demo:true, orders_enabled:true, max_lots:0.01}` + `ACCOUNT {login:10013976002, balance:3000.0, trade_mode:"0"}`; **2 guard fixes**: compact-JSON client (df767b7) + **A5 INVERTED-guard fix** (MQL5 DEMO=0 not 2 — old code refused demo and would accept REAL; now fail-closed, 5b0d1bd) |
| RC2 | **VERBATIM: "signal pending, order not placed"** — v14_retarget engine not implemented anywhere (TD5 shipped EA+client only); client A6 refuses missing engine signal; no fabrication; fwd_demo_trades stays 0 |
| RC3 re-lock | V9Order removed via Expert List; **15558 DARK, 15557 LISTEN** (DATA bridge untouched); unlock evidence + re-attach runbook archived (phase7_unlock_v64.json, checkpoint doc with screenshots/coords) |
| RE0 | **tests 885 passed / 0 failed** (274 s full suite; drill contract test upgraded to STRICTER v64 assertions — bar strengthened, not lowered) |
| RE1 | rubric **88.5 UNCHANGED** (v471 canonical recompute-as-no-op; zero new COUNTED evidence; REAL-DEMO sustained leg requires fwd_demo>0 sustained — honest 0; no inflation) |
| RE2 | audit **seq 156 appended** (`v64_cycle1_final_stop`), chain verified `ok:true, lines:157`; scrub-guard clean |
| RD fallback | NOT NEEDED (bridge verified OK; no blockers remain for the unlock path itself) |

## Defects found & fixed this cycle (all committed)

1. supervisord_boot_patch stale-index non-idempotence (single-pass now, verified ×3).
2. metatrader outside managed set → R229 auto-restart added (startsecs=120 > wrapper
   85s chart-race window; stopasgroup=true).
3. restart_drill v62 verdict bugs (auth_up never set; stale-state instant PASS/FAIL;
   cumulative-log EA false-positive; port checked pre-restart) → honest rewrite PASS.
4. watchdog `ss` FileNotFoundError → netstat fallback (device busybox).
5. V9Order client `send_json` whitespace → compact separators (EA parser strict).
6. **A5 inverted guard** (DEMO=0 vs REAL=2) → fail-closed exact-"0" (would have
   accepted a REAL account — critical catch).
7. `[Charts]+Template` expert-attach never worked on this box (disclosed; solved via
   documented headless UI attach path + clean-exit profile save).

## Disclosures (honesty contract)

- carry "executor stale" corrected verbatim (legacy locus vs live locus — RA0 doc).
- device `start_bridge.ini` holds the demo password in plaintext (device-local,
  pre-existing; never committed; owner rotation recommended at leisure).
- XAUUSD,M1 chart carries the V9Order attach runbook provenance (chart was resolved
  by Market Watch row offset; XAUUSD is a G4-allowlist member; order symbol is
  request-bound — disclosed in RC doc).
- one-click trading panel armed on the XAUUSD chart (0.01 lot buttons) — untouched;
  flagged for owner awareness.
- VNC endpoint mapping drift (acela vs turntable) — owner-side proxy state governs.
- uptime design window 60 min vs ACTUAL 27.5 min reported (sampler continues; device
  clock == sandbox clock within 3s; broker server time = UTC+2 — offset-explicit math).
- MT5 bar epochs are server-time-rendered; RB2 age math accounts for it explicitly.

## State at STOP

- rc posture: **LOCKED** (order path build-only; 15558 dark; 15557 DATA bridge UP).
- counters: fwd_demo_trades=0; historical 8,125,655; never_summed=true; untouched.
- supervised: 13/13 RUNNING (12 core + v62_watchdog), 0 FATAL.
- origin: mirror == origin/main; commits this cycle: e685c49, b88472c, 45d7c9e,
  5c7f481, b664e14, df767b7, 5b0d1bd, a3243b7, 820e388, 4f401bd (+ pusher cadence).
- audit: 157 lines, chain verified, seq 156 = v64_cycle1_final_stop.
- TG: RA0, RA1+RA2+RB, RC, FINAL sent via canonical path (ok=true ×4).

## Await owner words (STOP after cycle-1)

`AUTONOMOUS_DEMO` (already effective — next cycle may attach V9Order + place the ONE
0.01-lot order when an ENGINE signal exists; the signal engine remains the blocker
for an actual fill) / `TINY-SIZE-ACK` (effective) / `SCALE_UP_ACK` (NOT given — cap
stays 0.01) / `KEEP BAR` / `ACCEPT_HONEST_ZERO` / `STOP_CAMPAIGN`.
