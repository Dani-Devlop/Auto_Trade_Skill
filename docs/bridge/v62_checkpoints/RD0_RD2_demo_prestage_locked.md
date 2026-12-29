# v62 RD0-RD2 — DEMO PRE-STAGE VERIFY (ALL LOCKED) — 2026-12-29 cycle

## RD0 — Order EA V9 LOCKED + rc=7 + under-lock orders=0

| check | result | evidence |
|---|---|---|
| V9 file unchanged since TD5 FIX2 | **YES** — sha256_12 `9bbeaa2f27d2650f` identical at e407b27 (last V9 commit) and HEAD | git sha walk |
| V9 never deployed/attached | carry (owner VNC proof covers ATS_Bridge DATA-ONLY only; V9 absent from EA badge per v62 carry) | RA0; device re-verify PENDING_DEVICE |
| rc=7 adversarial re-proof | **PASS x3**: `v45_kill_switch.py --status` + ATS_ALLOW_REAL_ORDERS=1 => **rc=7**; `forward_execution.py --once` + ATS_ALLOW_ORDERS=1 => **rc=7**; + ATS_CONNECT_LIVE=1 => **rc=7** | sandbox run 2026-12-29 |
| forward_demo_trades | **0 in ALL 378 counter snapshots** (never moved since namespace genesis) | RA2 monotonic walk |
| under-lock orders=0 | **0** — counters forward_demo_trades=0, forward counters never touched by rehearsal (forward_counters_touched=false), V9 gate G1 demo-only + G6 lockstep 15558 not bound anywhere (no 15558 on device per v60 probe) | counters + rehearsal invariants |
| bridge zero-orders-under-lock | v41 CA5 **R3 PASS: bridge.place_order invocations under LOCK: 0 (structural skip verified)** | rehearsal artifact |

## RD1 — Activation package + MOCK rehearsal re-proof (canonical)

- v36k_demo_rehearsal.py re-run: **passed=true** — kill-switch FIRED at DD 18.9561% > 15% limit; entries blocked after halt (invariant true); flatten via ORDER_CLOSE in journal; journal 37 lines chain verified; mode_all_mock; forward_counters_touched=false. (Canonical numbers IDENTICAL to the 3N IG2 proof — deterministic recompute.)
- v41.1 CA5 rehearsal re-run: **5/5 PASS** (signal ingest; gate LOCKED rc=7; bridge zero orders under lock; paper pipeline mechanics incl. dedupe/daily-cap/stale-quote; journal+halt+tamper-detection).
- Activation package remains LOCKED unchanged (no demo activation without owner word).

## RD2 — Safeguards drills (LOCKED, mock-only)

v34.1 Z4 edge rehearsal: **7/7 PASS** — E1 locked gate refuses order end-to-end (rc=7); E2 partial fill 40% + remainder cancel with correct accounting; E3 slippage spike beyond spread cap blocks entry (fat-finger class); E4 reconnect drop-records-nothing + retry; E5 EOD flatten + tamper-evident journal; E6 daily-loss circuit-breaker halt refuses all new orders; E7 stale-quote guard + paper->demo gate stays LOCKED. Summary line carried verbatim: "7/7 PASS (locked rc=7; mock only; UNTESTED on real demo)".

**RD verdict: ALL demo pre-stage proofs re-verified sandbox-side; demo remains LOCKED — activation requires explicit owner word (AUTONOMOUS DEMO / TINY-SIZE-ACK application) AND the R228 bridge-verify gate (currently UNVERIFIED) AND device-side safeguard enablement. NOTHING auto-starts.**
