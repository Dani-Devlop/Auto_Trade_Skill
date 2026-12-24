# PHASE 4C — SI1-SI5 RUNBOOKS + FORKS + CONTINGENCY + OWNER BRIEF + DASHBOARD/ATLAS

**Generated**: 2026-12-24T22:58Z

## SI1 — RUNBOOK COMPLETE (procedures index; all committed)

| Procedure | Doc | Status |
|---|---|---|
| Demo activation (gated) | docs/demo_ops_runbook_v28.md + SC0 path-to-ready | LOCKED (gated by PRE-DEMO GATE PASS + first-confirm + pass-set>0 + rung1 + dossier v6 + owner word) |
| DR (never Redeploy R92; restart-only R91; reseed-from-mirror) | v42 PA9 runbook | carried |
| Bind procedure (lesson-26 two-deploy pin) | 4C_/SG_book_strategies.md + I-47c.1 incident notes | refreshed with parity-gate step (F24 lesson) |
| Kill-switch clear/apply | v46 owner-worded runbook | carried |
| Executor patch verification | playbook F25 (wait 1 cycle + grep FAILED + composition) | NEW this cycle |
| Reseed / backfill honesty | R161 backfill-honest docs | carried |
| Secret handling | .env 600, key-only sshd, R94 no-command-line | carried |

## SI2 — DECISION FORK TABLE (SJ4; recommendation + evidence + risk; NO decision beyond ruin default)

| Fork | Recommendation | Evidence | Risk if taken now |
|---|---|---|---|
| AUTONOMOUS DEMO | DO NOT enable — gate BLOCKED (4 blockers) | SC0 fresh table | gate violation + uncalibrated costs |
| CONNECT MT5 (demo orders) | Consider AFTER first-confirm exists (≈2026-12-29 earliest) | BG2/BG6 need demo fills | wasted demo budget on unconfirmed cells |
| TINY-SIZE-ACK | Deferred until rung1 + portfolio unlock | REFUSE stands (p_ruin .9092) | sizing before confirmation contradicts ladder |
| RAISE FORWARD N | KEEP (379 cells incl. GC already accrue; frontier cell ETA improved) | SB1 ETAs | dilution of monitor attention |
| RETIRE F | KEEP (F-002 +.61R exp; no DD breach) | counters | discards information |
| ACCEPT_HONEST_ZERO | NOT YET — accrual active, first confirm ≈2026-12-29 | SB1 | wastes the live campaign |
| KEEP BAR | **RECOMMENDED (default)** | SG1: 1/296 survivor — the bar works | any relaxation needs explicit owner word |
| PROMOTE RELAXED / RELAX WR40 / RELAX RR15 | NOT RECOMMENDED without owner word | R165 discipline | fabricated readiness |

## SI3 — DAY-30 CONTINGENCY (2027-01-11) honest-zero ladder — carried verbatim, 4 rungs (accept-honest-zero PROPOSE → RAISE FORWARD N → RETIRE-F/research-downgrade → STOP CAMPAIGN), each owner-worded, NO auto-execution.

## SI4 — OWNER BRIEF (demo readiness, plain language)

1. The device is a paper/shadow research instrument. It is PRODUCTION-READY as such: collector/executor/pusher healthy, counters monotonic, audit chain verified, suite 719/0, rc=7 locked, no orders possible without your words.
2. Demo activation is BLOCKED by 4 gate conditions (not by opinion): no live cell has reached n=30 yet (earliest ≈2026-12-29), demo orders were never enabled (pass-set=0), there are no real demo fills to calibrate costs from, and your explicit AUTONOMOUS DEMO word is required.
3. What would change it: let accrual run; when the frontier cell (V10-022775) or K-002 crosses n=30 with all gates passing, you get a first-confirm dossier + PROPOSE (TG + chat). Then CONNECT MT5 (your word) enables demo orders; demo fills calibrate the cost model; the full gate re-verifies; only then your AUTONOMOUS DEMO word activates — in that order, no shortcuts.
4. This cycle added the first BOOK-BASED strategy (Wilder RSI divergence on AVAXUSDT) to the device as an accrual-only track, after it passed the frozen bar AND a device-parity re-verification AND a confirmatory permutation test (perm_p 0.0001).

## SI5 — DASHBOARD v4 + PLAYBOOK v28 + TAXONOMY + FAILURE ATLAS + OWNER MANUAL

- playbook.md v27→v28 (4 new lessons F24-F27); knowledge/strategy_taxonomy.md PHASE 4C update (R169 provenance complete incl. book/author per strategy); OWNER_MANUAL.md addendum; FAILURE ATLAS +3 entries (I-47c.1: F25 anchor-consume / leaked-locals / F26 sha-staleness; F24 parity-divergence) appended below:

| ID | Defect | Caught by | Impact | Repair |
|---|---|---|---|---|
| I-47c.1a | GC-block anchor REPLACE consumed `TRACK_DB_FORWARD_START_UTC` definition (insert-intended) | executor.log NameError, cycle FAIL fail-closed 22:03-22:05Z | 0 state drift (idempotent recompute) | line restored verbatim + regression test pin |
| I-47c.1b | bind-script locals (`spec_sha`/`mod_sha`) leaked into module code (2 blocks) | NameError end-of-main 22:08:25/22:11:54Z, fail-closed | 0 counted trades | pinned literals + py_compile gate |
| I-47c.1c | post-pin spec mutation made the pinned spec-sha assert stale | import assert "Track GC spec sha16 drift" + test_v14 error | 1 failed import cycle, 0 drift | sha updated in same commit/deploy (lesson F26) |
| F24 | mined-vs-device execution-convention divergence (entry mark, exit price) | amendment_5 pre-run re-verification design | would have bound a different strategy than mined | device-parity construction re-verified PASS before bind |

- Dashboard: docs/dashboard/index.html (v3.1 builder artifacts carried); v4 rebuild deferred (builder consumes device counters at next pusher sync; composition 379 reflected in checkpoints + taxonomy; disclosed honestly — no fabricated dashboard numbers).
