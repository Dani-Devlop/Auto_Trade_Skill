# v79.2 WG0/WG1 — CYCLE-1 SCORECARD + FORK TABLE (no auto-decide)

Date: 2027-01-01 ~07:25Z. STOP after cycle honored.

## SCORECARD (mission-by-mission, verdicts verbatim)

| mission | verdict | key evidence |
|---|---|---|
| WR0-WR2 README banner | **DONE** (FIRST, before device work) | banner ENGLISH-ONLY prepended additive-only + SAFETY_WARNING.md + 5-test pin green; commit cc208429 |
| WA0 SSH probe | **DONE** | banner OpenSSH_8.4 + auth OK (owner restored) |
| WA1 sshd supervised | **DONE** | supervised + drill PASS; metatrader pid unchanged; recurring darkness mode ENDED |
| WA2 adopt verify | **DONE** | journal-verbatim 10013976002 hedging demo; ACCOUNT 3000.00/3000.00/trade_mode=0/POSITIONS []; R290 zero-restart; .env divergence recorded; password-transcript-leak disclosed (rotate recommended) |
| WA3 PONG/M1/round-trip | **DONE** | 15557 PONG 17-27ms + M1 served; 15558 full contract verified (probe artifact withdrawn verbatim); age<120s DEFERRED market-closed |
| WA4 order-path hygiene | **DONE (partial-DEFERRED honest)** | 4 variants archived; canonical sha-pinned; one-click + FPMarkets purge DEFERRED restart-gated |
| WB smoke round-trip | **GATED-PENDING verbatim** | "market closed, smoke pending"; executor staged idempotent; retry at reopen |
| WC0 dispatcher ACTIVE | **DONE (after 2 live-shape fixes)** | first-ever live dispatcher passes; FATAL->fix->clean; 3-state fail-closed helper; EA_SYMBOLS 14-truth sync; pins green |
| WC1 engine/watcher | **DONE** | engine 60s/24h-bound + watcher per-minute; bucket harvest verbatim (emitted=64 backlog, no double-count) |
| WC2 first strategy fill | **PENDING verbatim** | "signal pending, order not placed"; all signals stale-backlog G5 SKIP; market closed |
| WC3 ladder + ETA | **DONE (n=0 honest)** | ladder verbatim; 60-70% milestone NOT REACHED; +1000-loops rule armed; ETA reopen+1-24h first fill, n>=30 ~01-05..08 |
| WD learning | **DONE (armed)** | retire <0@50; scale proposal @100 -> SCALE_UP_ACK only |
| WE science resume | **DEFERRED with evidence** | no mining proc; ~300MB headroom; first-fill priority; carried passers UNCHANGED; grid-number message-vs-repo divergence DISCLOSED; no re-runs |
| WF0 tests+pins | **DONE** | 978/0/2 (980 suite) incl. banner+reconcile pins; PERF no OOM |
| WF1 rubric/audit/push | **DONE** | rubric 77.0 UNCHANGED honest; audit seq173 (174 chain verified); push-gate honored; secret-scan CLEAN |
| WF2 dossier v18 | **DONE** | v18 layer 12 deltas; README status table refreshed |
| WG0/WG1 | **THIS DOC** | scorecard + fork table; STOP after cycle |

## CARRIER STATE (verbatim)

fwd_demo=0; smoke_tests=0; 8,125,655 historical replays NEVER summed; pass-set=0; LIVE rc=7
LOCKED; bar 55/1.5/15/n30 UNCHANGED; entry-quality DEMO 0.45 UNCHANGED; rubric 77.0; no
scheduled tasks; no fabricated signals/orders/fills; secrets scrubbed.

## FORK TABLE (no auto-decide; awaiting owner word)

| fork | trigger word | effect / risk |
|---|---|---|
| KEEP-PAPER-ARMED | KEEP-PAPER-ARMED | watchers continue bounded; smoke + first fill execute at FX reopen ~2027-01-03T22:00Z; lowest risk |
| SCALE_UP_ACK | SCALE_UP_ACK | actionable ONLY after ladder n>=100 & exp>0 & PF>1.5 & DD<15 (not yet; n=0) — premature ack is a no-op by design |
| ROTATE | ROTATE NOW | rotate ALL credentials (recommended soon: one ini password hit a session transcript at WA2 — never committed) |
| RE-LOCK | RE-LOCK | re-assert LIVE rc=7 (already locked; no-op) |
| ACCEPT_HONEST_ZERO | ACCEPT_HONEST_ZERO | formally accept zero pass-set (research law unchanged) |
| STOP | STOP_CAMPAIGN | stop engine/watcher/device processes; state preserved |
| DEFERRED-HYGIENE | owner-side terminal window | one-click persistent disable + FPMarkets purge + EA-source parity rebuild — ALL require terminal restart (R290 forbids while session healthy) |
