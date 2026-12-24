# v53 AC1-AC4 — PRODUCTION/DEMO READINESS + OWNER BRIEF

- **AC1 production-proof refresh (R153)**: carried 31/31 + 21/21 checks (v52.1 ZD1); re-evidenced this cycle by
  the rehearsal (below) + 10+ healthy 338-scenario cycles post-hotfix chain (executor sha 3b7a69fc8130a211).
- **AC2 activation package locked + MOCK REHEARSAL re-prove (2026-12-24T14:59:59Z, verbatim)**:
  `passed: true, rc: 0` — kill-switch FIRED at dd 18.9561% ≥ 15%, `entries_blocked_after_halt: 1`,
  `flatten_after_halt: ORDER_CLOSE in journal`, journal sha256 chain verified (37 lines, 8 orders, 8 exits,
  1 halt), `invariant_no_order_after_halt: true`, `invariant_every_order_has_risk_approval: true`,
  `mode_all_mock: true`, `forward_counters_touched: false`. **rc=7 refusal path re-proved**:
  ATS_ALLOW_REAL_ORDERS=1 → `FATAL rc=7` → exit 7 (verbatim stderr). Under-lock=0 (no real-order path exists).
- **AC3 demo runbook + owner brief**: GATED (first-confirm ABSENT + pass-set=0 + rung1 + trust dossier v5
  UNMET). Runbook unchanged from v52.1 ZD3; the owner brief is THIS cycle's TG summaries + the fork table
  (AG5). No demo path enabled (R49; V8 lock).
- **AC4 live checklist + compliance + latency/slippage (locked)**: carried from v52.1 ZD4; TRUST LADDER
  unchanged; CAPITAL SAFETY tiny-size remains owner-gated (TINY-SIZE-ACK word required). Cost calibration
  inputs refreshed by AA1 real-data availability (AD5 pointer).
