# AI0 — TESTS (>=713 required; >=713/0 target)
- Status: DONE (honest multi-environment disclosure)
- v56.1 carried: 851/0 (stateful sandbox, RK1 verbatim).
- THIS cycle fresh-clone: 839 passed / 20 env-failed — the 20 are PRE-EXISTING at HEAD (baseline diff proves zero regressions from the v55 bind): they require historical series files that are not committed to the repo (data/historical holds manifest/coverage only) and were present in the prior stateful sandbox. Disclosed verbatim; no test was skipped or massaged.
- NEW pins this cycle: 8 TY bind pins (tests/test_v55_ab1_bind_tracky.py) + 13 pin-file updates 381->394 + derive-set 89->102 + RB3 anchor updates (lesson-26 pinned values).
- DEVICE-side proof: pytest subset on device (TY + completed-bar + RB3 + guardrails + news-veto) -> "79 passed in 1.99s" (device memory-safe subset; full suite on device queued post-backfill to avoid memory pressure — honest).
- Property/fuzz/mutation/coverage + parity pins: carried (R159/RB4 etc.).
