# SA9 — DR BAKE ADDENDUM (doc-only; NO execution without owner words)

## Purpose

Document the exact docker build/push one-liner for a PRE-SEEDED image (DR
bake): a rebuild that boots with the repo + an optional sha-manifested state
seed already inside, shortening cold-start. This is an ADDENDUM to
`deploy/REBUILD_RUNBOOK_v44.md` (active package keeps "code NEVER baked —
GitHub refresh EVERY boot").

## Status

**DOCUMENTED ONLY — not executed.** R92 discipline: the standing DR path is
reseed-from-mirror (+ Restart-only, NEVER Redeploy from an old stack). A
pre-seeded bake changes that calculus ONLY on an explicit owner word.

## Exact one-liners (owner-executed, from the repo root)

```sh
# 0) (optional seed, owner-side; NEVER secrets — R94: credentials are
#    owner-provided in-session/VNC only, nothing credential-bearing is baked)
ssh -p 59322 root@reseau.proxy.rlwy.net \
  'tar czf /tmp/ats_state_seed.tgz -C /root/forward_state data/forward/counters.json data/forward/manifest.json data/forward/cells_v14.jsonl data/forward/shadow' \
&& scp -P 59322 root@reseau.proxy.rlwy.net:/tmp/ats_state_seed.tgz deploy/seed/ats_state_seed.tgz \
&& sha256sum deploy/seed/ats_state_seed.tgz   # record in the bake manifest

# 1) build (pre-seeded tag, UTC-dated)
docker build -f deploy/Dockerfile \
  -t ghcr.io/dani-devlop/ats:preseed-$(date -u +%Y%m%d) \
  --build-arg ATS_SEED_TGZ=deploy/seed/ats_state_seed.tgz .

# 2) push
docker push ghcr.io/dani-devlop/ats:preseed-$(date -u +%Y%m%d)

# 3) Railway: Deploy FROM REGISTRY IMAGE (deploy/ -> Dockerfile path stays
#    the non-seeded default); KEEP /root volume; NEVER use Redeploy on the
#    old stack (R92).
```

## Required Dockerfile addendum (doc-only sketch; would be committed as
## deploy/Dockerfile.proposal amendment BEFORE any bake)

```dockerfile
# pre-seed (only when ATS_SEED_TGZ build-arg provided)
COPY ${ATS_SEED_TGZ} /opt/seed/ats_state_seed.tgz
# firstboot.sh (already runs before supervisord): if /root/forward_state is
# EMPTY (fresh volume) AND /opt/seed exists with sha-verified content,
# restore the seed then write the bake manifest (seed sha256 + bake UTC).
# If the volume is NON-empty: refuse overwrite (R85 refuse-overwrite-newer).
```

## Honesty notes

- Baked state is a SNAPSHOT with sha manifest; boot_refresh still refreshes
  CODE from GitHub every boot (unchanged).
- Secrets are NEVER baked (R94): GH push token (askpass), SSH password, TG
  creds, MT5 credentials remain owner-provided (VNC/env), never in layers.
- The seed path refuses overwrite on a non-empty volume (R85), and the bake
  manifest lands in data/forward/reports/ via the pusher for verification.
- Without owner words: nothing here executes; the standing DR path
  (reseed-from-mirror + supervised Restart) remains the only authorized one.
