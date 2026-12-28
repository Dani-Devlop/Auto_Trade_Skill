# AB1 — ALL BINDS FORWARD-ONLY (Track TZ 10 + Track TY 13; lesson-26 CLOSED)
- Status: DONE
- Owner word: ALL BINDS. Composition 381 -> 394 (TZ 10 already wired v56.1 RB3; TY 13 wired THIS cycle).
- TY bind commit `7f117d3`: RB3-pattern fail-closed patch (backup -> anchors -> py_compile; 12/12 postcheck markers; spec sha16 + predicates module sha16 asserted at spec load; 8 NEW pins; 11 composition pin files moved 381->394 with owner-word provenance; derive-set pin 89->102).
- Lesson-26 CLOSED via pin commit `7176a53`: first post-patch device cycle observed VERBATIM in device executor.log:
  - `2026-12-28T18:02:16Z v14 executor: 394 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 / AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / AO 19 / AQ 1 / AS 18 / AT 2 / AU 1 / CS 18 / BE1 3 / DA 9 / DB 20 / GC 1 / TZ 10 / TY 13 / T 5 / T2 7 / U2 4 / C 16), forward_start=2026-12-12T16:53:54Z, ..., tz_bound=UNBOUND, ty_bound=UNBOUND`
  - TRACK_TZ_FORWARD_START_UTC = TRACK_TY_FORWARD_START_UTC = "2026-12-28T18:02:16Z" (pinned; R114 accrual-only from that instant).
  - Post-pin device cycle observed: `2026-12-28T18:10:19Z ... tz_bound=2026-12-28T18:02:16Z, ty_bound=2026-12-28T18:02:16Z`.
- Invariants: counters monotonic (track_tz/ty_trades_forward = 0 from pinned instant); kill armed (kill_switch_state.json in state); rc=7 LOCKED (zero order paths; forward_paper_trades is the A/B paper sim recomputation); never_summed intact.
- Honest transient: forward_paper_trades recomputed 8-9 during collector mid-backfill (bars incomplete); deterministic convergence expected post-backfill (collector backfilling gaps from the 4.07-day outage); disclosed, not fabricated.
