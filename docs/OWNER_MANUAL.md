# OWNER MANUAL — Auto_Trade_Skill forward campaign (v49.1)

Quickstart, troubleshooting, FAQ, kill procedures, reconcile — the single
operations reference for the owner. Machine state is repo-authoritative
(github.com/Dani-Devlop/Auto_Trade_Skill); this manual describes HOW to
operate and verify.

## 1. QUICKSTART (what is running, where)

- DEVICE: Railway container (reseau.proxy.rlwy.net:59322, SSH key-only).
  Code: /root/ats (git clone of origin/main). State: /root/forward_state
  (counters, bars, shadow journal, audit chain).
- SUPERVISOR: /root/ats/scripts/pipeline_loop.sh (detached, setsid nohup)
  — 17 supervised children, restart-on-crash with 5s->300s backoff.
  Key children: collector (data), executor (paper replay, 60s cycles),
  shadow engine (5-min real-quote fills), pusher (commit+push <=10min),
  alerts, autofire (hourly gate checker), gate_actions (hourly pre-staged
  events), kill_switch evaluator, reconcile (6h).
- VERIFY ALIVE (60 seconds):
  1) ssh device; cat /root/forward_state/heartbeat (fresh <60s)
  2) tail -2 /root/forward_state/logs/executor.log
     -> "279 scenarios (... AK 29 ...)" composition line
  3) python3 -c "import json,sys; sys.path.insert(0,'/root/ats/scripts');
     import v36k_audit as a; print(a.verify())" -> chain ok=true
  4) check GitHub: latest commits land <=10min (push-gate).
- INVARIANTS (always true, any violation = STOP and investigate):
  never_summed=true; forward_demo_trades=0; historical 8,125,655 untouched;
  pass-set=0; kill_switch armed (active=false unless tripped); rc=7 LOCKED.

## 2. TROUBLESHOOTING (symptom -> cause -> action)

- Heartbeat stale (>60s): supervisor died. Action:
  setsid nohup /root/ats/scripts/pipeline_loop.sh </dev/null >> \
  /root/forward_state/logs/pipeline_loop.log 2>&1 & then verify children.
- GUARD_DEFER in pipeline_loop.log: HOST load >8 (multi-tenant host).
  Bounded fail-open after 5 ticks (<=5min). NOT an outage; do not disable.
- Executor crash-loop: read logs/executor.log tail. Common causes:
  ModuleNotFoundError (wrong python — must be /usr/bin/python3), spec sha
  assert (data/preregistration file changed — RESTORE from git, never edit).
- Push failures: check credential FIRST (L27 lesson: push failures are not
  always lineage). token lives in .env (0600, never print).
- Shadow journal chain verify fails: DO NOT edit the journal. Raise incident
  (WM2 runbook), preserve state, restore from mirror (WE6 refuse-newer
  semantics protect the repo copy).
- Counters look wrong: they are recomputed IDEMPOTENTLY every cycle from the
  cells ledger. Never hand-edit. Cross-check with reconcile report.

## 3. FAQ

- Why does the executor restart every few minutes? The supervisor runs
  cycles with backoff; under host load the load guard defers restarts up to
  5 minutes (fail-open, R5). Accrual continues; cadence varies.
- What counts toward gates? ONLY bound-track forward trades after their own
  lesson-26 bind instant (R114). UNBOUND staged cells (AO/AP/AQ now) count
  NOTHING until you bind them (owner word required).
- What is rc=7? The structural no-orders lock. Any order-enabling env var
  makes services REFUSE to start (WE4 drills prove it). Real orders are
  impossible without: pass-set>0 + first confirm + trust-ladder rung + your
  explicit word (AUTONOMOUS DEMO / CONNECT LIVE / TINY-SIZE-ACK).
- Can I relax WR/PF/DD bars? Only by explicit owner word (RELAX WR40 /
  RELAX RR15 / KEEP BAR default). Nothing auto-lowers (R10).
- What happens when A-017853 reaches n>=30? The pre-staged DD-breach reject
  fires automatically (v44_gate_actions writes retirements.json only) —
  verbatim disclosure + commit + TG. No pre-apply before the live cross.

## 4. KILL PROCEDURES

