# v81 IDENTITY PURGE — FINAL REPORT (PHASE 11A)

- Executed (UTC): 2027-01-01 15:10–16:0xZ
- Workspace: fresh full clone of `Dani-Devlop/Auto_Trade_Skill` (branch main, object format **sha256** re-verified)
- Verdict: **FOREIGN==0 on origin/main; work preserved bit-for-bit; device resynced; permanent guard shipped.**

## 1. Gate and baseline (R296)

- NEW token `GET /user` => login `Dani-Devlop`, id `214831379` (scopes: repo, workflow). TRUE identity authoritative from API: `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>`. Any-mismatch-abort condition never triggered.
- Full-history inventory (verbatim, in `IA0_identity_inventory.md`): 1730 original commits; 4 distinct identities; foreign = 22 author-side / 22 committer-side:
  - `Z User <z@container>` x16 — sandbox container default (root cause: fresh sandbox clones committed without identity; sandbox global git config WAS `Z User / z@container`, observed and fixed this phase);
  - `Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com>` x5 — typo-id lookalike (real id is 214831379);
  - `Dani <daniel841384@gmail.com>` (author) + `GitHub <noreply@github.com>` (committer) x1 — repo-initial web-flow commit (root `67d578a1`, carried the only `gpgsig-sha256`).

## 2. Rewrite (R297) and verification (IB0/IB1)

- Backup first: `v81_pre_rewrite_full.bundle` 96,280,021 bytes, `git bundle verify` complete-history/sha256. sha-map `v81_sha_map.csv` (1732 rows) committed at `757e842d`.
- Method: plumbing replay — `git commit-tree` per commit in `--reverse --topo-order`, preserving tree shas, message bytes, author/committer `@<epoch> <tz>` dates, parent structure (4 merges). Only identity fields changed. Root commit's `gpgsig-sha256` header not carried over (signature invalid after identity rewrite; disclosed).
- Byte-verification ALL-CHECKS-PASSED (1732/1732 pairs): trees identical, messages identical, dates identical, parent counts identical, foreign==0, count 1732==1732, HEAD tree == pre-rewrite tree `e3e992e5...`.
- Transparency: first verify run flagged 44 dates — root-caused to a bug in the VERIFIER's comparator (split on `b" >"` never splits; it compared whole ident lines, flagging exactly the 22 legitimately-changed foreign commits). Comparator fixed; rewrite itself untouched. Disclosed in IB0.

## 3. Push and server-side proof (IC0/IC1)

- Secret-scan CLEAN (canonical `scripts/secret_scan.py`: 3248 tracked files; plus exact NEW-token grep: zero matches; token never printed/committed/echoed).
- ONE `git push --force-with-lease origin main` accepted FIRST TRY (`81f11728...757e842d forced update`); no branch-protection block.
- Server-side content-identity proof: remote commit `9c8a08f1` (rewritten pre-evidence tip) tree = `e3e992e5...` == pre-rewrite tip tree.
- API paginated FULL-history scan (18 pages): 1734 commits; `author.login == committer.login == "Dani-Devlop"` and emails == TRUE on ALL; **foreign == 0 verbatim**; local sha-set == API sha-set (exact).

## 4. Device resync + permanent guard (ID0/ID1)

- Device `fetch + reset --hard` to rewritten origin; `/root/forward_state` untracked state preserved; ledger rows restored by union-append (audit `seq 173 FINAL_v79_2_cycle1` row +1 => 174 lines — zero-delete chain intact; universe ledger +1009 unique rows => 3410; enqueue +9 => 39; zero unique rows lost; duplicate physical lines deduped, disclosed).
- Device credential root-cause found and fixed: `/root/.git-credentials` EMPTY + old token 401 (explains 26h of no device pushes). NEW token installed device-side (600). Owner MUST rotate after cycle (R301).
- Device commit `a69b94ba` pushed and API-verified TRUE (author.login + committer.login = Dani-Devlop).
- R300 permanent guard shipped (`73459904`): `scripts/ats_identity_guard.py` (strict reject / fix-to-TRUE / foreign blocklist verbatim), `scripts/clone_bootstrap.sh` (every fresh clone), pusher invokes guard BEFORE commit loop (exit 7 fail-closed), 9 regression pins — suite 14 passed incl. README banner pin. Device guard deployed; `identity OK` logged.
- R299 "next pusher commit API-verified" status at report time: pusher resumed (PID 1701, every 300s) and origin==device fresh; no whitelisted-artifact change had occurred yet by 16:0xZ, so the first pusher-ORIGINATED checkpoint commit is pending artifact change; the device push path itself is already API-proven via `a69b94ba`. Guard + explicit TRUE `-c` constants make a foreign pusher commit impossible (fail-closed).

## 5. Disclosures (R301 — verbatim, no secrets)

- Operational addendum (transparency): the first guarded pusher instance (PID 1701) showed a log gap after 15:41:46Z (likely a hung fetch with no timeout); a second instance was launched at 15:45:30Z which fetched/FF'd the device to `91824d14`. The overlap window was ~1 minute with zero commits from either instance; PID 1701 was then killed — exactly ONE pusher (PID 2891) remains running. Subsequent cycles healthy (`PUSH-GATE FRESH origin==device 91824d14` at 15:50:35Z).
- **Old rewritten SHAs may remain reachable on GitHub** by direct sha URL (events/cache/forks) until GitHub GC. The full old->new mapping is in `docs/bridge/v81_checkpoints/v81_sha_map.csv` (1732 rows, committed). Key old tips: `4fa0b627...` (pre-v81 tip), `81f11728...` (pre-rewrite tip), root `67d578a1...` — all now superseded by the rewritten chain (`9c8a08f1...` etc.).
- Historical documents referencing old SHAs are intentionally NOT edited (audit content is historical; the sha-map artifact is the canonical translation).
- **GitHub Support purge-request template** for the owner: `GITHUB_SUPPORT_PURGE_REQUEST_TEMPLATE.md` (optional; submit only if owner wants cache eviction of old SHAs).
- **Token hygiene (recommended owner actions):** revoke ALL old PATs (the dead device token already 401s; any others should be audited), and **ROTATE the NEW token after this cycle**, then re-issue to device `.env` (device currently holds the NEW token in `/root/.git-credentials` + `/root/ats/.env`, both chmod 600). Sandbox `.env` holds it too (600, gitignored).
- This phase used NO scheduled tasks (R97); LIVE rc=7 untouched; no device restarts; watchers untouched; counters untouched (fwd_demo=0, smoke_tests=0, historical replays never summed).

## 6. Before/after (owner-facing summary)

| metric | BEFORE | AFTER |
|---|---|---|
| distinct author identities | 4 (1 TRUE + 3 foreign) | **1 (TRUE only)** |
| distinct committer identities | 4 (1 TRUE + 3 foreign) | **1 (TRUE only)** |
| foreign commits | 22 / 22 (author/committer) | **0 / 0** (API full scan) |
| commit count | 1732 (at rewrite) | 1734 (incl. v81 evidence commits) |
| tip tree vs pre-rewrite | — | byte-identical (`e3e992e5`) |
| work deleted | — | NONE (bundle backup + sha-map retained) |
| recurrence protection | none | R300 guard + bootstrap + pins (fail-closed) |

## 7. Audit

- Canonical automator append `FINAL_v81_identity_purge` (taxonomy-enforced, secret-scrubbed, chain-verified) — see ledger `data/forward/audit/v36k_ledger.jsonl` seq after this report; chain verified by the automator post-append.
