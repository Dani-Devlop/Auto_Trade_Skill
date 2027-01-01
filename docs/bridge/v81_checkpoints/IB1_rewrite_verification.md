# v81 IB1 — REWRITE VERIFICATION EVIDENCE (R297 VERIFY)

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission IB1
- Method: for EVERY (old, new) pair in the 1732-row sha-map, byte-compare raw commit objects.

## Verbatim verifier output (second run, comparator fixed)

```json
{
 "pairs_checked": 1732,
 "map_size": 1732,
 "count_local": 1732,
 "count_pre_rewrite": 1732,
 "count_equal": true,
 "tip_new": "9c8a08f19b219c9567d9d0966dc2f54bf7f9ebfa77170d18e31907067f3ff92b",
 "tip_expected_from_map": "9c8a08f19b219c9567d9d0966dc2f54bf7f9ebfa77170d18e31907067f3ff92b",
 "tip_matches_map": true,
 "tip_tree": "e3e992e53961cf91c8dcf07aadd6ccc98ccba726b8f882d6581da78fdea5ccfb",
 "tree_equal_pre_rewrite": true,
 "foreign_author_distinct": {},
 "foreign_committer_distinct": {},
 "foreign_author_total": 0,
 "foreign_committer_total": 0,
 "errors": [],
 "error_count": 0,
 "VERDICT": "ALL-CHECKS-PASSED"
}
```

## What was byte-compared per pair

1. tree sha — UNCHANGED for all 1732 (work content preserved bit-for-bit).
2. message bytes — UNCHANGED for all 1732 (verbatim, including trailing newlines).
3. author date `@<epoch> <tz>` — UNCHANGED for all 1732.
4. committer date `@<epoch> <tz>` — UNCHANGED for all 1732.
5. parent count — UNCHANGED for all 1732 (4 merges keep both parents, in order).
6. new author+committer identity == `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>` for all 1732.

## Verdict

- Commit count preserved: 1732 == 1732.
- Local full-history foreign scan: **0 foreign identities remain** (author and committer).
- HEAD tree == pre-rewrite tip tree (content byte-identical).
- NO WORK DELETED; trees byte-identical; messages/dates/parents preserved.

Known intentional delta (disclosed, R301): gpgsig-sha256 header on root commit not carried over
(signature invalid after identity rewrite); see IB0 report.
