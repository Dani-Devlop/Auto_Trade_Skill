# AB2 — PARITY miner==executor
- Status: DONE (carried + verified this cycle)
- RB4 carried verbatim: DA keep switched to the RB0 corrected module (v561_families_e_completed sha16 7b48f1d579f9c877); fe54.fam_cond no longer called; 14 parity pins.
- TY/TZ parity BY CONSTRUCTION: executor keep functions call the SAME predicate modules the miners ran (v543_families_z eabb3db61a62c224; v561_families_y 9aecea2d0d1b6309) with sha16 asserts at spec load — module drift fails closed.
- Device-side proof: test subset incl test_v561_completed_bar + test_v561_rb3_rb4_bind + test_v55_ab1_bind_tracky -> 79/0 on device.
- Fresh-clone suite: 839 passed / 20 env-failed (pre-existing HEAD data-availability gaps — historical series not committed to repo; baseline diff proves ZERO regressions from the bind; RK1 851/0 was on a stateful sandbox — disclosed verbatim).
