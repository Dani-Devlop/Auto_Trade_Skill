# v39.1 Checkpoint 08 — AF1 PATH AUDIT + AF2 FEATURE-MERGE INTEGRITY (R35)

Generated: 2026-12-18. Owner word: AUTHORIZE SYSTEMATIC FIXES. PASS SET=0. No orders.

## AF1 — path-resolution audit (commit a2a5ee7)

- Central resolver `scripts/paths_v39.py` (script-location repo_root; ATS_STATE_ROOT /
  ATS_FETCH_ROOT env overrides; sandbox guard; assert_no_strays helper).
- Patched the 2 remaining sandbox-ROOT strays (v28_d6_stress.py, v34_z2_mine.py).
- Regression suite `tests/test_paths_v39.py`: **7/7 PASS** (cwd-independence, env overrides,
  12 device pipeline scripts verified free of sandbox paths, paths_v39 = sole sanctioned default
  site, P1 + dashboard v37/v38 script-location fixes carried).

## AF2 — feature-merge integrity audit + regression suite (R35: MUST PASS → **17/17 PASS**)

Three REAL findings, all fixed verbatim with impact disclosure:

1. **Funding ms-vs-s (live-proven bug)**: CostEngine loaded funding feed stamps as epoch
   MILLISECONDS while engine bar ts are SECONDS → bisect windows empty → funding_cost_frac
   returned 0.0 for every real trade and FGATE never saw an entry (proof: 22 positive-pay
   entries in a 7d BTC window; engine returned 0.0). FIX: unit-adaptive normalization at load
   (`t//1000 if >1e11`). Post-fix cost = 0.00189 (nonzero ✓). **Counted impact ZERO** — no
   counted crypto cell exists (A/E/F/G/K/H34/L2/M/N/P/R are metals+FX); Track C research
   metrics shift conservatively (costs now real). I34 historical funding legs and O6 (FGATE on a
   metal base = missing-funding drop by registered semantics, n=0) disclosed; their research
   verdicts stand as recorded with this disclosure attached.
2. **COT degenerate zero-fill rows + duplicate dates (live-proven bug)**: the forward feed emits
   degenerate rows (net==0 AND long==0 AND short==0; 6 XAG + 11 XAU 2026 rows) and repeats dates;
   the merge's seen-set was not updated per addition → duplicate dates → bisect_right landed on
   the net=0 twin → trailing-52w z contaminated for those weeks. FIX in merged_cot_file: skip
   degenerate zero-fills + keep seen updated per addition. **Span-proven impact: the 2024-25
   overlap is CLEAN (0 dups; XAG 0 zeros; XAU 1 legacy zero) → AE1 delta=0 conclusion and all
   historical COT-gated verdicts UNAFFECTED (re-certified below). The contamination was
   forward-z-only (2026 rows) and no counted trades exist on those weeks (Track N n=0).**
3. **AE1 sync correction (honest ledger, v38 B-correction style)**: AE1 synced the battery panel
   to the forward merge — which at that moment carried the degenerate rows. AF2 rebuilt BOTH
   panels from the clean pre-AE1 base (5af816d) + the fixed merge: XAG 155 rows (0 dups, 0 zeros,
   last 2026-12-14), XAU 155 rows (0 dups, only the disclosed legacy 2025-12-30 zero, last
   2026-12-14); 2024-25 spans byte-identical to pre-AE1 (diffs=0 both metals). Device-side
   executor merge fix deploys with the end-of-phase refresh; the device merged panel regenerates
   on the first post-refresh cycle.

## Re-certification of AE1 on the repaired panel

M7/TrackN stale n=110 PF 5.3889 / fresh n=110 PF 5.3889 (delta 0, repro True);
O5 stale n=121 PF 4.999 / fresh identical (delta 0, repro True). Conclusion unchanged.

## Regression suites (R35 gate)

- tests/test_merge_integrity_v39.py: **17/17 PASS** (COT map, no-inverted-map, recency,
  keys/sort/no-dup/no-degenerate, funding seconds + nonzero cost + bisect hits, UTC session math,
  no localtime, bridge gmt-offset reporting, bar monotonicity + magnitude, loader dedupe,
  context store, registered missing-data semantics for FGATE/CGATE).
- tests/test_paths_v39.py: 7/7 PASS (AF1).

Both suites are wired into AG3 selfcheck expansion. Server UTC+2: measured+reported by the EA
(server_gmt_offset_s = TimeGMT()-TimeCurrent()), never assumed; session features use UTC epoch
math only (grep-verified).
