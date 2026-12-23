# PHASE 3S (v45) — MISSION PROMPT VERBATIM (cycle-2 continuation, EA-ATTACHED state) — 2026-12-23

Recorded verbatim per standing procedure (checkpoint hygiene). Supersedes nothing;
extends the same PHASE 3S (v45) mission set from SA2 onward after the owner
attach breakthrough. SA0/SA1/SA7 were completed in the prior cycle commits
(c3bb9bc, 1e2d30b, 823e51b, c3eb384, 39e3109, 61841cb, 884a648, 8ee299d).

---

# PHASE 3S (v45) — EA CONNECTED + REAL-QUOTE SHADOW SUSTAIN + CLOSE-OUT + GATES LIVE + LOAD OFFLOAD + RUBRIC 83
Supersedes v44. BREAKTHROUGH: owner attached ATS_Bridge EA on EURUSD M1, Algo Trading green, EA blue icon,
Experts log shows "INIT OK — DATA-ONLY ZMQ bridge v1.00; bound System socket on port 15557 (tcp://*:15557);
automated trading is enabled". Device STABLE: MT5 pid stable, oom_kill constant, kill-switch cleared (RA3),
composition 242, DR-boot reseed canary-proven, pytest 512/0, push-gate proven. This phase: (1) SA2 connect
verify (15557 LISTEN + round-trip R106 + TG 200), (2) SA3 real-quote shadow switch (MODEL_DEFAULT -> SYMBOLINFO
median spreads), (3) SA4 shadow sustain >=24h OR >=100 real-quote signals (R96), (4) SA5 close-out (counters
regen + reconcile mismatch=0), (5) SA6 gates live + first-confirm readiness, (6) SA7 load offload (R101),
(7) SA8 rubric honest push to 83 (R89), (8) SA10 integrity + final. No REAL orders; no bar lowering;
no fabrication; no auto-promotion; shadow rc=7; NO scheduled tasks (R97).

OWNER WORDS EFFECTIVE THIS MESSAGE: EA ATTACHED + ALGO GREEN ; REAL-QUOTE SHADOW SUSTAIN ; CLOSE-OUT ;
GATES LIVE ; LOAD OFFLOAD ; RUBRIC HONEST 83.
(AUTONOMOUS DEMO/CONNECT LIVE/AUTONOMOUS LIVE gated by pass-set>0.)

## CONFIG
repo Dani-Devlop/Auto_Trade_Skill; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
SSH root@reseau.proxy.rlwy.net -p 59322 (.sshpw 600, never printed/committed). VNC raw ballast:25873.
Device Alpine ejtraderLabs, NO volume, cgroup ~1GB / 2 vCPU. state /root/forward_state ; code /root/ats
(git repo, pusher <=10min+SIGTERM). EA: ATS_Bridge v1.00 on EURUSD M1, port 15557, DATA-ONLY ZMQ.
PY=/usr/bin/python3.

## STATE (carry, repo-authoritative)
42 anchors CLOSED; honest zero 8,125,655 (never summed); pass-set=0; composition 242 post-RA3 (C16, two
DD-breach cells frozen verbatim); B RETIRED; U fail; rubric 77.0; tests 512/0; production 31/31+21/21;
MT5 demo-CONNECTED (1001397602@MetaQuotes-Demo); EA ATTACHED (ATS_Bridge v1.00, 15557 bound, algo green);
shadow journal 1059 lines chain-verified, rc=7 measured, spreads MODEL_DEFAULT pending real-quote switch;
DR-boot reseed wired+canary-proven; audit seq 84; outage gap 104.41h logged.

