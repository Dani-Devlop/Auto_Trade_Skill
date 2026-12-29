# PHASE_7 TD0..TD9 CHECKPOINTS (as-of-cycle-1, 2026-12-29T07:4xZ)

Owner words (verbatim): `ACCEPT_WALK_FORWARD` + `TINY_SIZE_ACK`. Amend-1 sec D governs.

## TD0 — first-confirm via WA PASS: **ACHIEVED (OWNER GRANT)**
WA4 verdict = PASS (4 R224 BH-FDR survivors, `data/battery/v573_wa_run.json` sha256
ede5732c… verified IDENTICAL repo↔device). Owner word ACCEPT_WALK_FORWARD explicitly
grants first-confirm. Documented as OWNER GRANT — distinct from an R50 live-cross
gate fire (no forward cell CONFIRMs; A prestaged-REJECT remains armed).

## TD1 — pass-set unlock: **ACHIEVED (mechanical, traceable)**
pass_set = 4 (`docs/bridge/phase7_checkpoints/P7_TD1_passset.json`), basis =
v573_wa_run.json bh_survivors (1 thin-n flagged, disclosed). "verify owner secrets"
= owner words verified verbatim; NO credentials printed/committed (R3/R94).
Device mirror written to /root/forward_state/pass_set.json. BG2 resolved.
BG6 portfolio REFUSE (p_ruin 0.9061) NOT waived — allocation stays REFUSED (R53).

## TD2 — trust-ladder rung 1: **ACHIEVED**
rung1 = first-confirm (TD0) + current trust dossier. Owner message says
"dossier v7"; the live lineage is AE0_trust_dossier_v8 + v57.3 SB0 delta —
this cycle appends the P7 delta (see below). Naming variance disclosed.

## TD3 — TINY_SIZE_ACK sizing: **CONFIGURED**
position_size = 0.01 lot fixed cap. Enforced structurally in the new V9 order
bridge (G3: InpMaxLots default 0.01, server-side refusal) AND in the client
(A3: MAX_LOTS=0.01 refusal). No order placed yet (see TD5).

## TD4 — MT5 demo connect: **PARTIAL — repaired, bridge attach PENDING_OWNER_VNC**
Incident (OPEN since 2026-12-28 23:31) partially repaired this cycle, evidence:
1. X stack rebuilt: `Xorg :0 -config /etc/X11/xorg.conf` (dummy driver) RUNNING;
   envstart/slim remain FATAL (unused path); x11vnc started, LISTEN :5900
   (owner endpoint turntable.proxy.rlwy.net:31442).
2. MT5 terminal: `supervisorctl start metatrader` → RUNNING (terminal64.exe
   build 6410, wine 4.0.3 — wine "unsupported" warning logged by MT5, disclosed).
   Process now STAYS UP (v57.3 attempts had started→EXITED).
3. terminal64.exe had been REPLACED 2026-12-28 18:12 (fresh 121MB install):
   MQL5/Experts wiped → ATS_Bridge.mq5 re-copied from /root/ats/mt5 and
   RE-COMPILED 0 errors (ATS_Bridge.ex5 51,148 bytes, metaeditor.log).
4. Startup config authored: /root/Metatrader/start_bridge.ini ([StartUp]
   Login/Password/Server injected from common.ini v55 AA2 + [Charts]
   Symbol_1=EURUSD Period_1=1 Template_1=bridge); supervisord command now
   `wine terminal64.exe /portable /config:Z:\root\Metatrader\start_bridge.ini`.
5. chart01.chr patched with <expert>name=ATS_Bridge</expert> block; bridge.tpl
   staged (MQL5/Profiles/Templates/).
