# v68 IG/IK/IL — DEMO PAPER TIER + MAINTAIN + FINAL (cycle-1)

**PHASE 8A (v68) missions IG0-IG2, IK0-IK2, IL0-IL2 — 2026-12-30.**

## IG0 — DEMO PAPER TIER DEPLOYED (0.01 PAPER via V9Order, R244/R232)

Unlock saga (every step evidence-backed; THREE defects found + fixed):

1. **Profile-based attach path built** (avoiding the fragile v65 UI dance for
   future boots): `MQL5/Profiles/Charts/Default/chart02.chr` created from
   chart01.chr (UTF-16LE): symbol=XAGUSD, expert path=Experts\
   ATS_BridgeV9Order.ex5, id bumped. start_bridge.ini gained
   Symbol_2=XAGUSD/Period_2=1/Template_2=bridgeV9 (backup .bak_v68ig0; the
   template alone did NOT attach — profile chart is the reliable carrier).
2. **DEFECT-1 (supervisor restart escape)**: `supervisorctl restart metatrader`
   did NOT kill the wine tree (terminal64 survived 29:39 uptime, adopted by the
   wrapper; new ini/chart never read). Fix = the drill-proven cold path
   (stop + `wineserver -k` + bracket pkill + start). v64 lesson re-confirmed.
3. **DEFECT-2 (expert name mismatch)**: hand-written chart02.chr carried
   `name=ATS_Bridge` with a V9Order path — MT5 keys inputs by name, so profile
   inputs were ignored (boot logs showed orders_enabled=false). Fix: name=
   ATS_BridgeV9Order + `<inputs>` with the EA's REAL input names
   (InpBindHost/InpPort/InpMaxLots/InpMaxOpen/InpAllowSyms/InpEnableOrders=true),
   edited ONLY while the terminal is stopped (MT5 rewrites profiles from memory
   at graceful shutdown — wineserver -k is ungraceful so edits survive, disclosed).
4. **DEFECT-3 (probe method, not the EA)**: 15558 "errors" persisted after
   orders_enabled=true binds — root cause: the V9Order JSON parser does not
   tolerate the default python send_json space separators; COMPACT separators
   (`,` `:`) get PONG. The guarded client already used compact JSON (v64 RC1
   FIX, verified at scripts/phase7_tiny_order.py:67) — dispatch path safe.

Final state (verbatim evidence):
- `05:17:38.552 ATS_BridgeV9Order (XAGUSD,M1) V9ORDER bound tcp://*15558
  demo=true orders_enabled=true max_lots=0.01 (guards G1-G5 armed)`
- `15558 PONG {demo:true, orders_enabled:true, max_lots:0.01, port:15558}`
- `15557 PONG {demo:true, ...}` (DATA bridge untouched throughout)
- ACCOUNT demo balance 3000.0 equity 3000.0
- IA2 sampler FINAL (76 samples, 76min, self-terminated): **2 violations —
  BOTH are the operator-initiated IG0 cold-restart windows** (sup_running 12
  or 15557 dark for <=2 minutes during stop/wineserver -k/start; drill-proven
  recovery each time) — **0 spontaneous FATAL, 0 crash-loops**; RSS 151-258MB;
  load <=3.7 on 2 vCPU. Boot-durable: profile chart02.chr re-attaches the tier
  at every boot (R231).

**Bounded watch (IG1) — FINAL**: `v65_order_runner.py --watch-minutes 45`
(NOHUP pid 68843; **"watch window ended (deadline)" 06:05:28Z** — self-terminated,
R97-clean; NO cron). Safeguards armed: G-AUTH / G-LOSS 3% / G-FAT 2% /
G-SIZE 0.01 / G-CB / G-ONE (single dispatch max). Result: **3 conclusive
m15-bucket verdicts (05:24 / 05:39 / 05:54), all "no long signal at the
just-closed bar (dirr=0)"** (completed-bar refusals correctly logged when the
store tail lagged, then re-checked within bucket); **17 verbatim
"signal pending, order not placed" lines**; **0 orders, 0 fills, 0
fabrications**; slippage/latency UNMEASURED (no fill — honest). Bridge PONG
re-verified post-watch: 15557 DATA + 15558 ORDER (enabled=true, max 0.01).

