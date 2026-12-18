# v41.1 CA6 — FIRST-DEMO TRIGGER PLAN (LOCKED)

- Owner word: **FIRST-DEMO PLAN** (v41.1). This document is the exact, pre-committed contract for how the FIRST demo order can ever happen. LOCKED at commit; changing any condition requires a NEW owner message (no self-edit, R10/R16/R25).
- Status today: pass-set = **0**; forward_demo_trades = **0**; every order path rc=7-locked (CA5 rehearsal proven). The plan below is the ONLY sanctioned path from here to a first demo fill.

## 1. Trigger conditions (ALL required, in order — no reordering, no skipping)

| # | condition | current state | verified by |
|---|---|---|---|
| T1 | a COUNTED cell reaches forward **n>=30** (per-cell verdict gate) | max n=11 (A-017853; auto-REJECT path) | counters.json + per-trade ledgers (R36) |
| T2 | that cell's verdict is **CONFIRM**, not REJECT: P1 SPRT upper bound not breached, WR>=55%, PF>=1.5, DD<=15% at rung, costs included (FULL B6 bar), C3 PBO-aware gate, R14 rider | n/a yet | CA9 auto-fire (mechanical, no judgment) |
| T3 | **promotion by owner**: the confirmed candidate is added to the executable registry (StrategyAfterPassedBackTest row + validated loader) — pass-set becomes >0 | pass-set=0 | owner word required (R25); tests/test_validated.py must pass after |
| T4 | **owner word CONNECT MT5** | absent | V8 guard + prereg_v14 |
| T5 | device reachable (SSH or owner Restart + `sh /root/boot_restore.sh` with the v41.1-extended git refresh) | SSH down (CA0) | CA1 deployment path |
| T6 | demo account creds present in /root/.env (600, never printed); MetaQuotes-Demo server | present | config |
| T7 | kill-switch armed + halt path rehearsed | DONE | CA5 R5 |

**What does NOT trigger demo**: accrual time alone; agent judgment; a relaxed bar; any "PROMOTE RELAXED" without the forward bar pass; any candidate whose dossier was retired (REJECT/DD-breach).

## 2. Candidate order-of-merit at trigger time (from power table BA5/R39 + CA3 — honest ETAs)

| rank | candidate | per-cell n=30 ETA (honest) | note |
|---|---|---|---|
| 1 | **TRACKT-001-LLXAU-V10-017853-k24** | **~2027-01-08..18 after bind** (forward-cadence estimate ~1.5/d; conservative hist-class ETA 2027-05..2028-02 — replaced by measured cadence after bind) | earliest ETA in the book |
| 2 | TRACKL2-001-HTF-XAUUSD | ~2027-01-18 (0.98/d upper bound) | gate-passed L2 overlay |
| 3 | TRACKH34-001-REGDIV-XAGUSD | ~2027-03-11 (n=2 already) | dossier PROPOSED-2 |
| 4 | TRACKM-001 / F-003 / F-005 | ~2027-03-11..14 | underpowered class |
| — | A-017853 | auto-REJECT fires at first n>=30 checkpoint (~2026-12-28 on current cadence; drought extends it) | pre-declared v39.1 |
| — | E-024378 | verdict ~2027-01-15; HOPELESS-negative at observed effect | BA5 |
| — | G-001/002 | **RESEARCH (R47, owner word RECLASSIFY G RESEARCH)** — excluded from verdict/trigger accounting | CA7 |
| — | N-001 | cadence-viable but gate stands down while COT z<0 — effective ETA unknown | documented |

Honesty note (R39): required-N=30 is the VERDICT FLOOR; power>=0.80 to actually CONFIRM needs more when the true effect sits near the threshold. ETAs are cadence-derived, not promises.

## 3. Step-by-step demo runbook (executes ONLY after T1-T7)

1. Owner words arrive (PROMOTE + CONNECT MT5). Agent verifies T1-T3 evidence hashes and re-runs `tests/test_validated.py` (must pass with pass-set>0 exactly matching the registry).
2. Agent updates the bridge launch config: `mode=DEMO` (MetaTrader5 package + allow_real path with `ATS_REAL_DEMO` semantics — the env names are V8-guarded; enabling requires the recorded owner words verbatim in the checkpoint of that cycle).
3. Device: `sh /root/boot_restore.sh` (v41.1-extended: refreshes /root/ats to HEAD, restarts pipeline by exact PID files R19).
4. First demo cycle, per the CA5-proven chain: collector → executor recomputes → cell signal → risk (RISK 0.01 basis, limits 3 symbols / 7 orders-per-UTC-day / pause-3) → bridge `place_order` (demo backend, idempotent client_order_id, spread-shock/stale-quote guards LIVE) → fill journal (hash-chained) → counters increment **forward_demo_trades** (stays 0 until this point, verbatim).
5. Monitoring: heartbeat (monotonic seq) + daily TG report + weekly auditor; kill-switch armed at all times; any DD-breach or SPRT lower-bound breach on a demo cell → auto-REJECT → halt path (CA5 R5), no re-entry without owner word.
6. Exit criteria from demo: per-cell demo n>=30 with FULL B6 bar + PBO-aware gate → owner fork words (AUTONOMOUS DEMO / CONNECT LIVE) decide the next stage. NO autonomous live ever (R25).

## 4. Honest ETA summary for the OWNER question "how long until first demo?"

- Earliest possible: **~3-4 weeks after T-001 binds** (n=30 at ~1.5/d EST) **IF** its verdict CONFIRMS at the bar — then owner words. Realistic band: **2027-01 to 2027-03** for the first CONFIRM-or-REJECT verdict on the top-2 dossiers; every ETA moves with measured post-bind cadence and nothing promotes without the owner.
- If every verdict is REJECT (honest zero continues): NO demo ever happens under this plan; the campaign keeps accruing and reporting verbatim. Honest zero remains an allowed terminal state (ACCEPT_HONEST_ZERO).
