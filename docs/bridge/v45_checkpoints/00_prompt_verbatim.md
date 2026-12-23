# PHASE 3S (v45) — OWNER MESSAGE VERBATIM (delivered 2026-12-23)

Supersedes v44. OWNER CONNECTED: MT5 demo login 1001397602@MetaQuotes-Demo live, algo-trading ON, DLL-imports
ON, MT5 stable (R98 window passed). BUT the project ZMQ bridge EA is ABSENT from the device Navigator (only
image-native ejtraderMT exists, which is NOT our bridge). This phase: (1) locate the bridge EA source in repo
(/root/ats + sandbox clone; grep *.mq5/*.mq4 for 15557/zmq/bridge); if absent, AUTHOR it from the committed
bridge protocol spec (M1 wire + SYMBOLINFO median spreads + ZMQ REQ/REP on 15557 + DLL), commit source+spec
FIRST (R44/R56); (2) compile on device via metaeditor64 /compile with R105 orphan hygiene (kill metaeditor
children by exact pid after compile, verify anon delta R98); (3) deploy .ex5 + zmq dll to MT5 data dir
MQL5/Experts + MQL5/Libraries; (4) owner refreshes Navigator + attaches EA (agent verifies 15557 LISTEN +
broker M1 flow + round-trip tick test R87 health-only); (5) shadow switches MODEL_DEFAULT -> REAL spreads
(R102); (6) sustain >=24h OR >=100 real-quote signals (R96); (7) close-out counters.json regen + reconcile
mismatch=0 (R103); (8) gates live + first-confirm readiness; (9) R101 load offload; (10) rubric honest to 83
(R89); (11) DR bake runbook optional. No REAL orders; no bar lowering; no fabrication; no auto-promotion;
shadow rc=7; NO scheduled tasks without owner words (R97).

OWNER WORDS EFFECTIVE THIS MESSAGE: EA BRIDGE DEPLOY ; OWNER ATTACH EA (post-deploy) ; REAL-QUOTE SHADOW
SUSTAIN ; CLOSE-OUT ; GATES LIVE ; LOAD OFFLOAD ; RUBRIC HONEST 83 ; DR BAKE OPTIONAL.
(AUTONOMOUS DEMO/CONNECT LIVE/AUTONOMOUS LIVE gated by pass-set>0.)

## CONFIG
repo Dani-Devlop/Auto_Trade_Skill; identity Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
SSH root@reseau.proxy.rlwy.net -p 59322 (.sshpw 600, never printed/committed). VNC raw ballast:25873.
Device Alpine ejtraderLabs, NO volume, cgroup ~1GB / 2 vCPU. state /root/forward_state ; code /root/ats
(git repo, pusher <=10min+SIGTERM). MT5 data dir: locate via wine prefix (/root/.wine/drive_c/users/root/
AppData/Roaming/MetaQuotes/Terminal/<hash>/MQL5/Experts + Libraries). PY=/usr/bin/python3.

## STATE (carry, repo-authoritative)
42 anchors CLOSED; honest zero 8,125,655 (never summed); pass-set=0; composition 242 post-RA3 (C16, two
DD-breach cells frozen verbatim); B RETIRED; U fail; rubric 77.0; tests 502/0; production 31/31+21/21;
MT5 demo-CONNECTED (login visible in titlebar) but 15557 NOT listening (no bridge EA); shadow journal 1059
lines chain-verified, rc=7 measured, spreads MODEL_DEFAULT; DR-boot reseed wired+canary-proven; audit seq 84;
outage gap 104.41h logged.

## HARD RULES (carry R1-R103) + NEW
R104 EA PROVENANCE: the bridge EA is ONLY ever built from repo-committed source (located or authored+committed
BEFORE compile); third-party/image-native EAs (ejtraderMT etc.) are never attached; EA source+protocol spec
shipped in same commit; header comment names repo+phase.
R105 COMPILE HYGIENE: every metaeditor64 /compile invocation runs detached with pid capture; on completion
kill ALL metaeditor/wine children by exact pid (R19 pattern from RA1: busybox ps hides them; /proc scan is
authoritative); log anon before/after (R98); never leave editor orphans.
R106 BRIDGE ROUND-TRIP: after attach, agent proves end-to-end on DEMO only: ZMQ REQ -> EA -> SYMBOLINFO
spread + last M1 tick -> REP; one synthetic query, zero order functions; commit transcript (scrubbed).

## MISSION SA (checkpoint docs/bridge/v45_checkpoints/; commit+push each)
SA0 EA LOCATE/AUTHOR: grep repo (both trees) for bridge EA (*.mq5/*.mq4 mentioning 15557/zmq/bridge/ats);
   if found: verify source matches protocol spec; if NOT found: author ATS_Bridge.mq5 from spec (ZMQ REQ/REP
   15557; M1 wire; SYMBOLINFO median spread; NO order-placement code paths; read-only demo data) + zmq dll
   provenance note; commit source+spec+tests BEFORE any device action (R104).
SA1 COMPILE+DEPLOY (device): metaeditor64 /compile per R105; verify .ex5 size>0; copy .ex5 + dll to MT5 data
   dir Experts/Libraries; refresh Navigator; commit deploy manifest (paths+shas).
SA2 OWNER ATTACH + CONNECT VERIFY (R87): owner drags ATS_Bridge EA onto EURUSD M1 (agent confirms EA appears
   in Navigator first); poll 15557 LISTEN + broker M1 flow + round-trip (R106) + TG 200; commit health proof.
   If owner attach pending: bounded retries then STOP+ask (never fabricate).
SA3 REAL-QUOTE SHADOW SWITCH (R102): shadow spreads -> SYMBOLINFO medians; first real-quote fills journalized;
   rc=7 re-proven; MODEL_DEFAULT rows labeled and excluded from R96 evidence; commit config diff+samples.
SA4 SHADOW SUSTAIN (R96): accumulate >=24h OR >=100 REAL-quote signals; hourly chain+P&L+latency/slippage
   stats; commit sustained record (completes R52/R96 device component).
SA5 CLOSE-OUT (R103): first completed post-clear cycle: counters.json regen (monotonic; 8,125,655 constant;
   fwd_demo=0), reconcile mismatch_count=0, cells parity device==origin; bounded polling; disclose verbatim.
SA6 GATES LIVE + FIRST-CONFIRM: distances from live counters; on H34/AC/AD CONFIRM (n>=30+all gates) deliver
   dossier+PROPOSE (await AUTONOMOUS DEMO); on A n>=30 DD-breach apply pre-staged REJECT verbatim; commit.
SA7 LOAD OFFLOAD (R101): heavy compute sandbox-only; add load-average guard to pipeline_loop (warn>4,
   defer>8); device children audit; commit patch+tests.
SA8 RUBRIC HONEST (R89): credit device/infra components ONLY on SA2 health + SA4 sustain; target 83.0;
   if below, missing-list+plan; commit.
SA9 DR BAKE (optional): exact docker build/push one-liner documented for pre-seeded images; no execution
   without owner words; commit addendum.
SA10 INTEGRITY + FINAL: pytest (>=502/0); paths; secret scan; dashboard; playbook v20; PUSH GATE proof (R93);
   consolidated TG; STOP after cycle-1.
2 Telegram on: SA0..SA10 + failures + final. Scrubbed; traceable; verbatim; no secrets (R94); no fabricated
signals/orders; no scheduled tasks (R97).
STOP after cycle-1; await owner words: AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / ACCEPT_HONEST_ZERO /
RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS / UPGRADE MEMORY / STAY DATA-ONLY.
