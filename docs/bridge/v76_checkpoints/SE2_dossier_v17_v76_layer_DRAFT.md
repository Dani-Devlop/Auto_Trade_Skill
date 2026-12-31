# v76 SE2 — TRUST DOSSIER v17 ADDITIVE LAYER (v76 signal-pipeline cycle)

Carrier: TRUST_DOSSIER_v13.md (canonical body) + v14 + v15 + v16 + v17 (v73 layer) + this v76 layer. Nothing deleted.

## PHASE 10A (v76) deltas (2026-12-31, verbatim-disciplined)

1. OWNER STATE (verbatim from v76 CONFIG): MT5 connected, EA attached, 15557 PONG, demo 5061039758 @MetaQuotes-Demo, V9Order 15558 max 0.01 DEMO. MT5 tier WAITING (v75/MC) RESOLVED by owner one-time VNC login + manual attach.
2. SSH-DARK GATE: SSH planes dark since 2026-12-31 ~13:09Z (carried v73 FL incident): reseau:36034 TCP-accept+reset; yamabiko:57900 TCP-hold+no-banner; VNC RFB alive; sshd unsupervised (supervisord LKG conf has no sshd program) → cannot self-recover. Owner TG'd twice with restore instructions (sshd via VNC terminal; Railway shell; NOT full Redeploy — device-state wipe risk disclosed). All device evidence below is PENDING-DEVICE until banner-up; NO fabricated metrics (R286).
3. PIPELINE MAP (from repo HEAD): stage1 collector=ATS_Bridge EA 15557 (PING/SYMBOLINFO/M1 median-spread) + wire poller v45_sa3_quote_poller (broker/wire/M1_<SYM>.csv) + engine live top-up; stage2 executor=v701_forward_engine --loop 60s --hours 24 → FORWARD_SIGNAL → shadow/signals_inbox.jsonl + v70_dispatch/engine_inbox.jsonl; stage3 dispatcher=v70_dispatcher --once per-minute inside v70_watch --hours 24, gates G0-G9; stage4=V9Order EA 15558 (PONG carries EA-truth allow_syms/max_lots/max_open; v1 3-syms vs v2_dedup 14-syms disclosed); stage5 deals=decisions.jsonl ORDER_PLACED/PAPER_EXIT (equity-delta exits, disclosed approx).
4. ROOT-CAUSE HYPOTHESIS (pre-recon, honest): "no demo trades" consistent with (a) engine/watcher processes dead or self-terminated post-dark (24h --hours bounds + container restart), (b) holiday-thin FX (Jan-1 close; reopen ~2027-01-03 22:00Z per MJ), (c) emission scarcity by design (only-strictly-newer bars). FIX PACK pre-built: idempotent relaunch (engine+watch, bounded, bracket-trick dedup) + EA-truth fail-closed force harness (R304) reusing dispatcher place_order + all gates; thresholds R304 exp>0.5/PF>1.5/DD<15% pinned in tests.
5. SE0 PINS: 3 new test files (signal-pipeline 5; dispatcher-active 2; force-first-order 5) — 10 tests staged, 10 passed local; device full-suite canonical run PENDING-DEVICE (target >=959 passed / 0 failed + pins).
6. RUBRIC: 77.0 canonical UNCHANGED (recompute-as-no-op; no inflation).
7. COUNTERS: fwd_demo carries (0 pre-cycle); 8,125,655 replays NEVER summed; pass-set=0; rc=7 LIVE locked; no scheduled tasks created (R97).
8. AUDIT: seq chain continued via v36k_audit.py record (PENDING-DEVICE: SA0..SF2 actions).
