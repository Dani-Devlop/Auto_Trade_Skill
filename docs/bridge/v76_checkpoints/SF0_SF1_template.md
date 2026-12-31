# v76 SF0 SCORECARD + SF1 FORK TABLE (PHASE 10A — signal pipeline cycle)

Cycle: 2026-12-31 UTC. Executor: autonomous agent (paper/demo only).

## SF0 — SCORECARD (fill verbatim at execution)

| dimension | state | evidence |
|---|---|---|
| Pipeline diagnosis (SA0-SA4) | {{SA_TABLE}} | v76_checkpoints/SA* |
| Root cause + fix (SA5) | {{SA5}} | relaunch log + checkpoint |
| Dispatcher status (SB0) | {{DISPATCHER}} | v70_dispatch/state.json + decisions |
| Signal generation count (SB1/SB2) | {{SIGNALS}} | v76_signal_scan.json |
| Dispatcher received vs placed (SB3) | {{SB3}} | decisions.jsonl today counts |
| First demo fill or force (SC0-SC2) | {{SC}} | v76_force_order.json + decisions ORDER_PLACED |
| Ladder counters (SC3/SD) | {{LADDER}} | ladder_counters.json + v76_trade_log.jsonl |
| Tests (SE0) | {{TESTS}} | device pytest log (959 base + v76 pins) |
| Rubric (SE1) | 77.0 canonical UNCHANGED | carried R54 |
| Audit (SE1) | {{AUDIT}} | v36k_ledger.jsonl seq chain verified |
| Dossier (SE2) | v17 + v76 layer | TRUST_DOSSIER_v17.md additive |
| Portfolio | CAPITAL LOCKED → REFUSE governing change (FK3 law held) | carried |

## SF1 — FORK TABLE (no auto-decide; owner words required)

| fork | trigger word | effect | evidence basis | risk |
|---|---|---|---|---|
| KEEP-PAPER-ARMED | KEEP-PAPER-ARMED | paper-feeds + bounded watchers continue; next prompt harvests fills | pipeline relinked | none (paper only) |
| SCALE_UP_ACK | SCALE_UP_ACK | FE2 scale proposal actionable AFTER gate | demo ladder n={{N}} | premature scale if n<100 |
| ROTATE | ROTATE NOW | rotate ALL credentials (SSH/desktop/MT5/TG/GH); v73 exposure list carried | incident history | service re-auth |
| RE-LOCK | RE-LOCK | re-assert LIVE rc=7 lock (already locked) | counters.json | none |
| ACCEPT_HONEST_ZERO | ACCEPT_HONEST_ZERO | zero pass-set formally accepted; binding bar stays | PASS SET = 0 | none (honest) |
| STOP | STOP_CAMPAIGN | stop all device processes | SF2 | loses forward feed |
| SSH-RESTORE (queued if still dark) | owner one-time action: VNC terminal /usr/sbin/sshd (or Railway shell) | restores exec; runbook executes | SA0 checkpoint | minimal |

Honesty: no fabricated metrics; every number traces to a committed artifact or device file verbatim; binding bar 55/1.5/15/n30 UNCHANGED; entry-quality DEMO 0.45 UNCHANGED (relax to 0.35 only with verbatim disclosure per SB2); LIVE rc=7 locked until separate owner word; no scheduled tasks (R97); historical 8,125,655 replays NEVER summed with forward counters.
