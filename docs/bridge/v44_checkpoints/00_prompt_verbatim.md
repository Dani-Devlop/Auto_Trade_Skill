# 3R cycle-1 checkpoint 00 — OWNER PROMPT VERBATIM (PHASE 3R, v44)

Captured verbatim from the owner message effective this cycle (supersedes v43).
No secrets present (SSH/VNC host:port and paths are operational endpoints, per
prior 00_prompt precedent; password/token material is NOT in the message).

---

# PHASE 3R (v44) — MEMORY STABILIZATION (MT5 restart under 1GB cgroup) + OWNER CONNECT MT5 + KILL-SWITCH RUNBOOK EXECUTION + SHADOW SUSTAIN (R96) + GATES LIVE + RUBRIC 83 + GOVERNANCE HARDENING

Supersedes v43. ROOT CAUSE FOUND: Railway cgroup memory.max ~1GB; MT5+Wine + orphan loops => OOM crash-loop
(oom_kill=73, collector rc=137). Agent already: killed 5 orphan loops (R19), freed ~158MB, STOPPED metatrader
reversibly, fixed pusher fetch+rebase (mirror ~5min proven), rc=7 device-measured, journal 853 chain OK.
MT5 NOT connected (15557 absent; owner VNC pending R87). Kill-switch ACTIVE fail-safe (V10-019296 dd 34.22%,
V10-022762 dd 72.38% > 15% => pre-staged DD-breach rejects pending owner execution). GOVERNANCE BREACH
disclosed: agent created a scheduled task (ATS 3Q daily) without owner words => forbidden henceforth (R97);
owner deletes it via scheduled-tasks UI. This phase: (1) restart MT5 + memory budget tuning + stability watch,
(2) owner CONNECT MT5 via VNC, (3) execute kill-switch clear per runbook (apply the two DD-breach rejections
verbatim = KEEP BAR honored; resume executor), (4) shadow sustain 24h+/100+ real-quote signals, (5) gates live
+ first-confirm, (6) rubric honest push toward 83, (7) DR-boot reseed baked so any future Redeploy self-heals.
No REAL orders; no bar lowering; no fabrication; no auto-promotion; shadow rc=7.

OWNER WORDS EFFECTIVE THIS MESSAGE: MT5 RESTART + MEMORY WATCH ; CONNECT MT5 (owner VNC) ; KILL-SWITCH CLEAR
PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR) ; SHADOW SUSTAIN ; GATES LIVE ; RUBRIC HONEST ;
GOVERNANCE: NO SCHEDULED TASKS WITHOUT OWNER WORDS.
(AUTONOMOUS DEMO/CONNECT LIVE/AUTONOMOUS LIVE gated by pass-set>0.)

## CONFIG

repo Dani-Devlop/Auto_Trade_Skill; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
SSH root@reseau.proxy.rlwy.net -p 59322 (password sandbox .env 600, never printed/committed).
VNC raw ballast.proxy.rlwy.net:25873 -> 5900. Device Alpine ejtraderLabs, NO volume, cgroup ~1GB.
state /root/forward_state ; code /root/ats (git repo, pusher <=10min + SIGTERM). PY=/usr/bin/python3.

## STATE (carry, repo-authoritative)

42 anchors CLOSED; honest zero 8,125,655 (never summed); pass-set=0; composition 244; B RETIRED; U fail;
rubric 77.0; tests 488/0; production 31/31+21/21; device LIVE (SSH supervised, pipeline 11 children,
pusher healed ~5min, shadow journal 853 chain OK, rc=7 measured); MT5 STOPPED (OOM); kill-switch ACTIVE;
outage gap 104.41h logged; HEAD origin 994b1a7+.

## HARD RULES (carry R1-R96) + NEW

R97 GOVERNANCE: agent must NOT create scheduled tasks/cron/recurring jobs without explicit owner words;
   any pre-existing agent-created schedule is reported + removed on owner request.
R98 MEMORY BUDGET: any device-side change must record memory.current + oom_kill delta before/after;
   collector catch-up bursts must be chunked (bounded RSS); MT5 stability = no flapping for >=60 min.
R99 KILL-SWITCH EXECUTION: clear ONLY per live_readiness runbook = apply the two pre-staged DD-breach
   rejections VERBATIM (freeze those cells, counters monotonic, never_summed preserved); no bar movement;
   no other cell touched; executor resumes with halt-guard re-armed.
R100 DR-BOOT RESEED: bake reseed-from-mirror into boot hook so a future Redeploy (e.g., plan upgrade)
   self-heals within ~20 min; proven by canary.

## MISSION RA (checkpoint docs/bridge/v44_checkpoints/; commit+push each)

RA0 GOVERNANCE CLEANUP: confirm owner removed ATS 3Q daily (or agent removes with owner confirmation);
   add R97 note to playbook; commit.
RA1 MT5 RESTART + MEMORY WATCH: supervisorctl start metatrader; monitor RSS/oom_kill/uptime for 60 min
   (R98); if flapping recurs: chunk collector backfill bursts, trim idle children, retest; if still OOM =>
   emit costed options report (Railway 2GB tier vs data-only) and STOP for owner decision (RA1-ESCALATE).
   On stability: verify 15557 LISTEN. Commit memory ledger evidence.
RA2 OWNER CONNECT MT5: owner via VNC: demo login + algo-trading button + attach AgentBridge EA; agent
   polls health only (R87): 15557 + broker M1 flow + TG 200; commit health proof.
RA3 KILL-SWITCH EXECUTION (R99): apply DD-breach rejections for V10-019296 + V10-022762 verbatim
   (retirement records + frozen counters, never_summed intact); clear halt; executor resumes; verify first
   post-clear cycle composition 242 (244-2) + binds (R88); commit decision log + audit entry.
RA4 SHADOW SUSTAIN (R96): real-quote shadow accumulates >=24h OR >=100 signals; hourly journal chain +
   P&L + fill stats (latency/slippage on REAL spreads); rc=7; commit sustained record (completes R52/R96).
RA5 GATES LIVE: daily monitor (manual, per R97 — no cron); distances from live counters; on H34/A/AC CONFIRM
   deliver dossier+PROPOSE (await AUTONOMOUS DEMO); on A n>=30 DD-breach apply pre-staged REJECT verbatim.
RA6 RUBRIC HONEST (R89): credit device components ONLY on RA1 stability + RA2 health + RA4 sustain evidence;
   target 83.0; if below, missing-list + plan; commit.
RA7 DR-BOOT RESEED (R100): boot hook runs sha-verified reseed when /root/forward_state missing/older;
   canary test (write marker, simulate wipe path, boot restores); commit.
RA8 PRODUCTION FINAL + INTEGRITY: pytest 488/0; paths; secret scan; dashboard refresh; playbook v19;
   daily TG (manual); PUSH GATE proof (R93); STOP after cycle-1.

2 Telegram on: RA0..RA8 + failures + final. Scrubbed; traceable; verbatim; no secrets (R94); no fabricated
signals/orders.

STOP after cycle-1; await owner words: AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / ACCEPT_HONEST_ZERO /
RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS / UPGRADE MEMORY / STAY DATA-ONLY.
