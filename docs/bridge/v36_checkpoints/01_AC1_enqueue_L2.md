# v36 AC1 — ENQUEUE TRACK L2 (verbatim record)

Owner word: "ENQUEUE TRACK L2" (v36 message, effective this phase). Terms per
docs/preregistration/trackL2_htfalign_v35.md (frozen constants, gate evidence PF 1.9390
n=147 / DD 3.63% / cost2x 1.8674 / shuffle 1.6464<1.9390 / p_t 0.001486 / BH-reject in
the declared 24-trial family).

## Implementation (patch-1 afeb108, bind b01b096)

- Executor: TRACKL2-001-HTF-XAUUSD = registry entry V10-017853 copied VERBATIM, ONLY the
  id changed; overlay `_track_l2_h1_slope_ok`: keep trade iff sign(EMA50 slope of H1
  close at entry ts) == +1 (long side), searchsorted alignment identical to HTF feature
  f4 of v32/v34; missing/short H1 context = NOT confirmed (trade dropped; conservative
  reading of "require slope==+1"). Entry-side only (R15); exits unchanged; costs
  unchanged (v10 CostEngine). No learned weights (rule overlay, constants frozen).
- Own counter track_l2_trades_forward + track_l2_cells_forward + track_l2_bound_utc +
  track_l2_note; own forward_start lesson-26 mechanical bind; never retroactive; never
  summed with historical 8,125,655; FULL B6 bar + n>=30/cell + C3 PBO + P1 SPRT
  (bounds +3.466/-1.585, min-n30, DD-breach=reject, sigma default 3.0) UNCHANGED.
- select_scenarios: meta["track_l2"], seen-guard prevents double-count with A-017853
  (different id; A cell unchanged without overlay).

## Bind observation (lesson-26, verbatim)

refresh-1 completed 21:35:06Z (27/27 markers OK, tarball sha
54200c13a21076849c36694502ccd53a664b0c95d8952fc5c39678ee3275a3ec, exact-PID kills clean,
no survivors/respawn, prev preserved at /root/ats_prev_v36).

First post-patch executor cycle (verbatim device executor.log):

```
2026-12-17T21:35:08Z v14 executor: 51 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / C 18), forward_start=2026-12-12T16:53:54Z, warmup=600, f_bound=2026-12-17T09:32:37Z, g_bound=2026-12-17T13:13:52Z, k_bound=2026-12-17T20:15:24Z, h34_bound=2026-12-17T20:15:24Z, l2_bound=UNBOUND
```

-> TRACK_L2_FORWARD_START_UTC = "2026-12-17T21:35:08Z" committed (b01b096), refresh-2
21:37:20Z. Final state verified: 53 scenarios (post-AC2), l2_bound set, L2 ledger live
(0 trades at fetch 21:56:02Z — no qualifying signal since bind; accrual = live).

## Supporting updates (same commits)

tg daily L2 line; alerts counted-ids + sigma 3.0 (p1 default class); z7 TRACKL2-
prefix + L2 track entry; P1 sequential track_l2 membership (before FAMS catch);
dashboard L2 table + accrued card; integrity v36 (L2 authority/bind/51->53 count);
refresh markers l2_* (all OK on both refreshes).
