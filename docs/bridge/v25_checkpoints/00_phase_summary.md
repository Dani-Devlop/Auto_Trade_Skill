# PHASE 2P (v25) — CYCLE-1 SUMMARY (2026-12-16)

STOPPED after cycle-1 per mission. Awaiting owner words: CONNECT MT5 / AUTONOMOUS DEMO /
CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR /
STOP CAMPAIGN / ROTATE NOW. **PASS SET = 0.** No orders; pass-set=0; V8 rc=7 guard active.

## Mission completion matrix

| Item | Status | Artifact |
|---|---|---|
| Z1 under-power diagnosis | DONE (commit 36f2c19) | docs/bridge/v25_checkpoints/Z1_underpower_diagnosis.md + data/forward/reports/v25_z1_underpower_diagnosis.json |
| Z2 historical backfill | DONE — 66/66 stores, 0 unfilled gaps (Yahoo 15m depth 43d disclosed) | data/historical/ (manifest+coverage+log committed; raw bars local per convention) |
| Z3 Track D pre-reg + backtests | DONE — grid N=20 fixed before results; **20/20 FAIL → HONEST ZERO, none enqueued** | docs/preregistration/trackd_grid_v25.json + data/battery/trackd_v25_{results,gate}.json + Z3_trackd_results.md |
| Z4 ACTIVATE BROKER SOURCE | DONE (commit 50fff01) — instance-3 live 4-symbol M1 file-IPC; activation revision committed BEFORE wiring | docs/bridge/v25_checkpoints/Z4_activation_revision.md + data/preregistration/prereg_v22_broker_source_activation.json |
| Z5 pipeline continue | LIVE: collector rc0 / executor rc0 / pusher 300s / heartbeats green; forward counters only real occurrences | data/forward/forward_service_heartbeat.json (cycles 37+, rc 0/0) |
| Z6 ledger + anatomy | DONE — lessons 13-16 + anatomy v25 refresh | Learned4BookAfterBackTest.md + docs/research/profitable_trade_anatomy.md |
| Z7 demo ladder | UNCHANGED Stage0 paper; demo-real requires FULL forward bar + CONNECT MT5 (not met) | prereg_v14 chain |
| Z8 promotion | NOT TRIGGERED (nothing passed; PASS SET=0) | StrategyAfterPassedBackTest.md untouched |

## The two root causes → outcomes

(a) **Under-power (slow TF)**: CONFIRMED verbatim (Track A/B 0-0.25 sig/day; t200 400-800d
or NEVER; 10 cells data-blocked, 6 h4 cells blocked). The mission's intended fix — Track D
fast-TF — was executed honestly and FAILED the gate: crypto m15/m5 variants of the Track
A/B families are uniformly NEGATIVE (BH-FDR rejects all 18; PBO 0.88). **No variant was
silently promoted; no bar lowered.** The remaining honest accrual paths: Track A XAUUSD m15
(t200 ≈ 73d at 2.75/day), Z1 proposals P-1/P-2/P-3 (owner words needed), cycle-2 broker-M1
FX/metals fast-TF pre-reg ONLY after broker-vs-exchange parity evidence accrues.

(b) **Historical pre-forward bars absent**: FIXED — 66/66 stores (Binance m5/m15/h1 crypto;
Yahoo metals/FX), sha-manifested, resume-safe; variant backtests unblocked (and immediately
produced the honest Track D zero above).

## Broker source (owner word ACTIVATE BROKER SOURCE)
instance-3 (NEW /root/Metatrader3, /portable, AgentBridge.ex5 sha aac51b05,
InpSymbols=EURUSD,XAUUSD,XAGUSD,CHFJPY) streams closed-M1 via file-IPC since 17:01Z
(~1 bar/min/symbol). Isolated in data/forward/broker/bars/ (AD-017). Exchange feeds remain
the counted-trade source for ALL active pre-regs (no silent switch). Persistent on-device:
launch_mt5_inst3.sh + v25_resub_loop.sh (900s) + boot_restore.sh v25 block (idempotent).
R4 system changes this cycle (on-device, verbatim): /root/Metatrader3 (new dir, essential-tree
copy), mt5_login_agentbridge.ini (600), agentbridge_v25.set, launch_mt5_inst3.sh (700),
v25_resub_loop.sh (700) + persistent loop, boot_restore.sh extended (2 idempotent marker
blocks). instance-1 (supervised) and instance-2 untouched; sshd never died; no OOM
(mem 393MB free with 3 terminals).

## Counters (never summed with historical; Track C never counts)
forward_paper_trades=0, research_trades=50, forward_demo_trades=0 (locked), historical
8,125,655 unchanged. Post-mortem contract continues per forward loss.

## Honest zeros this cycle
- Track D cycle-1: 20/20 FAIL (18 crypto BH-FDR-rejected as significantly negative;
  TD-19 WR 47.2%<55; TD-20 n=18<100).
- Track A/B forward: still 0 counted (accrual constraint, see Z1).
- Track C forward: n=50, WR 36%, PF 0.584, exp −0.706 (losing so far; never promotable).

## NEXT (awaiting owner words — nothing auto-runs beyond the live pipeline)
1. P-1/P-2/P-3 data-mechanics proposals (Z1 doc) — owner decision.
2. Cycle-2 Track D options: FX/metals fast-TF on broker M1 (after parity evidence),
   short-side crypto cells from battery evidence, or STOP variant spending (KEEP BAR).
3. Telegram contract: per-1k forward trades, stage transitions, failures — unchanged.
