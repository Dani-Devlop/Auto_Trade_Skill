# PHASE 3Q (v43) cycle-1 — 00 PROMPT VERBATIM

Owner message received 2026-12-22 (IM gateway zai-web, chat_id 6281ddf5-0896-41aa-8430-47aac8e77fe8), verbatim:

```
# PHASE 3Q (v43) — MT5 CONNECT (owner VNC) + SHADOW SUSTAIN (24h+/100+ signals) + GATE-FIRE MONITORING + RUBRIC PUSH 83% + PRODUCTION-READY FINAL
Supersedes v42. Device LIVE: SSH supervised, MT5 RUNNING (pid 1575, 127.7MB real binary), code deployed
(/root/ats, 2102 files), full-stack supervised (11 children + pusher), state reseeded (52/52, gap 104.41h
logged), pusher mirroring ≤10min (R90 proven), counters EXACT 8,125,655. Kill-switch ACTIVE (fail-safe:
V10-019296 dd 34.22%, V10-022762 dd 72.38% >15%, v39.1 P1 DD-breach=reject). Owner must: (1) CONNECT MT5
via VNC (ballast:25873 → broker demo login + algo trading button), (2) decide kill-switch (clear per
live_readiness runbook OR KEEP BAR). After MT5 connected: shadow sustains on REAL quotes, gates resume,
rubric pushes to 83%. No REAL orders; no bar lowering; no fabrication; no auto-promotion; shadow rc=7.

OWNER WORDS EFFECTIVE THIS MESSAGE: CONNECT MT5 (owner VNC) ; KILL-SWITCH DECISION (clear OR KEEP BAR) ;
SHADOW SUSTAIN (24h+ OR 100+ signals) ; GATE-FIRE MONITORING ; RUBRIC PUSH 83% ; PRODUCTION-READY FINAL.
(AUTONOMOUS DEMO/CONNECT LIVE/AUTONOMOUS LIVE gated by pass-set>0.)

## CONFIG
repo Dani-Devlop/Auto_Trade_Skill; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
SSH: root@reseau.proxy.rlwy.net -p 59322 (password in sandbox .env 600, never printed/committed).
VNC raw: ballast.proxy.rlwy.net:25873 -> 5900 (owner uses for MT5 login).
state /root/forward_state ; code /root/ats (git repo, HEAD==origin) ; image Alpine ejtraderLabs, NO volume.
PY=/usr/bin/python3. secrets never printed. GitHub-as-transport: pusher commits device reports + state mirror.

## STATE (carry, repo-authoritative)
42 anchors CLOSED; honest zero 8,125,655 (never summed); pass-set=0; forward_start 2026-12-12T16:53:54Z;
composition 244 (A3/E5/F5/K2/H34/L2/M1/N1/P1/R1/T5/T2_7/U2_4/W_37/V_46/X_2/Z_2/AC_25/AD_2/C18); B RETIRED
frozen35; G research; U honest-fail; rubric 77.0; tests 488/0; portfolio honest refuse (p_ruin ~0.90);
production 31/31; device LIVE (SSH+MT5+pipeline+pusher+shadow); kill-switch ACTIVE (fail-safe DD-breach);
outage gap 104.41h logged verbatim (2026-12-18T10:42:25Z → reseed time, NOTHING fabricated).

## HARD RULES (carry R1-R54) + CONNECT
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
R93 PUSH GATE: cycle NOT complete until origin/main contains every checkpoint, artifact, and device pusher
mirror; agent must fetch origin and prove freshness (commit timestamps <=10min of close) in FINAL report.
R94 SSH CREDENTIAL HYGIENE: password/keys never appear in any committed file, checkpoint, or TG message;
reference them as "owner-provided in-session".
R95 KILL-SWITCH DECISION: owner decides (clear per live_readiness runbook OR KEEP BAR); agent never clears
without owner words; if KEEP BAR, executor remains halted (fail-safe correct).
R96 SHADOW SUSTAIN: after MT5 connected, shadow child runs sustained (>=24h OR >=100 signals) on REAL
broker demo quotes (bridge wire M1 + SYMBOLINFO median spreads), conservative fill model, risk manager
with kill-switch, tamper-evident sha256-chain journal; commits shadow P&L + journal chain + fill stats
hourly; production proof; rc=7 locked (no real orders).

## MISSION QA — MT5 CONNECT + SHADOW SUSTAIN (checkpoint docs/bridge/v43_checkpoints/; commit+push)
QA0 MT5 CONNECT VERIFY: poll 15557 LISTEN + broker M1 flow + TG 200; if not connected, note owner-pending
(R87); if connected, verify algo trading button enabled + EA attached + market watch symbols loaded.
QA1 KILL-SWITCH DECISION: if owner clears per live_readiness runbook, apply clear + verify executor resumes;
if owner KEEP BAR, document decision + executor remains halted (R95); commit decision log.
QA2 SHADOW START: after MT5 connected, verify shadow child launched + configured (rc=7, risk manager,
kill-switch, tamper-evident journal); commit config + launch log.
QA3 SHADOW SUSTAIN: shadow child runs sustained (>=24h OR >=100 signals) on REAL broker demo quotes; commits
shadow P&L + journal chain + fill stats hourly; production proof; rc=7 locked (no real orders).
QA4 SHADOW P&L VERIFICATION: audit shadow P&L curve + journal chain (sha256 verified); commit verification
report; if anomalies, disclose verbatim.
QA5 SHADOW FILL STATS: commit fill rate + latency + slippage distribution + risk manager triggers; production
readiness evidence.

## MISSION QB — GATE-FIRE MONITORING + RUBRIC PUSH
QB1 GATE-FIRE MONITORING: monitor daily; on H34/A/F/K/AC CONFIRM (n>=30 + all gates pass) deliver dossier+
PROPOSE promotion (TG+chat) + owner brief (what CONNECT MT5 does, risks, runbook); DO NOT promote; await
CONNECT MT5. If no gate fire, report distances + honest ETA.
QB2 AUTO-DOSSIER DELIVERY: on CONFIRM, auto-deliver prebuilt dossier + PROPOSE promotion; commit delivery
log; await owner CONNECT MT5.
QB3 ON A REJECT: apply pre-staged retirement verbatim (remove A3, freeze counters); report.
QB4 GATE DISTANCES DAILY: report per-track distances to n>=30; honest ETA; no fabrication.
QB5 RUBRIC PUSH: after shadow sustained, recompute rubric with full evidence (device shadow sustained +
gate-fire + production-ready + dossiers); commit; assert 83% or list missing+plan.
QB6 PRODUCTION-READY FINAL: end-to-end production readiness check (shadow+portfolio+activation+dossiers+
runbooks+monitoring); commit verification report; target 83%.
QB7 INTEGRITY + dashboard refresh + playbook note + daily TG (all tracks + shadow P&L); secret scan;
tests green.
QB8 DECISION SUPPORT: forks; do not decide beyond ruin default.

2 Telegram on: QA0 mt5-connect; QA1 kill-switch; QA2 shadow start; QA3 shadow sustained; QA4 P&L
verification; QA5 fill stats; QB1 gate-fire; QB2 dossier; QB3 reject; QB4 distances; QB5 rubric; QB6
production; QB7 integrity; QB8 forks; weekly; per-1k; failures; final. Scrubbed; traceable; verbatim;
UNTESTED labeled; no fabricated signals/orders.
STOP after cycle-1; await owner words: AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED /
RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / RETIRE F / TINY-SIZE-ACK /
AUTHORIZE NEW HYPOTHESIS.
```

Adjudication: message self-labels PHASE 3Q (v43) and supersedes v42. Tag-collision note: `docs/bridge/v43_checkpoints/` already contains the earlier EA0–EA8 cycle (closed 2026-12-18) — this cycle therefore writes ONLY `docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/` (3H_redelivery precedent, no collision, no rewrite of prior checkpoints). No state rollback; no research re-runs (R10/R13).
