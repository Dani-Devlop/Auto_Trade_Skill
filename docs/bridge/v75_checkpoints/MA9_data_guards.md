# MA9 DATA INTEGRITY PINS (v75) — 20261231T105853Z
- scripts/v75_data_guards.py: assert_completed_bar (R220), assert_monotonic_utc, no_lookahead_series+pin, tz_gap_report; DataGuardError fail-closed
- tests/test_v75_data_guards.py: 4 synthetic tests, py3.8-safe (device pytest output above in runner log; committed)