- EMERGENCY STOP ALL (owner word STOP CAMPAIGN): kill supervisor by
  /root/forward_state/pids/supervisor.pid (exact PID, never pkill -f),
  then kill each child pid file. State is safe (append-only ledgers).
- PAUSE JUST THE EXECUTOR: kill $(cat /root/forward_state/pids/executor.pid)
  — supervisor restarts it; to keep it down, stop the supervisor first.
- KILL-SWITCH (halt new entries): write the manual KILL file per
  scripts/v45_kill_switch.py contract, or flip kill_switch_state.json
  active=true (executor consumes it as halt-before-compute). DD-halt 15%
  from session peak fires automatically in the shadow engine.
- RESUME after kill: remove the KILL file / set active=false with an owner
  word; verify heartbeat + executor composition line; commit the state.

## 5. RECONCILE (daily, 5 minutes)

1) Run: /usr/bin/python3 /root/ats/scripts/v45_reconcile.py --root
   /root/forward_state --once  -> expect "reconcile OK ... mismatch_count=0".
2) Verify counters invariants (section 1 list).
3) Verify journal chain: v45_shadow_engine.journal_verify(path) -> ok=true.
4) Verify audit chain: v36k_audit.verify() -> ok=true.
5) Check GitHub push freshness (<=10min) + secret-scan CLEAN.
6) Review sustain-100 progress (strict BROKER_DEMO_M1 signals in journal)
   and gate distances (v38_autofire_latest.json: n_at_or_above_30).

## 6. ACTIVATION GATES (what unlocks what)

- AUTONOMOUS DEMO (rung1): requires pass-set>0 AND first confirm (a cell
  passing n>=30 + ALL frozen gates on LIVE counters) AND trust-dossier
  delivered (v49.1 WB5) AND your explicit word. NOT satisfiable today
  (pass-set=0; first-confirm NOT MET) — the dossier exists for readiness.
- TINY-SIZE LIVE (rung2): demo campaign pass + your word TINY-SIZE-ACK.
- SCALE (rung3): never auto-advanced (R111).
- Day-30 contingency: 2027-01-11 (no decisions beyond ruin defaults, R131).

## v51.1 addendum (3Y cycle-1, 2026-12-24)

- STATE NOW: 299 executor scenarios; bound confirmatory tracks AJ(9)/AK(29)/
  AO(19)/AQ(1)/AD(2) accruing since their verbatim bind instants (latest AD
  2026-12-23T23:32:26Z); INERT research stagings AS(18)/AT(2)/AU(1) await
  owner words + SPA defenses. counters fwd=21 res=116 demo=0; pass-set=0.
- VERIFY ALIVE unchanged (manual section 1) — expect composition line
  "299 scenarios (... AJ 9 / AK 29 / AO 19 / AQ 1 / AD 2 ...)" and
  ad_bound=2026-12-23T23:32:26Z in the executor log.
- NEW OWNER WORDS this cycle: BIND CONFIRMATORY (executed), ACCEL
  (T3 gate re-verified 3/13, $5M unchanged), GATE MONITOR + FIRST-CONFIRM
  (armed; fires only at live n>=30 cross), TRUST DOSSIER v3 (delivered).
- WHAT TRIGGERS THE NEXT OWNER DECISION: an ACTIVE cell reaching n>=30 on
  LIVE accrual => gate fire => first-confirm PROPOSE (TG + chat) => owner
  words AUTONOMOUS DEMO / TINY-SIZE-ACK etc. Honest ETAs: A-017853 dist 9
  (>=4.8d lower bound), V10-022775 dist 11 (>=6.5d).
- ROLLBACK: heal_backup_v51/ holds the pre-AD-bind executor bytes; the bind
  pin is a one-line constant (TRACK_AD_FORWARD_START_UTC) — reverting it
  returns the executor to UNBOUND without touching counters (counters are
  append-only; frozen rows never rewritten).

## PHASE 4C (v47.1) cycle-1 addendum — what changed for the owner (2026-12-24)

