# v81 IB0 — BACKUP BUNDLE + REWRITE PROCEDURE + SHA-MANIFEST

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission IB0
- Executed (UTC): 2027-01-01 ~15:3xZ

## Pre-rewrite state (recorded before any mutation)

- pre_tip: `81f117287e73a1bc2ea3e4c591dfdda62b5a3c553152d5634230831825de7b86`
- pre_tree (tip tree): `e3e992e53961cf91c8dcf07aadd6ccc98ccba726b8f882d6581da78fdea5ccfb`
- commit count: **1732** (incl. IA0+IA1 checkpoint commits, both authored TRUE)
- object format: sha256

## Backup (created BEFORE rewrite)

- Bundle: `/home/z/my-project/rewrite_ws/backup/v81_pre_rewrite_full.bundle` (96,280,021 bytes)
- `git bundle create --all` + `git bundle verify` => "The bundle records a complete history." / "hash algorithm: sha256"
- Full identity inventory JSON + foreign-commit list also retained in workspace.

## Method (R297 SHA-256-safe plumbing replay)

1. `git rev-list --reverse --topo-order main` => 1732 commits, parents strictly before children (handles the 4 merges).
2. Per commit, from the RAW object (`git cat-file commit`): parse tree, parents (order preserved), author line, committer line, message bytes (everything after first blank line).
3. Rebuild with `git commit-tree <tree> -p <new_parent>... -F <msgfile>` under env
   `GIT_AUTHOR_NAME/EMAIL` + `GIT_COMMITTER_NAME/EMAIL` = TRUE identity, with
   `GIT_AUTHOR_DATE` / `GIT_COMMITTER_DATE` = original raw `@<epoch> <tz>` (dates preserved exactly).
   Message passed via file (commit-tree does no cleanup) — byte-preserved.
4. Ref swap: `git update-ref refs/heads/main <new_tip> <pre_tip>` (atomic, old-value checked), then `git reset --hard main` (worktree no-op: tree identical).
5. ONLY identity fields changed. Header exception, disclosed: the single `gpgsig-sha256` header
   (root commit `67d578a18b4e37cc379ef2f66cf3e541ed0ca611e495e65939f26221d07ee4ee`, GitHub web-flow
   signature) is NOT carried over by commit-tree; a signature over identity fields would be invalid
   after rewrite anyway. No other header types existed (inventory scan: gpgsig/encoding/mergetag).

## SHA-manifest

- `v81_sha_map.csv` (1733 lines = header + 1732 old_sha,new_sha rows, topo order) committed next to this report.
- Raw JSON map (with pre/post tip+tree and dropped-headers log) retained in workspace artifact `v81_sha_map.json`.

## Result

- post_tip: `9c8a08f19b219c9567d9d0966dc2f54bf7f9ebfa77170d18e31907067f3ff92b`
- HEAD tree after rewrite: `e3e992e5...` == pre_tree (IDENTICAL)
- count: 1732 -> 1732 (PRESERVED)

## Verifier transparency note

First verification run reported 44 ADATE/CDATE flags. Root cause was a BUG IN THE VERIFIER's date
comparator (`split(b" >")` never splits an ident line, so it compared whole identity lines) — it
flagged exactly the 22 foreign commits whose identity legitimately changed. Trees, messages, parent
counts were clean in that same run. Comparator fixed to compare `@<epoch> <tz>` tails via regex;
second run: 0 errors (see IB1 report). The rewrite itself was never touched.
