# v65 SF0-SF5 + SG0-SG1 — INTEGRITY, PORTFOLIO, RED-TEAM, FORKS, CONTINGENCY

## SF0 — tests ≥885/0 + new pins (DONE)

- Canonical suite: **885 passed, 0 failed (279.63s, pytest 9.0.2, sandbox)** —
  the two standalone v39.1 scripts excluded per the standing v42 note
  (test_merge_integrity_v39.py, test_paths_v39.py carry module-level sys.exit;
  they run standalone in their own cycles).
- **NEW tests** `tests/test_v65_retarget.py` (5 items, ALL PASS):
  T1 evaluate() no-signal fail-closed contract on SYNTHETIC forward stores
  (bias plane LOADED asserted — the cycle's defect fix pinned);
  T2 A6 signal-emission contract (engine=v14_retarget / entry_ts / symbol /
  side / R3 tp=3*sl exact / completed_bar) with deterministic gate-passing
  monkeypatch; T3 parity() miner==executor byte-pin on synthetic stores;
  T4 EA pip formula pin (10*point iff digits in {3,5}); T5 poison-NaN/inf
  red-team (poisoned signal bar => NO signal, fail-closed).
- PERF: no OOM; the suite ran in 4m39s; the watch loop is O(1)/tick.

## SF1 — RUBRIC HONEST recompute (DONE)

`v321_rubric_2w.py` verbatim output: `{"post_total": 77.0, "components": 8,
"verdict": "77.0 UNCHANGED - below owner band by 3.0; single blocker OWNER
ROTATE"}`. R54 recompute-as-no-op — zero new counted evidence; NO inflation
(RUBRIC HONEST owner word held).

## SF2 — push gate + secret scan + audit chain (DONE)

- Push gate: every commit pushed rebase-first (`git pull --rebase -q origin
  main` before push; origin drift from the device pusher absorbed); latest
  HEADs verified after each push.
- SECRET SCAN: `secret scan: clean (2918 tracked files)` (scripts/secret_scan.py)
  — includes the new SA0 files (the ini placeholders contain no secret; the
  .env is device-only, never committed).
- AUDIT: chain-verified append performed at SG2 (v36k_audit.record; tail seq
  156 = v64_cycle1_final_stop, chained).

## SF3 — DOSSIER v12 (DONE)

docs/bridge/TRUST_DOSSIER_v12.md (supersedes v11): +signal-engine (R233
built/parity-pinned), +first-demo (SC0/SC1 unlock evidence, SC2 verbatim),
+learning (SD/SE frameworks live, honest zeros), + the two device defects,
+ owner-fork ledger refresh.

## SF4 — portfolio/risk refresh + CAPITAL locked (DONE, no-op refresh)

Device portfolio_v45.1-GB4 (generated 2026-12-20T08:39:03Z, mode demo,
BUILD-ONLY, r53_note "weights are a document until owner-authorized
demo/live"): **p_ruin_at_accepted_heat 0.802** at artifact generation; the
carry re-verifications (v58 FD1: p_dd>=15% 0.8603 DD-gate hard fail; later
recompute 0.9061) stand. REFUSE GOVERNING (pre-reg rule p_ruin<0.01 else
HONEST REFUSE). No new counted tracks this cycle => refresh = disclosed
no-op. CAPITAL LOCKED (no live anything; demo tiny-size only per TINY
-SIZE-ACK; counters fwd_demo=0 re-verified 20:13:51Z).

## SF5 — red-team + chaos (DONE)

- Red-team suite: tests/test_v49_we_redteam.py **5 passed** (lookahead /
  poison / stale / fake-news guards) — included in the canonical run.
- Poison probe on the NEW engine: T5 (NaN/inf at the signal bar => no signal).
- Stale-data guard: the runner's completed-bar check refused the stale store
  tail verbatim ("store tail=1798572600, expected 1798573500") — the stale
  -feed rejection works in production, not just in tests.
- CHAOS drill: the runner was killed mid-watch (pkill) => relaunched cleanly
  (new pid, state/dedup intact, no duplicate dispatch possible — A4 cap +
  entry_ts dedup independent of process lifetime). Disclosed: the pkill self
  -match trap (exit 255) hit twice; documented rule added (never combine
  pkill with the target name in one remote command).

## SG0 — FORK TABLE (evidence + risk; NO auto-decide)

| Fork word | Effect (evidence) | Risk if granted | Default |
|---|---|---|---|
| AUTONOMOUS_DEMO (GIVEN) | demo orders allowed under TINY cap; cycle-scoped unlock + re-lock (R232) | bounded: 0.01 lots, G1-G5+A1-A6+runner guards; daily-loss 3% + breaker | IN FORCE (this cycle honored it; 0 orders — no signal) |
| TINY-SIZE-ACK (GIVEN) | 0.01 cap double-enforced (client A3 + EA G3) | negligible | IN FORCE |
| SCALE_UP_ACK | 0.01 -> 0.05 after expectancy>0.5R @100 (SD2) | 5x size on an UNPROVEN live expectancy — RECOMMEND NOT until exit feed exists | HELD (dormant at n=0) |
| KEEP BAR (GIVEN) | promotion bar unchanged | none | IN FORCE |
| ACCEPT_HONEST_ZERO | accepts 0 forward accrual as the cycle result | none (documentation only) | available |
| STOP_CAMPAIGN | stops all processes | loses the watch window + forward accrual continuity | NOT executed |
| AUTHORIZE DATA BACKFILL scope-2 | backfill the OTHER pass-set cells' m15 (USDJPY/XAUUSD) + the counted-window hole | retroactive-accrual risk on the counted window (R114) — needs explicit owner wording on that segment | NOT executed (XAGUSD warmup-only done) |
| BRIDGE DEALS (new fork, proposed) | EA additive DEALS action => demo exit capture (R235 PnL/R) | EA recompile + re-attach risk (bridge restart) | PROPOSED, not executed |

## SG1 — DAY-30 CONTINGENCY (honest-zero ladder, carried + refreshed)

Reference day: cycle date +30 == 2027-01-28.
- Rung 0 (expected): fwd_demo stays 0 while the full validated rule's live
  cadence plays out (WA: 59 trades / 13.8 months OOS ≈ 1 per ~5.7 days per
  cell) => ZERO is the honest expectation, not a failure.
- Rung 1: if the runner/watch windows keep logging "signal pending" with
  dirr=0 AND the BL gate never passes by day-30 => retire-proposal review of
  the d1rng_ext regime assumption (owner decision; KEEP BAR unchanged).
- Rung 2: if fills exist but expectancy<0 after >=50 => RETIRE proposal
  verbatim (SD2; execution = owner).
- Rung 3: if fills exist and expectancy>0.5R @100 => SCALE proposal awaiting
  SCALE_UP_ACK (SD2; owner only).
- All rungs keep: counters exact/never-summed, KEEP BAR, no bar lowering,
  R97 (no cron — every future watch is a cycle-scoped process).
