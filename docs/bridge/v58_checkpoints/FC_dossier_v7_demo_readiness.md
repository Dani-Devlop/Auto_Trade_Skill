# v58 PHASE 4F — MISSION FC CHECKPOINT: TRUST DOSSIER v7 + DEMO READINESS (FC0-FC3)
2026-12-29 cycle | owner words: KEEP BAR | gates per R165: first-confirm + pass-set>0 + rung1 + dossier v7 + market-open.

## FC0 — TRUST DOSSIER v7 (aggregation, all evidence traceable)
### D.1 Device infrastructure trust (v58 FA, verified verbatim)
- X server: slim+x11vnc RUNNING; stale-lock root cause fixed durably (/root/slim-safe.sh); VNC 1920x1080 verified.
- MT5: build 6416 (sha16 0dc998aae7bfce9c) RUNNING under /root/mt5-run.sh adoption+retry wrapper; AUTHORIZED on
  MetaQuotes-Demo (Access Point BR 1 / EU 0); trading enabled (demo, hedging); 13040 symbols synchronized; LIVE
  EURUSD quotes observed in VNC frames (1.06717/1.06720 -> 1.06749/1.06751). Wine 4.0.3 + documented version-string
  shim ("11.09", backup /usr/lib/libwine.so.1.0.bak_v58fa3). Journal: "exit with code 0" chain ELIMINATED.
- envstart loop: ELIMINATED (one-shot init + park; RUNNING >1h20m stable).
- All 12 supervisor services RUNNING (FA7 sweep 11:05 UTC).
- EA bridge 15557: NOT listening — WAITING_FOR_EA (chart-load race self-healed by wrapper; EA template attach via
  UI blocked: menu-item clicks never register under wine4, 5+ scrot-verified attempts; owner VNC runbook attached
  to FA checkpoint). Demo/demo-order path NOT dependent on bridge EA for SAFETY (executor PAPER mode).

### D.2 Counter truth (3-way reconciliation, verbatim, never_summed TRUE everywhere)
- ACTIVE v14 namespace (ats/data/forward, live): fwd=9, res=39 (gen 11:08:51Z), demo=0, hist=8,125,655.
- FROZEN campaign namespace (forward_state, mtime 2026-12-28T17:37:45Z): fwd=23, res=117, track-sum=136, demo=0.
- Owner-carried: fwd23 / res132 / demo0 / hist8,125,655. res132 matches no artifact — discrepancy disclosed;
  zero counters edited; never_summed held; NO summation with historical 8,125,655 in any namespace.

### D.3 pass-set governance (SAFETY)
- OWNER CURRENT WORD: pass-set=0 (v58 carried). Device pass_set.json (=4, generated 2026-12-29T07:20:00Z,
  v573_wa_run bh_survivors basis, run_sha256 ede5732cadd0b9f7..., prereg_sha16 b7f1691b70023fe0) = STALE
  PRIOR-CYCLE ARTIFACT — NOT honored (KEEP BAR). No promotion, no demo unlock.
- Executor: mode "PAPER (research, V8) — no order code"; rc=7 LOCKED markers verified (v14_executor.py lines
  516/543/573/592/604/661/670/693); kill-switch/halt-guard armed.

### D.4 Accrual + gates (FB evidence)
- Accrual: +10 research / 17.0h (14.1/day window-bounded), fwd flat 9; continuous through MT5 outage
  (169 commits, zero gaps >30min).
- Gates (10:28:09Z): K-002 n=5 dist=25 eta~2027-02-24; A-017853 n=12 dist=18 eta~2027-01-23 [PRESTAGED-REJECT
  armed]; 6 cells n=0; 0 cells n>=30 -> NO FIRE, NO PROPOSE.

### D.5 Integrity carried
- pytest: repo suite (see FD4 run this cycle); rubric 88.5 carried (recompute-as-no-op pending FD5);
  audit chain seq 150 (append in FD6); secret scan CLEAN carried (re-run FD6); portfolio REFUSE p_ruin 0.9092
  carried (re-verification FD0/FD1).

## FC1 — DEMO RUNBOOK + OWNER BRIEF (gated; NOT ARMED)
Unlock chain (ALL required, in order):
1. FIRST-CONFIRM: any ACTIVE cell reaches n>=30 live with all gates (R124/R168) — ETA earliest ~2027-01-23
   at current accrual (window-bounded pace; will slip/gain with data).
2. PASS-SET>0: owner word only (carried =0). If owner intends the stale pass_set.json=4 to be honored, owner must
   say so explicitly (KEEP BAR currently governs).
3. TRUST-LADDER RUNG1: first-confirm + dossier v7 (this document = v7; refresh at first-confirm).
4. DOSSIER v7 CURRENT at decision time + market-open (FX/crypto calendars checked).
5. OWNER WORD: CONNECT MT5 (demo orders) — TINY size only via TINY-SIZE-ACK (0.01 lot) if that path is taken.
Demo execution runbook (device):
a. Owner VNC: turntable:28066 -> attach EA: right-click chart > Templates > bridge; Algo Trading button ON;
   confirm DLL prompt.
b. Verify bridge: netstat -tln | grep 15557 (device) + EA Journal shows ATS_Bridge init.
c. Executor stays PAPER until owner word; demo orders (if authorized) only via pass-set>0 + rung1 + market-open
   + explicit CONNECT MT5 word; every fill logged (slippage/latency/commission) — TD6 format.
d. STOP authority: STOP CAMPAIGN word; DD>20% hard halt (LN1).
OWNER BRIEF (2 lines): nothing is unlocked; the machine cannot place orders (rc=7 LOCKED, PAPER mode, pass-set=0);
fastest path to demo = owner attaches EA via VNC runbook (2 min) + owner words to unlock gates.

## FC2 — ACTIVATION PACKAGE LOCKED + MOCK REHEARSAL RE-PROOF
- Activation package: docs/preregistration + executor configs unchanged this cycle (ADDITIVE-ONLY R214);
  package remains LOCKED pending gates (no activation content changed).
- MOCK REHEARSAL: FD4 executes the repo test suite incl. mock/paper-mode tests (see FD checkpoint result);
  rc=7 adversarial re-proof carried (ATS_ALLOW_REAL_ORDERS=1 => exit 7) — re-affirmed by marker verification
  (v14_executor rc=7 LOCKED chain) this cycle on device.

## FC3 — LIVE SAFEGUARDrILLS LOCKED
- kill-switch / halt-guard: ARMED (rc=7 LOCKED chain verified on device).
- DD>20% hard-halt rule: armed at policy layer (LN1; no live PnL to trigger).
- Chaos drill execution deferred to FD3 (bounded pipeline/pusher restart drill — NOT MT5 restart this cycle,
  to preserve the freshly-won chart state; documented).
- One-Click Trading: OFF (Alt+T verified after each start; order-safety).
- Auto-update guard: chattr UNSUPPORTED on device fs -> ABSENT (disclosed); mitigation = wrapper + journal
  monitoring; residual risk owned.

## VERDICT
Demo readiness: NOT ARMED (gates 1-5 unmet: first-confirm NOT reached, pass-set=0 by owner word, rung1 pending,
EA bridge WAITING_FOR_EA). CONTINUE PAPER/DATA-ONLY accrual. No orders placed or possible this cycle.
Scrubbed; no credentials; no fabricated signals/orders.
