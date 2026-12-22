# 00 — INBOX PROMPT VERBATIM (PHASE 3P (v42) — NEW-RAILWAY SSH TAKEOVER)

Received 2026-12-22 (sandbox clock ~14:3x UTC). Stored verbatim for the record.
Nothing below is paraphrased.

---

# PHASE 3P (v42) — NEW-RAILWAY SSH TAKEOVER + MT5 REPAIR + CODE DEPLOY + STATE RESEED + FULL-STACK SUPERVISED START + PUSHER MIRROR + GATES RESUME + RUBRIC + DR RUNBOOK + PUSH GATE
Supersedes v41. OWNER REBUILT INFRASTRUCTURE: new Railway service on ejtraderLabs/Metatrader5-Docker (Alpine),
volume REMOVED (it shadowed image boot scripts), VNC raw restored (ballast:25873->5900), owner bootstrapped
sshd MANUALLY then supervised via supervisord (sshd RUNNING, :22 LISTEN). Password rotated in-session
(owner-provided; store in sandbox .env 600; NEVER print; NEVER commit to repo/checkpoints verbatim).
MT5 program = FATAL (command=/usr/bin/wine /root/Metatrader/terminal64.exe /portable; stdout_logfile=/dev/fd/1
so real log lives in supervisord logdir; 15557 NOT listening => no broker feed). Device = fresh container:
no /root/ats code, no /root/forward_state, no .env. ALL SCIENCE SAFE in repo mirrors (honest zero 8,125,655;
composition 244 incl AC25/AD2; tests 488/0; rubric 77.0). This phase takes over the device end-to-end and
resumes the campaign. GitHub-as-transport remains the source of truth; PUSHER MIRROR <=10min is the only
durability net (no volume). No REAL orders; no bar lowering; no fabrication; no auto-promotion; shadow rc=7.

OWNER WORDS EFFECTIVE THIS MESSAGE: SSH TAKEOVER ; MT5 REPAIR ; CODE DEPLOY ; STATE RESEED ; FULL-STACK
SUPERVISED START ; PUSHER MIRROR ; GATES RESUME ; RUBRIC HONEST ; DR RUNBOOK ; PUSH GATE (origin must carry
every artifact + device mirror before cycle close).
(CONNECT MT5/CONNECT LIVE/AUTONOMOUS gated by pass-set>0.)

## CONFIG
repo Dani-Devlop/Auto_Trade_Skill; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
SSH: root@reseau.proxy.rlwy.net -p 59322 (password in-session, sandbox .env 600, never printed/committed).
VNC raw: ballast.proxy.rlwy.net:25873 -> 5900 ; noVNC web: caboose.proxy.rlwy.net:46238 -> 6900 (web client
NOT listening yet; raw VNC is primary; diagnose in PA1, do not block on web).
state /root/forward_state ; code /root/ats ; image Alpine ejtraderLabs, NO volume => persistence = writable
layer ONLY => NEVER Redeploy (kills everything); Restart only after PA3 supervision proven.
PY=/usr/bin/python3. secrets never printed. GitHub-as-transport: pusher commits device reports + state mirror.

## STATE (carry, repo-authoritative)
42 anchors CLOSED; honest zero 8,125,655 (never summed); pass-set=0; forward_start 2026-12-12T16:53:54Z;
composition 244 (A3/E5/F5/K2/H34/L2/M1/N1/P1/R1/T5/T2_7/U2_4/W_37/V_46/X_2/Z_2/AC_25/AD_2/C18); B RETIRED
frozen35; G research; U honest-fail; rubric 77.0; tests 488/0; portfolio honest refuse (p_ruin ~0.90);
production 31/31; last device truth fd0c036 @ 2026-12-18T10:42:25Z; OUTAGE WINDOW 2026-12-18T10:42Z ->
reseed time (log verbatim, never fabricate bars/trades in the gap).

## HARD RULES (carry R1-R54) + TAKEOVER
R85 RESEED INTEGRITY: reseed ONLY from repo mirrors; sha-manifest; idempotent; refuse-overwrite-newer;
post-reseed counters >= mirror; outage gap logged; no fabrication.
R87 SECRETS BY OWNER ONLY: /root/.env (broker demo creds + TG token) + MT5 demo login entered by owner via
VNC; agent never prints/stores/transfers them; verify health only (15557 LISTEN, broker M1 flow, TG 200).
R88 BINDS RE-ESTABLISH: staged tracks bind at first post-reseed live cycle (lesson-26); prior bound history
frozen in repo.
R89 RUBRIC HONEST: infra credit ONLY after probe+reseed+accrual verified; no inflation.
R90 PUSHER: cadence <=10min + SIGTERM push + prune keep-last-5.
R91 SUPERVISE BEFORE RESTART: no device Restart until sshd+pipeline+pusher+shadow+gate-actions supervised.
R92 NO-VOLUME MODE: writable-layer persistence; runbook says NEVER Redeploy; reseed-from-mirror = DR path.
R93 PUSH GATE: cycle NOT complete until origin/main contains every checkpoint, artifact, and the first
device pusher mirror; agent must fetch origin and prove freshness (commit timestamps <=10min of close) in
the FINAL report. GitHub staleness = mission failure.
R94 SSH CREDENTIAL HYGIENE: password/keys never appear in any committed file, checkpoint, or TG message;
reference them as "owner-provided in-session".