- Composition 378 -> 379: Track GC bound (1 cell: TRACKGC-001-BKE-DIV5-AVAXUSDT — the first
  BOOK-BASED strategy in the device: Wilder RSI divergence, accrual-only, SPA pending,
  forward-gated like every track). No behavior change for you: no orders, rc=7, pass-set=0.
- PRE-DEMO GATE still BLOCKED with the same 4 blockers (first-confirm / pass-set=0 /
  no real demo fills / owner word). The ETA improved: Track C cell V10-022775 passes ALL
  gate metrics at n=20 and reaches 30 ≈2026-12-29 (2.57 signals/day) — the earliest
  possible first-confirm in campaign history.
- Your decision menu is unchanged: AUTONOMOUS DEMO / CONNECT MT5 / TINY-SIZE-ACK /
  PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR (recommended default) /
  ACCEPT_HONEST_ZERO / RAISE FORWARD N / RETIRE F / STOP CAMPAIGN.
- What we did this cycle (summary): 11 classic book strategies implemented from book specs
  and mined at the frozen bar (1 survivor, bound); 5,120-config mining round-6 (honest
  zero); 320 hybrid configs (honest zero); ML meta-label on 213 pools (honest zero);
  confirmatory permutation test CONFIRMED (perm_p 0.0001); suite 719/0; audit chain
  verified; 3 bind defects found and repaired fail-closed (zero drift).

## v54.1 addendum (2026-12-26) — NEWS-VETO + GUARDRAILS + TAKEOVER CONTRACT
- News-veto: ±30min high-impact calendar blocks (fail-closed if calendar unknown);
  social claims need >=2 independent PRIMARY/SECONDARY sources or official anchor
  else IGNORED+logged; sentiment blocks only on strong opposition (both directions);
  vol/regime vetoes default OFF pending owner words (held-out: BTC FAIL / ETH PASS).
- Guardrails: independent RiskManager pre-order (BLOCK final: duplicate-id, size,
  fat-finger 1%, risk 1%, heat 3%, daily-loss 5% halt); kill-switches (daily-loss /
  stale-feed 120s / duplicate stream) with flatten, exits never blocked;
  exchange API trade-only + withdrawals-disabled + IP-whitelist; sshd key-only.
- Takeover contract: deliver `.newendpoint` (chmod 600: NEW_SSH_HOST/PORT/USER/
  PASSWORD) => `python3 scripts/v541_ta0_probe.py` => AUTH_OK_HEALTH gates
  TB0-TB4; MT5 relogin is owner VNC action; EA attach then 15557 LISTEN check.

## v55 OWNER MANUAL addendum (PHASE 7A-FULL cycle-1, 2026-12-28)

- DEVICE IS LIVE AGAIN: SSH supervised + OOM-protected; 9 programs under supervisord (sshd, pipeline[collector/executor/alerts/tg_daily/z8], pusher, gate_loop hourly, onchain_loop 900s, confluence_loop 120s, news_veto_loop 900s JOURNAL-ONLY, metatrader). State pushes to GitHub every 5 min; PUSH-GATE FRESH observed.
- WHAT GOT FIXED THIS CYCLE: device MT5 exes were git-LFS pointers (root cause of terminal FATAL) — restored + sha-verified; ATS_Bridge.ex5 compiled (0 errors); forward_state reseeded 304 files counters-EXACT; 4.07-day outage gap journaled; pusher auth healed; Track TY 13 bound (composition 394) with forward starts pinned to the observed first cycle.
- YOUR ONE MANUAL STEP: VNC (turntable.proxy.rlwy.net:31442) -> MetaTrader terminal is already running -> open/verify EURUSD M1 chart -> drag Experts/ATS_Bridge onto it -> tick Allow DLL imports -> confirm the Experts tab shows the bridge green -> then port 15557 serves DATA-ONLY M1. Demo login (10013976002 @ MetaQuotes-Demo) is pre-written in config/common.ini — verify the terminal shows the account connected.
- WORDS THAT CHANGE STATE (none issued this cycle): AUTONOMOUS DEMO (still blocked: pass-set=0, first-confirm ABSENT, portfolio p_ruin 0.9061 REFUSE), ACCEPT_HONEST_ZERO (standing recommendation at Day-30 2027-01-11), STOP CAMPAIGN. KEEP BAR remains the default.
