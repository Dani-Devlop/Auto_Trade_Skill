# v81 IA0 — IDENTITY INVENTORY (VERIFY + GATE)

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission IA0
- Executed (UTC): 2027-01-01 15:16:15Z
- Workspace: fresh full clone of https://github.com/Dani-Devlop/Auto_Trade_Skill.git (branch main)

## R296 token gate (PASSED)

- `GET /user` with NEW token => `login: Dani-Devlop`, `id: 214831379`, `type: User`. Scopes include `repo`, `workflow`.
- TRUE identity (authoritative, from API): `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>`
- Token NOT printed/committed; stored in sandbox `.env` (chmod 600, gitignored). OLD token unused this phase.

## Repository facts

- Object format: `sha256` (re-verified locally on fresh clone)
- Commits on main: **1730** (1 root, 4 merges)
- Tip at inventory time: `4fa0b627b181ac5da819d126c417667558a093092580ec4d16f2121b30217490`
- Refs on origin: single branch `main`, no tags (`git ls-remote --heads --tags`)
- .git size: 94M

## Distinct identities — AUTHORS (4 distinct)

| identity (verbatim) | count | first (UTC) | last (UTC) | example shas | TRUE? |
|---|---|---|---|---|---|
| `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>` | 1708 | 2026-12-05 20:18:50Z | 2026-12-31 18:27:07Z | `872541701252`, `743ade82e553`, `aaf5f17c0ee8` | YES |
| `Z User <z@container>` | 16 | 2026-12-07 17:05:37Z | 2027-01-01 07:25:49Z | `44663afe489e`, `f10b169176de`, `f766dd2e7123` | **NO — FOREIGN** |
| `Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com>` | 5 | 2026-12-15 23:58:29Z | 2026-12-16 00:09:46Z | `5cb4ab134cb8`, `cd5f7d9d2fda`, `813aa447f75c` | **NO — FOREIGN** |
| `Dani <daniel841384@gmail.com>` | 1 | 2026-12-05 15:09:51Z | 2026-12-05 15:09:51Z | `67d578a18b4e` | **NO — FOREIGN** |

## Distinct identities — COMMITTERS (4 distinct)

| identity (verbatim) | count | first (UTC) | last (UTC) | example shas | TRUE? |
|---|---|---|---|---|---|
| `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>` | 1708 | 2026-12-05 20:18:51Z | 2026-12-31 18:27:07Z | `872541701252`, `743ade82e553`, `aaf5f17c0ee8` | YES |
| `Z User <z@container>` | 16 | 2026-12-07 17:05:37Z | 2027-01-01 07:25:49Z | `44663afe489e`, `f10b169176de`, `f766dd2e7123` | **NO — FOREIGN** |
| `Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com>` | 5 | 2026-12-15 23:58:29Z | 2026-12-16 00:09:46Z | `5cb4ab134cb8`, `cd5f7d9d2fda`, `813aa447f75c` | **NO — FOREIGN** |
| `GitHub <noreply@github.com>` | 1 | 2026-12-05 15:09:51Z | 2026-12-05 15:09:51Z | `67d578a18b4e` | **NO — FOREIGN** |

## Foreign commits (any author/committer != TRUE) — 22 commits

Foreign identity counts: authors 22, committers 22 of 1730 commits.

