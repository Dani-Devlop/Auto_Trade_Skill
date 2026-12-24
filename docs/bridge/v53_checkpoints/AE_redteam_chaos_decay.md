# v53 AE1-AE5 — RED-TEAM/CHAOS/DECAY + DATA/REPRO + BROKER + INVENTORY

- **AE1 red-team incl backfill guards**: (a) LOOKAHEAD probe over 80,257 rows of the backfill-touched files:
  6 flagged rows at ts 14:30Z — ROOT-CAUSED as live-collector appends AFTER the 14:18:02Z backfill instant
  (file-level attribution false positive; the backfill's OWN rows are all ≤ fetch instant — R48 closed-aligned
  guard held); (b) ALIGNMENT probe: 28 non-aligned rows in yah_SPXUSD_h1_context at ts 2025-12-27 — PRE-EXISTING
  v51-upload rows (BEFORE the AA1 window start 2025-12-28; AA1's own appends are 100% aligned); (c) POISON
  probe: fabricated malformed store file → loader REJECTS (returns None, verbatim); (d) R48 guard + dedup +
  provenance sha256 all held. Guards REJECT; findings disclosed verbatim.
- **AE2 chaos drill (v53)**: executor child killed mid-stream → pipeline respawn → next cycle 15:00:56Z ran
  338 scenarios; **counters.json md5 IDENTICAL before/after (de64fb2d…)** — idempotent recompute byte-proof.
  Carried: 6 real kill/restart drills counters-intact (v52.1 ZF2). No OOM (host 393GB, container fine);
  binds survived (cs_bound pinned through the drill).
- **AE3 decay monitor**: armed, LIVE-CROSS-ONLY (R135-adjacent carried rule); no decay crosses this cycle;
  pre-reg decay-retirement machinery unchanged; LIFECYCLE LEDGER: CS ACTIVE (bound 14:01:14Z), AS/AT/AU ACTIVE
  (11:05:24Z), C V10-019296/V10-022762 RETIRED (R99 frozen), K-001 RETIRED (R107).
- **AE4 data integrity + repro**: AF5 coverage over 57 store symbol/tfs: gaps=1 alerts=1 (JPXJPY m15 tail
  8.5h — ^N225 session sparsity + poll cadence; disclosed; self-heals); backfill provenance per-file sha256;
  tz = UTC epoch everywhere (Yahoo d1 session-open semantics carried + disclosed); survivorship: dedup by
  strict-increase at load; repro: the executor recomputes byte-identically (chaos md5 proof). BROKER REALISM:
  MT5 DATA-ONLY (EA bridge contract unchanged; demo orders remain disabled without CONNECT MT5 word);
  LIVE SAFEGUARDS locked (rc=7; no live path in the process at all).
- **AE5 model inventory**: v52.1 ZF5 inventory + v53 entries: Track CS (18 cells, bind 14:01:14Z, spec
  8f0bb143e9fe5843, fam_cond module 7063dcdb844f4644), AS/AT/AU binds 11:05:24Z, executor hotfix chain
  (4 calibrations, tests-before-deploy, backups pre_v53aa1[a-e]), watchdog/supervisord unchanged, log rotation
  + disk quota (cells live tail 18.9MB < 100MB budget; repo pack gc.auto disabled — manual repack deferred).
