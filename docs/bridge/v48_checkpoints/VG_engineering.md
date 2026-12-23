# VG ENGINEERING/OBS/KNOWLEDGE/RUBRIC/PUSH-GATE/DECISION — v48 cycle-1

## VG1 TESTS (R117) — 617 passed / 0 failed (canonical scoping: 2 standalone
scripts excluded verbatim: tests/test_merge_integrity_v39.py,
tests/test_paths_v39.py). Count path: sandbox pytest (R101).
- NEW: tests/test_v48_aj_bind.py (7 pins: AJ spec sha16 + mechanical ids +
  survivor gates + bind-pin constant verbatim + builder/assembly/counters in
  executor + AK spec INERT pin + K1 mining honesty + VE2 violation disclosure).
- Composition pins moved WITH owner-worded changes (R10-compliant): 244->250
  (AJ bind, 10 files), C-track 18->16 (verbatim executor.log "C 16"),
  test_v471_trackaj UNBOUND pin -> BOUND pin (deploy B verbatim ts).
- TEST-ISOLATION FIX (real defect, disclosed): legacy tests mutate
  v14x.FWD/v14c.* to tmp roots without teardown -> subsequent select_scenarios
  tests fail-open re-select the 3 DD-breach retired cells (253 != 250). Fixed
  via tests/conftest.py autouse restore-before+after (pure test hygiene; no
  production behavior change). Legacy sub-package paths (onboarding/,
  risk-manager/, execution/) added to sys.path for collection.

## VG2 DETERMINISM/PARITY
- AJ keep-rule delegates to the SAME v471_families.fam_cond the miner ran
  (parity by construction; test_v471_trackaj GREEN). AK spec pinned INERT
  (test_v48_aj_bind). K1 miner: shuffle seed 1234 frozen; boot determinism
  carried (default_rng(7) parity test GREEN).

## VG3 PERF/MEMORY (R116)
- Executor cycle_s ~72s at 250 scenarios (was ~60s at 241; delta +12s for 9 AJ
  cells + filter evaluations — disclosed; budget OK).
- Device children RSS sampled this cycle: collector 1h24 cpu steady, executor
  --once short-lived, pusher 300s cycle; no OOM events; cgroup ~1GB respected.

## VG4 DASHBOARD + SLO + RUNBOOK
- Dashboard rebuilt via scripts/v36k_dashboard_build.py (artifact refreshed);
  SLO + incident runbook carried (v47.1 UJ); v48 status pages reference v48
  checkpoints (push-heal, AJ bind, scrub, VE).

## VG5 PLAYBOOK V23 + KNOWLEDGE TAXONOMY (R119)
- New lessons (v23 addendum): L27 push-credential loss = silent non-fast-forward
  mimicry (push failures are NOT always lineage; check auth FIRST); L28 context
  files are part of the boot-critical state set (DR reseed must re-fetch ALL
  context pairs; per-symbol repair needed this cycle); L29 prereg-sequencing is
  a HARD gate (VE2 violation => run void; commit-before-run is checkable).
- Taxonomy (R119 provenance): AJ=J-series (book-anchored families, v47.1 UG1);
  AK=K-series (16 families, v48 VE1); portfolio/risk=science-lib canonical;
  every staged cell carries spec sha16 + prereg sha16 provenance.

## VG6 RUBRIC HONEST (R89) — v48_rubric.json (evidence-backed deltas; no
  device-credit for unverified claims; negatives included).

## VG7 PUSH GATE (R93) — proof at cycle end: device HEAD == origin HEAD
  (<10 min freshness), pusher cycle healthy (post-heal), audit chain verified
  seq 0..92+.

## VG8 DAY-30 CONTINGENCY (2027-01-11) + DECISION FORKS
- Carried verbatim from v47.1 UJ: ruin-default remains the only autonomous
  decision; all other forks await owner words. No decisions beyond defaults.
