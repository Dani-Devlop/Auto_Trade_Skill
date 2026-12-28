# AD1 — NEWS-VETO (MONITOR_ONLY) + GUARDRAILS DRILLS
- Status: DONE (carried verdicts + device-deployed monitor)
- news_veto_loop supervised (900s, JOURNAL-ONLY per R222/v541_nv7 verdict): vol/regime veto legs stay OFF (held-out mixed verdict applied verbatim: BTCUSDT FAIL, ETHUSDT PASS -> OFF pending owner words); calendar leg fail-closed for downstream stricter-only consumers; no order APIs (NV8 invariants pinned).
- Guardrails drills: independent RiskManager pre-order BLOCK semantics, kill-switch daily-loss/stale/duplicate with flatten + exits-never-blocked, API trade-only/withdrawals-disabled/IP-whitelist fail-closed validator, paper-first no-order-path — all pinned by tests/test_v541_guardrails.py; included in the device subset (79/0 passed on device).
- No drills mutate state: drills are test-level invariants + the live kill-switch drill already proven at v36k HB5 (DD 18.9561% >= 15% fired, flatten + post-halt block).
