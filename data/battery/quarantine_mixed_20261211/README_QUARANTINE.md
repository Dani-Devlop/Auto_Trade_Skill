# QUARANTINE — mixed-generation Phase 2B artifacts (2026-12-11)

Found at START VALIDATION recovery (recycle #5 hit mid-run on 2026-12-10
~17:16 UTC, before B8 commit): the workspace held artifacts from MORE THAN
ONE battery generation and NO single consistent set:

- battery_report.json (15:41 UTC) + docs/reports/phase2b_*.md +
  Learned4BookAfterBackTest.md (15:45 UTC) claim stage1_cells=2321,
  stage2_cells=724, real=725,565, perturbation=2,863,226, MC paths=2000.
- cells1.jsonl (16:15 UTC) / cells2.jsonl (16:15 UTC) on disk hold
  2064 + 504 lines summing n=3,767,446 — they do NOT match the report,
  and survivors.json (15:27) predates them.
- data/battery/trades/*.npy (pooled trade arrays backing the report's
  WR/PF/DD per survivor) were gitignored and LOST with the recycle.
- data/universe/*.csv.gz raw price data were gitignored and LOST; the
  surviving coverage_table.csv listed truncated series (e.g. BTCUSDT 5m
  = 6,000 rows) while cells ran on full repaired series (218,880 rows) —
  i.e. coverage table and cells came from different data generations.

Per the honesty contract (every number traces to artifact path + run id +
sha256) NO number from this mixed state could be certified. Resolution:
deterministic full re-run of the Phase 2B pipeline (B1 registry, B2
universe re-download, B3 stage1+stage2, B4 gates + perturbation, B5
after-file, B6/B7 checks) with a single consistent artifact generation.
These files are preserved VERBATIM for the audit trail only. Do not cite
their numbers anywhere.
