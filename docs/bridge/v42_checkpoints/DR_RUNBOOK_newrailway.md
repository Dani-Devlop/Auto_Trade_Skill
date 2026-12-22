# DR RUNBOOK — NEW RAILWAY (ejtraderLabs/Metatrader5-Docker, Alpine, NO VOLUME)

PHASE 3P (v42) PA9 deliverable. Endpoint table carries NO passwords (R94):
secrets are owner-provided in-session / owner-side only (R87).

## Topology (as of 2026-12-22)

| Path | Endpoint | Notes |
| --- | --- | --- |
| SSH (primary takeover) | reseau.proxy.rlwy.net:59322 -> :22 | sshd supervised via supervisord; password owner-provided in-session; store sandbox .env 600 |
| VNC raw (primary display) | ballast.proxy.rlwy.net:25873 -> :5900 | owner MT5 login + algo-trading button (R87) |
| noVNC web | caboose.proxy.rlwy.net:46238 -> :6900 | web client may not listen; raw VNC is primary; do not block |
| ZMQ bridge | device :15557 | DATA-ONLY broker feed; listening only when MT5 healthy + owner logged in |
| Repo | github.com/Dani-Devlop/Auto_Trade_Skill | source of truth; pusher mirror = durability net |

## Iron rules (R92)

1. **NEVER Redeploy** — no volume: every non-image file lives in the writable
   layer; a redeploy DESTROYS /root/ats, /root/forward_state, /root/.env,
   MT5 login state. Redeploy = full DR event.
2. **Restart only after PA3 supervision proven** (sshd + metatrader +
   pipeline_loop + pusher all RUNNING under supervisord; R91).
3. Recovery after ANY container loss = **reseed from repo mirrors**
   (procedures below), never from memory, never fabricated.

## Recovery procedure (post-loss or post-Restart)

1. Probe: `python3 scripts/v52_pa0_probe.py` (endpoint health, scrubbed JSON).
2. If sshd supervised is gone (owner bootstrap lost): owner re-runs the image
   bootstrap / VNC console one-liner to restore supervisord + sshd
   (owner-side; R87). Agent cannot restore supervisord without SSH.
3. Deploy code: `python3 scripts/v52_pa2_deploy.py`
   (git archive HEAD -> /root/ats; py3-zmq/requests/numpy via apk; pusher auth
   -> /root/ats/.git-auth 700 + .git-auth-token 600; manifest sha256).
4. Reseed state: `python3 scripts/v52_pa4_reseed.py`
   (repo mirrors -> /root/forward_state; sha-manifest verified ON DEVICE;
   refuse-overwrite-newer; OUTAGE_GAP_LOG.txt appended verbatim — the new gap
   is logged, never backfilled with synthetic bars/trades).
5. Supervise: `sh scripts/v52_pa3_supervise.sh` (idempotent stanzas:
   pipeline_loop + pusher; supervisorctl reread/update; status proof).
6. MT5 repair + owner login: `sh scripts/v52_pa1_mt5_repair.sh` (bounded
   fixes), then OWNER via raw VNC ballast:25873: write /root/.env (broker demo
   creds + TG token), enter MT5 demo login, enable algo-trading (R87). Agent
   polls health only: :15557 LISTEN, broker M1 flow (wire files fresh),
   TG 200.
7. Verify first live cycle (PA6): pipeline children pids fresh;
   collector_heartbeat fresh; executor cycle log clean (rc=7 guard intact);
   pusher commits appear on origin <=10min (R90); bind re-establish per R88.
8. If pusher push fails: check git askpass (`.git-auth` + token 600),
   `git -C /root/ats fetch origin` reachability, pusher.err log; NEVER embed
   the token in committed files (R94).

## MT5 relogin procedure (owner, raw VNC)

1. ballast.proxy.rlwy.net:25873 (VNC client, :5900).
2. wine terminal64.exe desktop -> File -> Connect to Trade Account ->
   demo server, owner credentials (never disclosed to agent).
3. Enable Algo Trading button (global + per-EA).
4. Tell the agent "CONNECT MT5" — agent verifies :15557 + M1 flow + TG only.

## Verification hooks (agent-side, no secrets)

- scripts/v52_pa0_probe.py (SSH health), v52_pa1_mt5_repair.sh (MT5 repair),
  v52_pa2_deploy.py (deploy+manifest), v52_pa3_supervise.sh (supervision),
  v52_pa4_reseed.py (state reseed), v52_tg_send.py (TG 200 check).
- Evidence files under data/forward/reports/v52_pa*.json (scrubbed).

## Cycle-2 hardening (2026-12-22, lessons → procedures)

1. **LFS-stub trap (PA1)**: the image ships 133-134 BYTE Git-LFS pointer files
   instead of real MT5 binaries (Railway built WITHOUT git-lfs pull). Symptom:
   metatrader FATAL "Exited too quickly"; 15557 never listens. Repair recipe
   (PROVEN, commit 69c816b): fetch true LFS objects sandbox-side from the public
   image repo (lfs batch API), sha256-verify against device pointer oids, SFTP
   to /root/Metatrader/, patch stanza `environment=DISPLAY=:0`,
   `supervisorctl reread/update`. A Redeploy would resurrect the stubs — one
   more reason R92 says NEVER.
2. **Transport**: Railway proxy-plane SSH collapses to ~130KB/s and stalls
   mid-stream. Raw tar over exec-stdin and single-shot SFTP both failed. USE
   `scripts/v52_pa2c_chunked_deploy.py` (8MB chunks, per-chunk sha256, resumable,
   device-side assemble + FULL digest + detached extract w/ marker polling).
3. **/root/ats must be a GIT CLONE** (not a tarball): the pusher commits state
   mirrors from /root/ats. Deploy = clone origin (device egress is direct/fast),
   swap in, restore .git-auth/.git-auth-token(600)/.env(600), set
   `git config core.askPass /root/ats/.git-auth`.
4. **Alpine 3.13 has NO py3-zmq**: `apk add py3-pip gcc musl-dev python3-dev
   libstdc++ zeromq-dev` then `pip3 install --prefer-binary "pyzmq<25"`
   (source build, pyzmq 24.0.1 verified). Never `apk add py3-zmq` (doesn't exist);
   never `libzmq-dev` (wrong name — aborts the whole apk transaction).
5. **Orphan prevention (R19)**: killing pipeline_loop leaves `child()` subshell
   orphans (multi-writer tmp races). Stanza now carries
   `stopasgroup=true killasgroup=true`; dedupe via authoritative
   `/root/forward_state/pids/<child>.pid`; kill ONLY by exact pid.
6. **Env layout**: children read `/root/.env` AND `/root/ats/.env` (both 600,
   TG-only). MT5 broker keys NEVER in any .env the agent writes (R87).
7. **Kill-switch semantics (GB2/R53)**: on fresh reseed, FWD_DD pre-registered
   triggers (v39.1 P1 DD-breach=reject) may immediately ENGAGE the kill-switch —
   that is CORRECT fail-safe behavior, not a fault. Executor halts
   before-compute; owner clears per live_readiness runbook. Agent NEVER clears.
8. **Pusher concurrency**: device pusher commits land on origin/main every
   ≤10min (R90); sandbox-side work must `git pull --rebase` before pushing
   (two non-fast-forward encounters on cycle-2, both resolved by rebase).