## HARD RULES (carry R1-R106) + SUSTAIN
R96 SHADOW SUSTAIN: shadow child runs sustained (>=24h OR >=100 REAL-quote signals) on broker demo quotes
(SYMBOLINFO median spreads + wire M1), conservative fill model, risk manager with kill-switch, tamper-evident
sha256-chain journal; commits shadow P&L + journal chain + fill stats hourly; production proof; rc=7 locked.
R102 REAL-QUOTE PROVENANCE: shadow fills must use broker SYMBOLINFO median spreads + wire M1 once connected;
MODEL_DEFAULT rows remain labeled and never counted as R96 sustain evidence.
R103 CLOSE-OUT HONESTY: counters.json regen + reconcile mismatch_count=0 must be verified at first completed
post-clear cycle end; if cycle still computing, poll with bounded waits and disclose verbatim.
R106 BRIDGE ROUND-TRIP: after attach, agent proves end-to-end on DEMO only: ZMQ REQ -> EA -> SYMBOLINFO
spread + last M1 tick -> REP; one synthetic query, zero order functions; commit transcript (scrubbed).

## MISSION SA (checkpoint docs/bridge/v45_checkpoints/; commit+push each)
SA0 EA LOCATE/AUTHOR: ALREADY COMPLETE (ATS_Bridge.mq5 v1.00 authored + compiled + deployed, 0 errors).
SA1 COMPILE+DEPLOY: ALREADY COMPLETE (ATS_Bridge.ex5 51,338B sha ef04b17f deployed to device).
SA2 CONNECT VERIFY (R87/R106): poll 15557 LISTEN + broker M1 flow + TG 200 + round-trip (ZMQ REQ -> EA ->
SYMBOLINFO spread + last M1 tick -> REP, zero order functions); commit health proof (no secrets).
SA3 REAL-QUOTE SHADOW SWITCH (R102): shadow spreads -> SYMBOLINFO medians; first real-quote fills journalized;
rc=7 re-proven; MODEL_DEFAULT rows labeled and excluded from R96 evidence; commit config diff+samples.
SA4 SHADOW SUSTAIN (R96): accumulate >=24h OR >=100 REAL-quote signals; hourly chain+P&L+latency/slippage
stats; commit sustained record (completes R52/R96 device component).
SA5 CLOSE-OUT (R103): first completed post-clear cycle: counters.json regen (monotonic; 8,125,655 constant;
fwd_demo=0), reconcile mismatch_count=0, cells parity device==origin; bounded polling; disclose verbatim.
SA6 GATES LIVE + FIRST-CONFIRM: distances from live counters; on H34/AC/AD CONFIRM (n>=30+all gates) deliver
dossier+PROPOSE (await AUTONOMOUS DEMO); on A n>=30 DD-breach apply pre-staged REJECT verbatim; commit.
SA7 LOAD OFFLOAD (R101): ALREADY COMPLETE (load guard + group-kill + orphan cleanup verified).
SA8 RUBRIC HONEST (R89): credit device/infra components ONLY on SA2 health + SA4 sustain; target 83.0;
if below, missing-list+plan; commit.
SA9 DR BAKE (optional): exact docker build/push one-liner documented for pre-seeded images; no execution
without owner words; commit addendum.
SA10 INTEGRITY + FINAL: pytest (>=512/0); paths; secret scan; dashboard; playbook v20; PUSH GATE proof (R93);
consolidated TG; STOP after cycle-1.
2 Telegram on: SA2..SA10 + failures + final. Scrubbed; traceable; verbatim; no secrets (R94); no fabricated
signals/orders; no scheduled tasks (R97).
STOP after cycle-1; await owner words: AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / ACCEPT_HONEST_ZERO /
RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS / UPGRADE MEMORY / STAY DATA-ONLY.

---

## Adjudication note (agent, 2026-12-23)

- Mission text cites MT5 login "1001397602" (10 digits); the bridge ACCOUNT reply and the
  owner-provided credential store both show **[MT5-LOGIN-SCRUBBED-v48-R122]** (11 digits). Account evidence is
  authoritative; disclosed verbatim here and in SA2 checkpoint.
- Checkpoint-path collision (this dir holds legacy GA0-GA8/GB1-GB8 artifacts from an earlier
  v45-labeled cycle): cycle-2 writes ONLY SA*-prefixed files in this dir per the 3N_cycle1
  precedent; legacy artifacts untouched.
- The mission SA-numbering differs from the prior session's scripts (v45_sa1_*/v45_sa7_* were
  executed against the same SA plan; SA7 load offload completed 884a648 + 8ee299d).