## MISSION PA — TAKEOVER + RESUME (checkpoint docs/bridge/v42_checkpoints/; commit+push each)
PA0 SSH PROBE: connect reseau:59322; auth OK; uname -a; ps; supervisorctl status; netstat -tln; confirm
sshd supervised + :22 LISTEN + Alpine + no volume mounts; commit probe evidence (scrubbed).
PA1 MT5 REPAIR: locate real supervisord logdir (grep logfile in /etc/supervisord.conf; check
/var/log/supervisor* and /dev/fd targets); capture metatrader FATAL root cause (wine prefix, DISPLAY,
terminal64.exe presence, /portable dir, Xorg/slim state); bounded fixes: mkdir -p /root/.wine, verify
/root/Metatrader/terminal64.exe, supervisorctl restart metatrader, re-tail; if wine/EA files missing from
image, restore from repo (scripts/launch_mt5.sh + EA sources) per PA2; also diagnose 6900 web client
(kill or re-enable per image default) — raw VNC 5900 is sufficient, do not block. Commit diagnosis+fix log.
PA2 CODE DEPLOY: transfer agent repo clone -> /root/ats via scp/rsync over SSH (install rsync via apk if
missing); verify HEAD sha == origin/main; ensure launch_mt5.sh + EA + scripts present; install python deps
(pyzmq etc.) via apk/pip; commit manifest (file list + shas).
PA3 FULL-STACK SUPERVISION: add to /etc/supervisord.conf: pipeline_loop (collector+executor+tg_daily+
gate-actions+shadow child), pusher (R90), sshd (already), metatrader (from image); autorestart all; boot
hook so everything survives Restart; supervisorctl reread/update; verify all RUNNING; ONLY THEN declare
Restart-safe (R91). Commit config diff + status.
PA4 STATE RESEED: restore /root/forward_state from repo mirrors (counters.json, cells, ledgers, binds,
context stores present in repo); sha-verified; monotonic (R85); outage gap logged verbatim; commit reseed
report.
PA5 OWNER SECRETS (owner VNC): owner writes /root/.env + MT5 demo login + enables algo-trading button via
VNC (ballast:25873); agent polls health only: 15557 LISTEN, broker M1 flow, TG 200 (R87); commit health
proof (no secrets).
PA6 FIRST LIVE CYCLE: pipeline runs verbatim (composition 244); staged binds re-establish (R88); shadow
child journal starts on REAL demo quotes (rc=7); pusher mirror commits to origin <=10min (R90); verify
counters monotonic vs mirror; commit cycle evidence.
PA7 GATES RESUME: distances recomputed from reseeded counters; daily monitor; on H34/A/F/K/AC CONFIRM
deliver dossier+PROPOSE (await CONNECT MT5); on A REJECT apply retirement verbatim; commit.
PA7 GATES RESUME: distances recomputed from reseeded counters; daily monitor; on H34/A/F/K/AC CONFIRM
deliver dossier+PROPOSE (await CONNECT MT5); on A REJECT apply retirement verbatim; commit.
PA8 RUBRIC + INTEGRITY: full suite + monotonicity + 8,125,655 constant + secret scan; rubric honest
recompute (R89 — device components credited only after PA6 proves live accrual); dashboard refresh;
playbook addendum; daily TG.
PA9 DR RUNBOOK: docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md — NEVER Redeploy; Restart-only after
PA3; reseed-from-mirror recovery steps; sshd supervision; MT5 relogin procedure; endpoint table (SSH/VNC
ports WITHOUT password); commit.
PA10 PUSH GATE PROOF (R93): fetch origin; assert every PA artifact + first device mirror present on
origin/main with fresh timestamps; include the proof in FINAL report; if any push failed, fix and re-prove
before STOP.
2 Telegram on: PA0 probe; PA1 mt5; PA2 deploy; PA3 supervised; PA4 reseed; PA5 secrets-health; PA6 first
cycle; PA7 gates; PA8 rubric; PA9 runbook; PA10 push-gate proof; weekly; per-1k; failures; final.
Scrubbed; traceable; verbatim; no secrets (R94); no fabricated signals/orders.
STOP after cycle-1 + PUSH GATE PROVEN; await owner words: CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE /
KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS.

(Note: the duplicated PA7 line above reproduces the source text faithfully —
the inbox message itself contains the duplicated line.)