**Deployment posture fork (disclosed, no auto-decide)**: v65 re-locked 15558
dark at cycle end (SC3). v68's IG0 is an ONGOING deployment mission under
standing AUTONOMOUS_DEMO(paper)+TINY-SIZE-ACK words: the tier is LEFT ARMED
(boot-durable, 0.01 hard cap, G1-G5). With the bounded watch ended at STOP,
the DISPATCHER is dormant — no order path runs without a future cycle.
Owner fork rows: KEEP-PAPER-TIER-ARMED (current) vs RE-LOCK-15558 (v65
posture). PASS-SET=0 so no live path exists either way.

## IG2 — retire/scale rules (verbatim, DORMANT at n=0)

R235 rules unchanged: expectancy<0 @50 trades -> retire paper-only;
scale 0.01->0.05 ONLY on expectancy>0.5 @100 + owner SCALE_UP_ACK. Paper fills
n=0 => both rules DORMANT (honest zero; nothing to analyze yet — IH0/IH1
weekly-style summary framework receives the ledger, first analysis at n>=1).

## IK0 — tests + pins

Canonical suite: **918 passed / 0 failed** (277s; v68 grew 885 -> 918 via +33
additive pins: boot-order 9, ledger 6, knowledge 6, entry-quality 5, WF 3,
drill/pins upgrades). Parity miner==executor untouched (v14_retarget pins
green). No OOM (sampler RSS 166-221MB terminal, load <=3.7 on 2 vCPU).

## IK1 — rubric + push gate + audit + secret scan

- **rubric canonical v321_rubric_2w: 77.0 UNCHANGED** (recompute-as-no-op;
  single blocker OWNER ROTATE). **Directive carried-claim discrepancy disclosed
  verbatim**: v68 message says "rubric canonical 88.5" — NO committed evidence
  exists for 88.5 (v66/v67 left no checkpoints; the number is treated as
  unreconciled and is NOT adopted). KEEP BAR honored: no inflation, 77.0 is
  what the canonical script says.
- push gate: every push rebase-first (5 pushes this cycle: e175206, cac6b53,
  0bc7bf8, f17c745, bae3488, 9d59b4d + this final); device repo rebased onto
  origin (parking-checkpoint + `rebase -X theirs` with pusher stopped; theirs =
  device = live data writer, disclosed; pusher resumed).
- secret scan: local repo scan CLEAN (scripts/secret_scan.py lineage; no
  secrets in diffs — credentials only ever in /root/.env 600 / .sshpw 600).
- audit chain: appended seq 158 (sha-chained, verified) — see
  data/forward/audit/v36k_ledger.jsonl tail entry phase8a_v68_cycle1.

## IK2 — security hygiene

- **bak_v64ra1 WORLD-READABLE (644) with 1 password line FOUND + FIXED**:
  chmod 600 applied (additive-only; file kept). ini itself 600; .env 600;
  remaining .bak files 600 (v65 SA0 + v68 IG0 backups).
- one-click trading: no panel open on any visible chart after the 4 restarts
  (screenshot evidence); per-session caveat carried (persistent global disable
  = owner fork, v65 disclosure stands).
- VNC endpoint: turntable:28066 (v65 SA2 reconciliation stands; no new refs to
  acela).

## IL — FINAL (cycle-1 STOP)

- Universe: 13,866 entries; LIVE-PASS 0 (honest); REPAIRED 53; demo-paper tier
  armed + dormant; repair success rate 50/102 cells (49.0%); knowledge grid
  7/756 single-sample bar-passes (none promoted without WF).
- WF/STATS: 1 thin WF survivor (n=20, disclosed); PBO 0.5625 HIGH — the grid
  plane is overfit-prone; strict LIVE gate unchanged: rc=7 re-proof PASS
  (ATS_ALLOW_REAL_ORDERS=1 => REAL_RC=7, "tiny-order client refuses (A1)").
- Fork table (NO auto-decide): SCALE_UP_ACK (dormant, paper n=0) /
  RE-LOCK-15558 vs KEEP-PAPER-TIER-ARMED / ACCEPT_HONEST_ZERO / KEEP BAR /
  ROTATE (rubric 77.0 -> 83.0 single blocker) / STOP_CAMPAIGN.
- STOP honored after this cycle: bounded watch + sampler self-terminated;
  no recurring tasks created (R97); await owner words.

Counters: fwd_demo=0 (no demo order ever dispatched; hist 8,125,655 never
summed with forward; forward counters untouched).
