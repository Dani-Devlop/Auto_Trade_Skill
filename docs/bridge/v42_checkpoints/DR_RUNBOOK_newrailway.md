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
