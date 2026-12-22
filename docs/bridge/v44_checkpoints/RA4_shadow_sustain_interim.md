# 3R cycle-1 checkpoint RA4 — SHADOW SUSTAIN (R96) INTERIM (2026-12-22)

Verdict: **ENGINE ALIVE + rc=7 + JOURNAL CHAIN VERIFIED — R96 sustain threshold NOT yet met (honest): the real-quote clock starts at RA2 (owner VNC connect); current accrual recorded as PRE-CONNECT with MODEL_DEFAULT spreads.**

## Live evidence (22:53:09Z device poll)

- Journal: **1059 lines, `{"ok": true, "lines": 1059, "detail": "chain verified"}`** (853 at 3Q final -> +206 this cycle as the resumed executor feeds signals and the engine processes them).
- Signals inbox: 403 lines (post-clear executor emissions included; the sandbox MOCK backlog remains labeled MOCK_SANDBOX and stays a SEPARATE namespace, never counted).
- Track record (v45.1-GB1, generated 21:35:24Z): mode SHADOW_DEMO; equity 3000 -> **2954.0067**; peak 3006.3124; **max_dd 1.7399%** vs kill-switch 15.0 (not triggered); n=47 fills; kill_switch_halted=false; risk block intact (risk_frac 0.0025, caps 3/7, pause-3, kill_switch_dd_pct 15.0).
- Recent-200 journal composition: SKIP/DAILY_CAP 134, SIGNAL_SEEN 22, ENTRY 15, EXIT 15, SKIP/LOSS_PAUSE 9, SKIP/NO_FILL_DATA 5 — engine actively evaluating with risk-manager skips firing as designed.
- **rc=7 adversarial re-proof on device (pipe-trap-safe)**: `ATS_ALLOW_REAL_ORDERS=1 ... --run` -> `rc7_exit=7` + verbatim FATAL line ("shadow engine must never run under a real-order unlock (R52)").
- Spread source (verbatim from track record): `median broker demo SYMBOLINFO; else MODEL_DEFAULT_SPREAD` — broker demo quotes pending RA2, so current fills use the MODEL_DEFAULT fallback (disclosed; latency/slippage stats on REAL spreads = PENDING_REAL_QUOTES).

## R96 sustain accounting (honest)

- Requirement (R96): >=24h OR >=100 signals on REAL broker demo quotes; hourly journal chain + P&L + fill stats; rc=7.
- Current: 0h real-quote accrual (RA2 owner-pending; terminal running but logged out; 15557 absent).
- What already holds: engine alive (5-min cadence), journal chain verified at every check, risk manager + kill-switch armed and demonstrated (SKIP reasons), rc=7 locked, forward_demo_trades=0 (separate namespace; never summed with 8,125,655).
- Clock start: the first broker-demo quote observed after RA2 connect. Device pusher commits journal + artifacts every ~5 min (R90), so hourly evidence accrues on origin without agent-side cron (R97: manual monitoring only).
- Next verification: agent-side manual poll (next cycle or owner prompt); the sustained record (R52/R96 completion) is committed ONLY after >=24h or >=100 real-quote signals — no early credit (R89).
