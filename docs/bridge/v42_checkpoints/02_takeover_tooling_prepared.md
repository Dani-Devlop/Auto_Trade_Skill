# 02 — TAKEOVER TOOLING PREPARED (PA1/PA2/PA3/PA4 ready-to-run)

Single blocker for execution: the rotated SSH password (see 01). The tooling
below is committed, reviewed, and dry-designed so the takeover completes in one
shot once credentials land. Secrets flow ONLY: sandbox .env/.secrets -> SSH
channel -> 600 files on device; never printed, never committed (R87/R94).

| Script | Mission item | What it does (device-side unless noted) |
| --- | --- | --- |
| scripts/v52_pa0_probe.py | PA0 | DONE — probe + health batch (scrubbed evidence) |
| scripts/v52_pa1_mt5_repair.sh | PA1 | locate supervisord logdir; capture metatrader FATAL (log tails); wine/terminal64/DISPLAY/Xorg/6900 diagnosis; BOUNDED fixes only (mkdir -p /root/.wine; supervisorctl restart metatrader if binary present); post-fix status + 15557 check |
| scripts/v52_pa2_deploy.py | PA2 | sandbox->device: verify HEAD==origin; stream `git archive HEAD` -> /root/ats; apk py3-zmq/requests/numpy; deploy agent-owned GH askpass -> /root/ats/.git-auth(700)+.git-auth-token(600) for PUSHER only (NOT /root/.env — owner-only per R87); sha256 manifest of key files incl launch_mt5.sh + mt5/AgentBridge.mq5 + prereg_v14.json |
| scripts/v52_pa3_supervise.sh | PA3 | append idempotent [program:pipeline_loop] (repo pipeline_loop.sh: collector+executor+tg_daily+alerts+z8loop+autofire+gate_actions+shadow+kill_switch children) + [program:pusher] (--every 300 --resume per R90) to /etc/supervisord.conf; supervisorctl reread/update; status proof (R91); boot survival via image supervisord entrypoint + writable layer (R92; NEVER Redeploy) |
| scripts/v52_pa4_reseed.py | PA4 | stream repo-mirror state set -> /root/forward_state (counters.json, cells_v14.jsonl, checkpoints.json, collector/forward heartbeats, postmortems, audit/ + reports/ evidence under mirror/); sha256 MANIFEST verified ON DEVICE; refuse-overwrite-newer (fresh container: no newer state exists); OUTAGE_GAP_LOG.txt written VERBATIM (2026-12-18T10:42:25Z -> reseed, nothing fabricated in the gap) |

PA5/PA6 remain owner/agent split per mission: owner writes /root/.env + MT5
demo login + algo-trading button via raw VNC (ballast:25873); agent polls
health only (15557 LISTEN, broker M1 flow, TG 200). PA6 first live cycle then
runs verbatim (composition 244; binds re-establish per R88; shadow journal
starts on REAL demo quotes rc=7; pusher mirror <=10min R90).
