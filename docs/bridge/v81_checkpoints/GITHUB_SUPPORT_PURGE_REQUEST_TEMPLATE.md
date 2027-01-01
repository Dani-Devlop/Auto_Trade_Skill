# GitHub Support Purge-Request Template (OPTIONAL — owner decision)

Purpose: request GitHub to evict cached/unreachable commit objects from the OLD
(pre-rewrite) history of `Dani-Devlop/Auto_Trade_Skill` so they stop resolving
by direct sha URL before GitHub's natural GC.

The rewritten (TRUE-identity) history is fully live on `main`. Old SHAs are no
longer referenced by any branch; they may persist in caches/events until GC.
Submitting this request is the owner's choice (v81 R301); NOT submitting loses
nothing except the ability for old SHAs to resolve until GC.

---

To: GitHub Support (https://support.github.com/request)
Subject: Request removal of unreachable commit objects from cache (repo: Dani-Devlop/Auto_Trade_Skill)

Body:

Hello GitHub Support,

I am the repository owner of https://github.com/Dani-Devlop/Auto_Trade_Skill
(user: Dani-Devlop, user id: 214831379).

On 2027-01-01 I rewrote the full commit history of branch `main` to correct the
git author/committer identities (a sandbox container default identity
"Z User <z@container>", a typo-id lookalike identity, and one web-flow identity
were replaced with my verified identity
"Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>"). The rewrite was
pushed via a single force-with-lease push; the current `main` history is correct
and verified.

Please purge/evict from your caches any cached copies of the pre-rewrite commit
objects, including at minimum the following old SHAs (full 1732-row old->new
mapping is committed in the repo at
docs/bridge/v81_checkpoints/v81_sha_map.csv):

- 4fa0b627b181ac5da819d126c417667558a093092580ec4d16f2121b30217490  (pre-v81 tip)
- 81f117287e73a1bc2ea3e4c591dfdda62b5a3c553152d5634230831825de7b86  (pre-rewrite tip)
- 67d578a18b4e37cc379ef2f66cf3e541ed0ca611e495e65939f26221d07ee4ee  (old root commit)
- [plus the old SHAs listed in v81_sha_map.csv, column old_sha]

These commits are unreachable from all refs in the repository. If any events or
cached views still expose them, I request removal per your documentation on
removing sensitive/unreachable data. No content in the current history is
affected — only identity metadata of the old objects.

Thank you,
Dani-Devlop (owner, id 214831379)

---

Notes for the owner (not part of the request):
1. Attach or paste the `old_sha` column of `v81_sha_map.csv` if Support asks for
   the complete list.
2. Also revoke ALL old PATs from https://github.com/settings/tokens — the device
   token already 401s (dead), audit any others.
3. ROTATE the NEW token after this cycle and re-issue to the device
   (`/root/ats/.env` + `/root/.git-credentials`, both chmod 600).