| commit sha (SHA-256) | author | committer | author date | subject |
|---|---|---|---|---|
| `4fa0b627b181ac5da819d126c417667558a093092580ec4d16f2121b30217490` | Z User <z@container> | Z User <z@container> | 2027-01-01 07:25:49Z | v79.2 WF0/WF1/WF2/WG CYCLE-1 CLOSE: FINAL CANONICAL SUITE 978 passe... |
| `328892f9ed5b5f5c62965b2fa6eb2f557566c2a617442fb0e112eea92c481429` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:59:39Z | v79.2 WD LEARNING armed: n=0 honest (no fills yet => zero post-mort... |
| `ae511e3a275668c3fcacc333dc1d329c0376e3b21e51b726a88663235540b966` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:58:57Z | v79.2 WB SMOKE GATED-PENDING (R291 verbatim 'market closed, smoke p... |
| `51dd054e1189c67c5135c3310e4a9f8217c7a1579c0d25b4b639a4dc32c0c0d0` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:57:41Z | v79.2 WC0b SECOND INSTANCE FIXED + EA-TRUTH SYNC + COVERAGE AUDIT: ... |
| `e7369bb5a1d043923d09d8b08d527ff072bb52636997133ea79ffda14865566b` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:50:15Z | v79.2 WC0 DISPATCHER ACTIVE (R302) + LIVE-PASS PIPELINE FIX (R301-s... |
| `6db7ce47b3494a3510ba25fe5fc2897ab365cbb193e937e0e61a5dabb505ac55` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:44:47Z | v79.2 WA3 AMENDMENT: 15558 contract FULLY VERIFIED, orders-only rul... |
| `b32c56c4c7fe9cf100910630db17884fcf555433cb7db1afc7c3fec04fb2d998` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:40:45Z | v79.2 WA4 R288 ORDER-PATH HYGIENE PASS(partial-DEFERRED-honest): re... |
| `7a0e67c3c2feabd77d122bcbc89d5d1ced67dba83eb60d66885da43a2298ec8d` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:38:39Z | v79.2 WA2+WA3 ADOPT VERIFY + PONG/M1/ROUND-TRIP: WA2 PASS journal-v... |
| `12de9c9aac822b0c664545f9051937964c4fe069c46c599f18eb3616bdc557f1` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:33:55Z | v79.2 WA1 SSHD-SUPERVISED PASS (R289): LKG backup /etc/supervisord.... |
| `7178702ca96db877bda0d4f78fc816aae230ae7c8ac919b913914d2ea362d2ed` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:31:07Z | v79.2 WA0 SSH banner+auth PASS: OpenSSH_8.4 banner restored (owner ... |
| `cc208429703ff5b61d017a4ac13f1c899d53e38cbb1eb66a4a584df8b514582e` | Z User <z@container> | Z User <z@container> | 2027-01-01 06:30:09Z | v79.2 WR0+WR1+WR2 R292 README SAFETY BANNER FIRST (owner word READM... |
| `467191c4d9c7e9a9a84775fc59773e6344feb603dc7f49dd85dcdad8c88a1f2f` | Z User <z@container> | Z User <z@container> | 2026-12-31 13:59:26Z | v73 FL0+FL1 scorecard + fork table (cycle close): mining 19707/188 ... |
| `7f2b8ba85a98f3bab87536c6bc568bf64105ae47c6dfeda10041043be9f16dec` | Z User <z@container> | Z User <z@container> | 2026-12-31 13:20:36Z | v73 FK2 dossier v17: v73-layer deltas (mining real 19707/188 bar-pa... |
| `e8d537885df869345df7c455d1f9f45705f88ac346aad27efd6b39d7f0655bfc` | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | 2026-12-16 00:09:46Z | 2L-DATA-MIGRATION SNAPSHOT (disclosed exception to V1 bars-local ru... |
| `2638b0e66ee5afc5fed9488c52c859491ca334acacafc7824be1f26e975bf89e` | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | 2026-12-16 00:08:31Z | 2L v21 bridge notes addendum + checkpoints: Part A wine 11.21 SUCCE... |
| `813aa447f75c319ef8f30c04500a01b3f49bf26efeb092826300f8e754355d72` | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | 2026-12-16 00:04:24Z | fix(COT_IMPORT) operational, DISCLOSED: refresh_cot added intel/ to... |
| `cd5f7d9d2fdae9085233cf1d51c7c2f00bebca66c7d776572940ccbac8343ddd` | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | 2026-12-16 00:02:48Z | bugfix(YH_TICKER) operational, DISCLOSED for owner review: collect_... |
| `5cb4ab134cb85cec8fcdbbb84a644ffd7555423db43cc6cae402af3e5faf8d67` | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com> | 2026-12-15 23:58:29Z | bugfix(YH_TF) AUTHORIZED per owner 2L-C3: normalize Yahoo-style tf ... |
| `f766dd2e7123e1f6c67cdcc62bb601c8d09cccfc597d4de90ed498d9f69521e0` | Z User <z@container> | Z User <z@container> | 2026-12-07 17:27:37Z | phase2 B1.B1 brooks_trends: chunks 3-4 (pages 181-360, 467 entries;... |
| `f10b169176dea90df8ae1d4387c9296c07c90ff68c0b02abdddf7779bb45d0ab` | Z User <z@container> | Z User <z@container> | 2026-12-07 17:06:09Z | phase2: brooks_trends chunks 1-2 restored (pages 1-180, 570 entries... |
| `44663afe489e68d20383508b1094d6e60413354625dd5eb9de4e54b43cb3d1d1` | Z User <z@container> | Z User <z@container> | 2026-12-07 17:05:37Z | security: owner MT5 demo credentials were hardcoded as test fixture... |
| `67d578a18b4e37cc379ef2f66cf3e541ed0ca611e495e65939f26221d07ee4ee` | Dani <daniel841384@gmail.com> | GitHub <noreply@github.com> | 2026-12-05 15:09:51Z | Initial commit |

## Extra headers disclosure

- 1 commit carries a `gpgsig-sha256` header: `67d578a18b4e37cc379ef2f66cf3e541ed0ca611e495e65939f26221d07ee4ee` (root commit, GitHub web-flow signature).
- The R297 plumbing replay (commit-tree) rebuilds commit objects WITHOUT signature headers; the signature would be invalid after identity rewrite anyway. This is disclosed here and in the final report.

## Root-cause note (observed in THIS sandbox)

- Sandbox global git config WAS `user.name=Z User` / `user.email=z@container` (container default). Fresh sandbox clones inheriting this committed as `Z User <z@container>` — matches the 16 foreign commits interleaved with TRUE commits (owner-verified via API).
- Already fixed in this environment: global git identity set to TRUE before any commit of this phase; repo-local identity also set in the fresh clone. Permanent guard (R300) lands in mission ID1.

## Plan (forward reference)

- IA1: pause device pusher, confirm origin silence.
- IB0: backup bundle + sha-manifest; SHA-256 plumbing replay (`git commit-tree` per commit in topo order; trees, messages, author/committer dates, parents preserved; only identity fields change).
- IB1: per-commit verification (tree sha identity, count, foreign==0, HEAD tree unchanged).