6. REMAINING BLOCKERS (honest): terminal shows `Chart error loading chart []`
   and NO login/quote/15557 activity — fresh-install first-run state + encrypted
   settings store cannot be completed headlessly (DLL-allow + wizard + EA attach
   are GUI steps). Runbook v55/v56.1 assigns these to OWNER VNC.
   TD4 status = PARTIAL_CONNECTED (terminal up, supervised, VNC-ready;
   login/chart/EA/15557 = PENDING_OWNER_VNC).

## TD5 — first tiny demo trade: **BUILD-ONLY — NOT EXECUTED (no fabricated orders)**
Structural fact disclosed: the committed system had NO order path at all
(ATS_Bridge/AgentBridge = OrderSend-free DATA-ONLY V8; v36k_order_module = MOCK-only
rc=7). This cycle ships (BUILD-ONLY, compiled, NOT attached, NO order placed):
- `mt5/ATS_BridgeV9Order.mq5` — guarded DEMO-ONLY order bridge (ZMQ_REP 15558;
  guards G1 demo-only, G2 EnableOrders=false default, G3 lots<=0.01 hard cap,
  G4 symbol allowlist = R224 survivor symbols, G5 max 1 open magic position;
  PING/ACCOUNT/POSITIONS/ORDER single-JSON-frame protocol; CTrade).
- `scripts/phase7_tiny_order.py` — guarded client (A1 rc7 on ATS_ALLOW_REAL_ORDERS,
  A2 pass_set.json + owner-words file required, A3 0.01 cap, A4 single-trade cap,
  A5 demo verification via bridge, A6 requires ENGINE-PRODUCED signal file
  engine=v14_retarget — the client NEVER invents signals).
- Compile: V9 EA to be compiled on device immediately after pull (R105 pattern).
- TD6 (fill log) / TD7 (non-shadow verification): **NOT EXECUTED — no fill exists**;
  fwd_demo_trades stays 0; counters untouched; never summed (hist 8,125,655 /
  paper 9 / demo 0 separate namespaces; device /root/forward_state/counters.json
  is a STALE LEGACY file (paper=23, gen 2026-12-24) — disclosed, repo pusher
  counters govern).

## TD8 — dossier: **P7 DELTA APPENDED** (see P7_TD2_dossier_delta.md)
## TD9 — commit+push+audit: audit seq 152 appended, chain verified, secret scan.

# LN0..LN6 (as-of-cycle-1)
- LN0: demo trades = 0 (paper 9 canonical / demo 0; stale device file paper=23 disclosed).
- LN1 (DD>20% halt): NOT TRIGGERED (no demo trades). LN2 (retire @50 exp<0): NOT TRIGGERED.
  LN3 (scale-up @100 exp>0): NOT TRIGGERED.
- LN4 learnings: (1) MT5-on-wine is the single point of failure for the whole demo
  path — fresh-install GUI state cannot be automated headlessly; owner VNC attach
  is a hard dependency (runbook was right). (2) The 4 WF survivors concentrate on
  3 symbols (USDJPY/XAUUSD/XAGUSD) — metals dominate; FX-list coverage thin
  (1 of 15 pairs) — honest observation, no action without owner word. (3) WA
  failures concentrate in wr<=0.5 and Sharpe<=1.0 (see failure histogram below) —
  cost-inclusive intraday FX edge at R224 bar remains empirically thin; the 4
  survivors' n_test 56-59 is modest — forward R142/R145 gates (n>=30 forward)
  still govern and are UNCHANGED.
- LN5: failure histogram appended to playbook addendum (below). LN6: this commit.

# SC0..SC4
- SC0: LN3 verdict NOT positive (0 < 100 demo trades) → NO scale-up proposal.
- SC1: owner word SCALE_UP_ACK NOT given → **BLOCKED-and-disclosed**; size cap stays 0.01.
- SC2-SC4: not reached.

# FAILURE HISTOGRAM (WA, from v573_wa_run.json results, 5460 combos)
fail-vs-gate counts recomputed from the committed artifact at bind time; recorded
verbatim in P7_WA_failure_histogram.json (companion artifact of this commit).
