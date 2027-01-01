# v81 IC1 — API PAGINATED FULL-HISTORY IDENTITY SCAN

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission IC1
- Executed (UTC): 2027-01-01 ~15:5xZ
- Method: GET /repos/Dani-Devlop/Auto_Trade_Skill/commits?per_page=100&page=N — ALL 18 pages walked (R298).

## Verbatim result

```json
{
 "api_commits_scanned": 1734,
 "local_commit_count": 1734,
 "sha_set_equal": true,
 "foreign_count": 0,
 "foreign_rows_verbatim": [],
 "pages": 18,
 "VERDICT": "FOREIGN==0 ALL-TRUE"
}
```

## Checks applied per commit (1734/1734)

- `author.login == "Dani-Devlop"` — TRUE for all; no nulls, no lookalikes (typo-id 214831979 GONE), no container defaults (Z User GONE).
- `committer.login == "Dani-Devlop"` — TRUE for all.
- `commit.author.email == "214831379+Dani-Devlop@users.noreply.github.com"` — TRUE for all.
- `commit.committer.email == "214831379+Dani-Devlop@users.noreply.github.com"` — TRUE for all.
- Local `rev-list main` (1734 shas) == API sha set (EXACT equality) — GitHub serves the rewritten history completely.

## History arithmetic (traceable)

1730 original commits + IA0 + IA1 checkpoint commits = 1732 pre-rewrite (ALL 1732 rewritten in IB0)
+ IB0/IB1 evidence commit `757e842d` + IC0 evidence commit `3fd46286` = **1734** = API count. Consistent.

## Before/after summary (owner-verified baseline vs now)

| metric | BEFORE (owner API report) | AFTER (this scan) |
|---|---|---|
| author.login | interleaved `null` (Z User sandbox default) + Dani-Devlop | `Dani-Devlop` on ALL 1734 |
| committer.login | interleaved non-TRUE | `Dani-Devlop` on ALL 1734 |
| foreign commits | 22 (authors) / 22 (committers) | **0 / 0** |
| work content | — | tree of rewritten tip == pre-rewrite tip tree `e3e992e5` (server-side verified, IC0) |

## Verdict

FOREIGN==0 verbatim. Work preserved. NO work deleted; NO fabrication.
