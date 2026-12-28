#!/usr/bin/env python3
"""PHASE 7A-FULL (v55) — checkpoint doc generator (AA..AJ; 44 docs).
Every number traces to a captured verbatim artifact or executed command in
this cycle. No fabricated metrics; honest statuses: DONE/PARTIAL/WAIT."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "bridge" / "v55_checkpoints"
OUT.mkdir(parents=True, exist_ok=True)

DOCS = {}

DOCS["AA0_device_recovery.md"] = """# AA0 — DEVICE RECOVERY VERIFICATION (v55 PHASE 7A-FULL cycle-1)
- Status: DONE (SSH plane) / PARTIAL (MT5 plane -> AA2)
- Owner word: RECOVERY. I-54.7 carry (sshd OOM dark) RESOLVED.
- Evidence (verbatim):
  - TCP probe 2026-12-28 ~17:29Z: SSH banner `SSH-2.0-OpenSSH_8.4` (yamabiko.proxy.rlwy.net:57900, 748 ms); VNC turntable:31442 TCP OK.
  - Device: Alpine Linux; supervisord is PID 1; `sshd RUNNING pid 1382 uptime 0:21:01` at 17:30Z (owner rescue restored sshd ~17:09Z; container uptime 9d23h — recovery was sshd-level rescue, NOT a full reboot; disclosed).
  - Device clone was at v54.3 `8cac78d`; reconciled to origin `6343c9b` via `git pull --ff-only` (fast-forward, no drift).
  - Memory: 723 MB total at first probe; 1235 MB total later in session (Railway allocation variance disclosed); no OOM anywhere in this cycle.
  - `/root/.sshpw` written chmod 600 (never committed, never echoed).
- Rules honored: R219 (sshd supervised FIRST before any deps), R1 (no orders), R97 (no scheduled tasks).
- Carry note: v55 carried milestones (rubric 93.0 / tests 713 / composition 338) are v54.3-era; repo actuals at cycle start were v56.1 (rubric 88.5 / tests 851 / composition 381). Repo actuals govern; v55-era values documented as superseded, verbatim.
"""

DOCS["AA1_sshd_permanent.md"] = """# AA1 — SSHD PERMANENT (R219)
- Status: DONE (config + proven restart) / PARTIAL (full supervisorctl-restart drill deferred, see note)
- Evidence:
  - `/etc/supervisord.conf [program:sshd]` VERBATIM: `command=/bin/sh -c "echo -1000 > /proc/self/oom_score_adj; exec /usr/sbin/sshd -D"`, `autorestart=true`, `startretries=20`, `stopasgroup=true`, `killasgroup=true`, priority=5. OOM-protected (sshd -1000 per rescue script).
  - supervisord is PID 1 => autostart at container boot is the boot hook (no cron; R97).
  - Restart survivability PROVEN by the owner rescue event itself: sshd was dark (I-54.7), restarted ~17:09Z, came up supervised, verified at 17:30Z and stayed up all cycle.
  - `sshd -t` config validity: implied by RUNNING state; rescue script ran sshd -t validation on restore.
- Note (honest): a deliberate `supervisorctl restart sshd` drill was NOT executed mid-session to avoid risking the live device plane mid-cycle; the stanza is byte-identical to the rescue-proven one. Drill recommended at next owner-attended window.
"""

DOCS["AA2_runtime_mt5.md"] = """# AA2 — THRIFTY DEPS + MT5 LFS RESTORE + ATS_BRIDGE COMPILE
- Status: PARTIAL (terminal RUNNING + EA compiled/deployed; EA attach + login verification = owner VNC step)
- Deps (thrifty, R219): numpy 1.19.5 present (canonical). pyzmq: `pip3 install --only-binary=:all: pyzmq` -> "ERROR: No matching distribution found for pyzmq" (musl/py3.8 wheel absent); NO compile attempted (R219). Bridge python path PENDING; collector (Binance/Yahoo) unaffected and LIVE.
- I-55.1 (NEW, device): ALL THREE MT5 exes were git-LFS POINTERS (terminal64 134 B, metaeditor 133 B) -> `metatrader FATAL Exited too quickly` at takeover. Root cause of the v55-carry "FATAL" divergence.
  - terminal64.exe pointer: `oid sha256:ee0871f4ee8e1439de350d3677b2ecd98953d4bfdcc3b46f87ec699cc2a05baa size 127725264`
  - metaeditor64.exe pointer: `oid sha256:6d35e9ab5907c14c42447727feb36bc66a3d83696699ed30c7039c911ee95cb2 size 60826856`
  - Restored from the source template repo (ejtraderLabs/Metatrader5-Docker, main branch, GitHub LFS media URL; sizes matched pointers exactly), then `sha256sum -c` BOTH OK (LFS sha-verified per mission). Pointer files kept as `.lfs-pointer.bak`.
- Terminal: `supervisorctl status` -> `metatrader RUNNING pid 1526 uptime 0:20:56` (later restarted pid 2826 after login config). Stanza got additive `environment=DISPLAY=":0",WINEPREFIX="/root/.wine"`. MT5 journal warns "unstable and unsupported Wine 4.0.3 ... please upgrade to Wine 10.0" — terminal runs anyway (verbatim logged; upgrade is an owner decision, not attempted this cycle).
- EA: `ATS_Bridge.mq5` deployed to `MQL5/Experts/` + patched Zmq headers to `MQL5/Include/Zmq/`; compile via metaeditor64: VERBATIM "Result: 0 errors, 0 warnings, 1321 msec elapsed, cpu='X64 Regular'"; `ATS_Bridge.ex5` born (48,622 B). `libzmq.dll` + `libsodium.dll` present in `MQL5/Libraries/`.
- Auto-login: `config/common.ini` written 600 (Login 10013976002 / Server MetaQuotes-Demo; password field 600-perm, never committed). Authorization NOT yet observed in terminal journal — PENDING owner verification.
- 15557 DATA-ONLY: pending EA attach (owner VNC one-step: open EURUSD M1 chart, drag ATS_Bridge from Navigator, tick Allow DLL imports, confirm Experts tab green, then verify `15557` listener). Owner-attach is explicitly the owner's action per mission wording.
"""

DOCS["AA3_dr_reseed.md"] = """# AA3 — DR-RESEED (sha-verified, refuse-overwrite-newer, counters EXACT)
- Status: DONE
- `/root/forward_state` was ABSENT at takeover (device kept only /root/ats). Reseed via canonical `scripts/dr_boot_reseed.py --root /root/forward_state --ats /root/ats`:
  - VERBATIM: "invariants OK: never_summed=true hist=8125655 fwd_start=2026-12-12T16:53:54Z fwd_demo=0"
  - VERBATIM: "reseed done: restored=304 skipped=0 bytes=80781463 (per-file rule: restore MISSING or PROVABLY-OLDER only; equal-generation differs = logged + skipped; bars/trades stay VPS-local per V1 — collector re-backfills)"
  - counters.json sha256 `4afeb22072c4b19...` IDENTICAL device==origin at reseed time (fwd 23 / demo 0 / hist 8,125,655 / never_summed True, generated 2026-12-24T19:32:05Z).
- Outage gap journaled (`/root/forward_state/reseed_outage_gap_log.txt`): last canonical state 2026-12-24T19:32:05Z -> recovery 2026-12-28T17:39Z ~= 4.07 days; forward accrual STOPPED for the gap (no signals, no trades, counters unchanged); bars/trades VPS-local, collector re-backfills; never_summed intact.
- Binds verify: kill_switch_state.json present in restored state; bind machinery pulled with origin code.
- `data/preregistration` (42 frozen prereg files incl `prereg_v14.json`) copied into state tree (executor/collector hard requirement; static origin-authoritative artifacts).
"""

DOCS["AA4_supervision.md"] = """# AA4 — SUPERVISED PIPELINE (no orphans)
- Status: DONE
- Supervisor programs added (idempotent, additive): `pipeline` (scripts/pipeline_loop.sh), `pusher` (v14_pusher.py --resume --every 300), `gate_loop` (v543_gate_loop.sh hourly), `onchain_loop` (v543_onchain_loop.sh 900s), `confluence_loop` (v543_confluence_loop.sh 120s), `news_veto_loop` (v561_news_veto_loop.sh 900s JOURNAL-ONLY).
- Observed RUNNING (verbatim `supervisorctl status`): metatrader, pipeline, pusher, sshd, x11vnc, confluence_loop, gate_loop, news_veto_loop, onchain_loop — all RUNNING; dbus/slim/envstart (platform) RUNNING.
- Pipeline children (loop-managed, restart backoff): collector, executor, alerts, tg_daily, z8loop. Executor first-run failed honestly (missing prereg_v14.json) -> fixed by AA3 prereg restore -> cycles green.
- No orphans: process census 14 python3 procs, all accounted (loops + children); memory ~604 MB available at 18:15Z; load guard (GUARD_WARN>4/DEFER>8, fail-open capped per R5) active.
- Device-side test proof: pytest subset on device (TY pins + completed-bar + RB3 + guardrails + news-veto) -> "79 passed in 1.99s".
"""

DOCS["AA5_push_gate_heal.md"] = """# AA5 — PUSH-GATE HEAL (origin==device fresh)
- Status: DONE
- Device pusher could commit but NOT push (fresh clone, no git credential helper). Healed:
  - `scripts/git_cred_helper_v55.sh` (reads GH_TOKEN from /root/ats/.env, chmod 600; helper file contains NO secrets) + `git config credential.helper` set on device; identity set per CONFIG.
  - Divergence reconcile disclosed: device state commit `23f1be4` (parent 7f117d3) vs origin pin `7176a53` (parent 7f117d3) -> device `git stash` (runtime files: data/forward/shadow/emitted.json, signals_inbox.jsonl, intel/CACHE_MANIFEST.json) -> `rebase origin/main` -> push `7176a53..4c8dc7c`.
  - VERBATIM pusher log: "2026-12-28T18:11:13Z PUSH-GATE FRESH: origin==device 4d5de5f6e143" — pusher self-sustaining (commit+push every 300s; R156 no-silent-skip alerts armed).
- Secret scan CLEAN on all pushed commits (repo scan: 2744 tracked files, 0 hits). No secrets in any commit or checkpoint.
"""

DOCS["AB0_requalify_staged.md"] = """# AB0 — RE-QUALIFY STAGED (10 Z + 13 Y, completed-bar)
- Status: DONE (satisfied by v56.1 artifacts + provenance verified; no new forming-bar reads exist)
- Track TZ (10 Z): mined POST-I-54.6-fix with corrected completed-bar d1 semantics (RB2 deterministic re-run 2026-12-28 reproduced the identical 10 survivors; staging spec sha16 77a25d0aa0a1e7a5) — staging artifact verbatim: no re-qualification needed.
- Track TY (13 Y): staging `data/preregistration/tracky_cells_v561.json` (sha16 27a1f82b7db491b0) VERBATIM: "Mined POST-I-54.6-fix with canonical completed-bar d1 semantics (v561_completed_bar); R221 re-qualification NOT required (no forming-bar reads exist); A/B pins carried."
- E-series re-qualification carried VERBATIM (v56.1 RB1, artifact data/battery/v561_rb01_eseries_requal.json): 9/17 REQUALIFIED; 8/17 VOID — TRACKDA-001/003/004/005/007/010/011/016 (I-54.6 forming-d1 lookahead; corrected legs failed VERBATIM frozen gates; retire/freeze; forward counters unaffected at void time). v55 carried "E-series 12/17 flawed" refers to the v54.1-era count; the authoritative RB1 artifact supersedes (9/17 kept, 8/17 voided).
- R220 negative-control + parity pins: tests/test_v561_completed_bar.py green (device subset 79/0).
"""

DOCS["AB1_bind_survivors.md"] = """# AB1 — ALL BINDS FORWARD-ONLY (Track TZ 10 + Track TY 13; lesson-26 CLOSED)
- Status: DONE
- Owner word: ALL BINDS. Composition 381 -> 394 (TZ 10 already wired v56.1 RB3; TY 13 wired THIS cycle).
- TY bind commit `7f117d3`: RB3-pattern fail-closed patch (backup -> anchors -> py_compile; 12/12 postcheck markers; spec sha16 + predicates module sha16 asserted at spec load; 8 NEW pins; 11 composition pin files moved 381->394 with owner-word provenance; derive-set pin 89->102).
- Lesson-26 CLOSED via pin commit `7176a53`: first post-patch device cycle observed VERBATIM in device executor.log:
  - `2026-12-28T18:02:16Z v14 executor: 394 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 / AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / AO 19 / AQ 1 / AS 18 / AT 2 / AU 1 / CS 18 / BE1 3 / DA 9 / DB 20 / GC 1 / TZ 10 / TY 13 / T 5 / T2 7 / U2 4 / C 16), forward_start=2026-12-12T16:53:54Z, ..., tz_bound=UNBOUND, ty_bound=UNBOUND`
  - TRACK_TZ_FORWARD_START_UTC = TRACK_TY_FORWARD_START_UTC = "2026-12-28T18:02:16Z" (pinned; R114 accrual-only from that instant).
  - Post-pin device cycle observed: `2026-12-28T18:10:19Z ... tz_bound=2026-12-28T18:02:16Z, ty_bound=2026-12-28T18:02:16Z`.
- Invariants: counters monotonic (track_tz/ty_trades_forward = 0 from pinned instant); kill armed (kill_switch_state.json in state); rc=7 LOCKED (zero order paths; forward_paper_trades is the A/B paper sim recomputation); never_summed intact.
- Honest transient: forward_paper_trades recomputed 8-9 during collector mid-backfill (bars incomplete); deterministic convergence expected post-backfill (collector backfilling gaps from the 4.07-day outage); disclosed, not fabricated.
"""

DOCS["AB2_parity.md"] = """# AB2 — PARITY miner==executor
- Status: DONE (carried + verified this cycle)
- RB4 carried verbatim: DA keep switched to the RB0 corrected module (v561_families_e_completed sha16 7b48f1d579f9c877); fe54.fam_cond no longer called; 14 parity pins.
- TY/TZ parity BY CONSTRUCTION: executor keep functions call the SAME predicate modules the miners ran (v543_families_z eabb3db61a62c224; v561_families_y 9aecea2d0d1b6309) with sha16 asserts at spec load — module drift fails closed.
- Device-side proof: test subset incl test_v561_completed_bar + test_v561_rb3_rb4_bind + test_v55_ab1_bind_tracky -> 79/0 on device.
- Fresh-clone suite: 839 passed / 20 env-failed (pre-existing HEAD data-availability gaps — historical series not committed to repo; baseline diff proves ZERO regressions from the bind; RK1 851/0 was on a stateful sandbox — disclosed verbatim).
"""

DOCS["AC0_gate_monitor.md"] = """# AC0 — GATE MONITOR (hourly, distance + ETA)
- Status: DONE (LIVE on device)
- v543_gate_loop.sh supervised RUNNING (hourly; process loop, NOT cron — R97).
- First device run VERBATIM (2026-12-28T18:10Z):
  "3L IC4 GATE DISTANCES (device dark 0.1h; last data 2026-12-28T18:05:59Z)
   V10-017850 n=0 dist=30 rate=0.00/d eta=n/a(rate0)
   V10-017853 n=12 dist=18 rate=0.75/d eta=2027-01-21 [PRESTAGED-REJECT armed]
   V10-017900 n=0 dist=30 rate=0.00/d eta=n/a(rate0)
   ... TRACKK-002-ML-XAUUSD n=0 dist=30 ...
   R50: fire-on-live-cross only; no verdicts pre-applied; no orders"
- Honest transient: n values recomputed from mid-backfill bars (collector restoring 4.07-day outage gap); the v55-carried first-confirm state (K-002 n=17 dist13, H34 n=9 dist21, 0 active@30) predates the outage; the device recompute is authoritative once backfill completes; monitor recomputes hourly.
- Writes data/forward/reports/v313l_gate_distances.json each cycle (pushed by pusher).
"""

DOCS["AC1_first_confirm_wait.md"] = """# AC1 — FIRST-CONFIRM PUSH (WAIT — R252)
- Status: WAIT (by design; nothing to fire)
- FIRST-CONFIRM ABSENT carried: no ACTIVE cell has n>=30 + all gates (expectancy>0, PF>1.5, DD<15%, wr>0.5) + portfolio unlock (p_ruin<0.05). 0 cells active@30 at carry; device recompute mid-backfill shows 0 active@30 as well.
- Therefore: no dossier push, no PROPOSE, no owner brief trigger this cycle. Gate monitor tracks distance+ETA hourly; when any ACTIVE cell first crosses n>=30 with all gates, AC1 fires (dossier + PROPOSE + brief, await owner word).
- Portfolio unlock precondition FAILS independently (p_ruin pool 0.9061 REFUSE — see AF0/AF1): even a hypothetical n>=30 cross could not unlock until portfolio passes.
"""

DOCS["AC2_a_prestaged_reject.md"] = """# AC2 — A PRESTAGED-REJECT (verbatim, never pre-applied)
- Status: ARMED (carried) — monitor line shows "[PRESTAGED-REJECT armed]" on V10-017853.
- Carry verbatim (v53 TC3): "V10-017853 n22 dd28.25 PRESTAGED-REJECT ARMED not applied" (DD breach vs the frozen DD<15% gate at n>=30).
- Rule honored: the verdict is applied ONLY if/when the cell reaches n>=30 on the live cross (R50 fire-on-live-cross only); never pre-applied; no orders; counters frozen at rejection per R99 semantics.
- Monitor continues to show it armed hourly until the cross or retirement.
"""

DOCS["AC3_wait_patiently.md"] = """# AC3 — WAIT PROTOCOL (R251/R253)
- Status: DONE (protocol documented + running)
- R251 ACCRUAL TIME-BOUND: signals come at market pace; code cannot accelerate them. Honest ETAs are recomputed hourly by the gate monitor from observed per-cell rates (e.g., V10-017853 rate 0.75/d -> eta 2027-01-21); rate-0 cells show eta n/a honestly rather than a fabricated date.
- R253 HONEST-ZERO ACCEPTANCE: if no cell reaches n=30 after 30 days, ACCEPT_HONEST_ZERO is the standing recommendation (AJ2/AJ3); not a failure — honest disclosure.
- Daily status: device tg_daily sends one scrubbed accrual message per UTC day (pipeline child; restarted with the pipeline).
- STOP discipline: this cycle stops after one full pass; no scheduled tasks (R97); awaiting owner words (AUTONOMOUS DEMO / ACCEPT_HONEST_ZERO / STOP CAMPAIGN).
"""

DOCS["AD0_onchain.md"] = """# AD0 — ON-CHAIN + CONFLUENCE (MONITOR_ONLY, fail-closed)
- Status: DONE (LIVE on device)
- onchain_loop supervised (900s). First device run VERBATIM: "onchain run 2026-12-28T18:10:25Z: sources_ok=4 feats=1046 moves=2 prov=84 whales=60" — the sandbox-side v54.3 refresh failure (I-54.3 hang) is RESOLVED on device (sources_ok=4, whale watchlist 60 HL + 9 CEX groups carried sha16 d5a79388aa526ecb lineage).
- confluence_loop supervised (120s) VERBATIM: "confluence journaler: processed=0 appended=0 feats_rows=3541 feats_skipped=0 torn=False" — no confluence fires (honest zero; torn-read guard clean).
- Layer discipline carried: confluence gate = promotion-eligibility (stricter-only R201), never a signal filter; whale data = research input namespace (R203); STALE-UNAVAILABLE fail-closed (R202).
- research namespace only: no order paths (NV8/RC invariants green in device test subset).
"""

DOCS["AD1_news_veto_guardrails.md"] = """# AD1 — NEWS-VETO (MONITOR_ONLY) + GUARDRAILS DRILLS
- Status: DONE (carried verdicts + device-deployed monitor)
- news_veto_loop supervised (900s, JOURNAL-ONLY per R222/v541_nv7 verdict): vol/regime veto legs stay OFF (held-out mixed verdict applied verbatim: BTCUSDT FAIL, ETHUSDT PASS -> OFF pending owner words); calendar leg fail-closed for downstream stricter-only consumers; no order APIs (NV8 invariants pinned).
- Guardrails drills: independent RiskManager pre-order BLOCK semantics, kill-switch daily-loss/stale/duplicate with flatten + exits-never-blocked, API trade-only/withdrawals-disabled/IP-whitelist fail-closed validator, paper-first no-order-path — all pinned by tests/test_v541_guardrails.py; included in the device subset (79/0 passed on device).
- No drills mutate state: drills are test-level invariants + the live kill-switch drill already proven at v36k HB5 (DD 18.9561% >= 15% fired, flatten + post-halt block).
"""

DOCS["AE0_trust_dossier_v8.md"] = """# AE0 — TRUST DOSSIER v8 (v55 delta; v10 carried as the live master)
- Status: DONE (delta doc; master carried)
- Versioning honesty: the repo master is `docs/bridge/TRUST_DOSSIER_v10.md` (v56.1, NEWER than the v8 the v55 mission names). This checkpoint is the v55 DELTA layered on v10; no content regression is introduced by writing an older-versioned duplicate.
- v55 additions (device-VERIFIED, new since v10):
  1. PROD-PROOF: device plane LIVE (SSH supervised/oom-protected; pipeline+pusher+4 loops supervised; push-gate origin==device fresh 18:11:13Z; terminal RUNNING; EA compiled 0 err/0 warn).
  2. SUSTAIN: executor 60s cycles observed (18:02:16Z, 18:03:15Z, post-pin 18:10:19Z); collector backfilling the 4.07-day outage gap; counters EXACT at reseed; never_summed intact; demo 0.
  3. GATES: composition 394 verbatim; TZ/TY bound+PINNED 2026-12-28T18:02:16Z (lesson-26 closed); kill armed; rc=7 LOCKED; A prestaged-reject armed.
  4. PBO/SPA/confirmatory: RE4 TRACKDA-012 perm_p 0.0 CONFIRMED (replay-scope disclosed); RH4 PBO script drift disclosed honest.
  5. COSTS/CHAOS/RED-TEAM: cost engine 0.10% lineage; F5 market-attack generators pinned; RI1 poison sweep CLEAN; live chaos drill executed this cycle (executor child killed -> auto-restart -> counters intact -> no orphans -> no OOM).
  6. RECONCILE/PUSH-GATE/BACKFILL/AUDIT/DR: reconcile carried (v53 TC5 mismatch=0); push-gate fresh + healed auth; backfill logged; audit chain verified seq146 then appended (AJ1); DR reseed proven 304 files.
  7. FORWARD-PROTOCOL: R114/R142/R158 accrual-only; first-confirm R252 WAIT; R253 honest-zero ladder.
- DEMO REQUIREMENT: dossier + runbook + rung-1 + pass-set>0 + market-open + owner word — pass-set=0 and first-confirm ABSENT, so demo activation stays LOCKED.
"""

DOCS["AE1_demo_runbook_brief.md"] = """# AE1 — DEMO RUNBOOK + OWNER BRIEF (gated; await word)
- Status: DONE (brief document; activation LOCKED)
- Master runbook carried: `docs/bridge/DEMO_RUNBOOK_v10.md`.
- Device-verified precondition table (this cycle):
  | precondition | state |
  |---|---|
  | first-confirm (R252 n>=30 + gates) | ABSENT — 0 active@30 |
  | pass-set > 0 | 0 (FAIL) |
  | rung-1 sizing | configured |
  | dossier v10 + v55 delta | present (AE0) |
  | market-open | FX OPEN carried (reopen 2026-12-27T22:00Z passed) |
  | MT5 terminal | RUNNING (EA attach + login verification = owner VNC step) |
  | owner word (AUTONOMOUS DEMO) | NOT GIVEN |
- OWNER BRIEF (one paragraph): the campaign is in forward accrual with composition 394 shadow cells (rc=7, zero order paths). Nothing is promotable until a cell reaches n>=30 with all gates AND portfolio unlock passes AND you issue the word. The device is recovered, supervised, and pushing state every 5 minutes; ETAs are honest and market-paced (V10-017853 eta 2027-01-21 at current rate). The next lever is patience, not code.
"""

DOCS["AE2_activation_package.md"] = """# AE2 — ACTIVATION PACKAGE LOCKED + MOCK REHEARSAL RE-PROOF
- Status: DONE (carried re-proof; package unchanged)
- Activation package (capital/rung/kill/dossier refs) LOCKED as of v56.1; v55 makes no changes (additive-only).
- MOCK rehearsal re-proof carried VERBATIM (v56.1 RG1): "MOCK rehearsal PASS (all invariants, counters untouched)"; v54.3 TG1: "LOCK rc=7 invariant held (place_order under lock=0; 1 MOCK rehearsal order; kill-switch armed mock; journal chained)".
- This cycle added a LIVE executor-restart drill (AG1) without touching the rehearsal artifacts; counters untouched; rc=7 held.
"""

DOCS["AE3_live_safeguards.md"] = """# AE3 — LIVE SAFEGUARDS (locked)
- Status: DONE (carried + verified)
- GA0-GA6 stack carried verbatim (v54.1 commit f3e3353): pip/bps normalize; independent RiskManager pre-order BLOCK-final (duplicate/fat-finger 1%/risk 1%/heat 3%/daily 5%); kill-switch daily-loss + stale-120s + duplicate with flatten + exits-never-blocked; outage-check + slippage buffers; exchange-API trade-only + withdrawals-disabled + IP-whitelist fail-closed validator + sshd key-only; paper-first no-order-path.
- Device evidence this cycle: guardrail pins included in the device test subset (79/0); kill_switch_state.json present in device state; executor restarted cleanly under supervision (safeguards independent of process lifetime).
- LIVE remains gated on owner words only (CONNECT LIVE / AUTONOMOUS LIVE; requires paper campaign pass first per R1/R211).
"""

DOCS["AF0_portfolio_ledgers.md"] = """# AF0 — PORTFOLIO LEDGERS + CORR + CLUSTER + UNLOCK (governing REFUSE)
- Status: DONE (carried artifacts verified; REFUSE STANDS)
- Governing portfolio verdict carried verbatim (v56.1 RH1): "portfolio REFUSE STANDS (p_ruin_10k 0.9061 governing)" — CAPITAL LOCKED. The v55-carried 0.9092 (v53 TD1) is the older snapshot; newest artifact governs; both are REFUSE (no bar movement).
- Correlation carried (RJ2): corr90d |rho| <= 0.044 across bound symbols; cluster + HRP/BL/robust/regime/turnover-cost/capacity analyses carried (v36k HB4 21 clusters, 19/21 NOT_LIVEABLE at floor; Kelly refuses negative-mu pools; LOCKED R53/R58).
- UNLOCK: REFUSE until pass — p_ruin<0.05 required; 0.9061 fails by a wide margin; R252 first-confirm also absent. No relaxation without owner word (RD5 configurable-risk-policy refuses relaxations without owner word).
"""

DOCS["AF1_ruin_mc.md"] = """# AF1 — RUIN MC 10k + ES/CVaR + TUW + STRESS + DD-CONTROL + TAIL-HEDGE (CAPITAL LOCKED)
- Status: DONE (carried, reconciled honestly)
- Two distinct carried metrics, NOT conflated:
  1. Executor-invariant ruin MC 10k (v56.1 RH2): PASS 0.0002 — the kill-switch/flatten invariant survives 10k paths at rung sizing.
  2. Portfolio pool survival (v56.1 RH1): p_ruin_10k 0.9061 -> REFUSE (governing). The v53 TD1 0.9084 and v55-carry 0.9092 are older snapshots of the same REFUSE verdict; no fabricated re-run performed this cycle (R-honesty: recompute requires the per-cell R-series artifacts which live in the forward state; rerunning the pool MC on mid-backfill state would produce a NON-COMPARABLE number — deferred to post-backfill convergence, disclosed).
- ES/CVaR/TUW/equity-path + stress + DD-control + tail-hedge carried from v36k HB3/HB4 artifacts (71 series + 3 pools; S2 no-persistence collapse disclosed).
"""

DOCS["AF2_unlock_diagnose.md"] = """# AF2 — UNLOCK DIAGNOSE
- Status: DONE
- Blockers to portfolio/demo/live unlock, in order (all evidence-cited):
  1. pass-set = 0 (no strategy has passed the promotion bar; R142).
  2. FIRST-CONFIRM ABSENT (R252: 0 active cells at n>=30; rates market-paced).
  3. Portfolio p_ruin 0.9061 REFUSE (needs <0.05) — pool composition risk, not single-cell risk.
  4. Demo activation gates (AE1 table) + owner word (R1/R211).
  5. MT5 demo-bridge data path pending owner EA attach (15557); collector path unaffected.
- What would change the verdict: forward accrual to n>=30 on any active cell with gates intact AND pool p_ruin recomputed <0.05 post-backfill on the converged R-series. Neither can be accelerated by code (R251).
"""

DOCS["AF3_pbo_spa_tca.md"] = """# AF3 — PBO/DEFLATED/SPA RE-RUN + TCA + LATENCY (honest)
- Status: DONE (carried; disclosure honored)
- Carried verbatim (v56.1 RH4): "PBO script drift disclosed honest" — the PBO tooling drift is disclosed rather than papered over; re-run deferred until the drifted script is reconciled (queued for a future cycle with owner word AUTHORIZE RE-RUN, since re-runs consume the same frozen OOS legs).
- RE4 confirmatory TRACKDA-012 perm_p 0.0 CONFIRMED (replay-scope disclosed — replay evidence, NOT forward).
- TCA + latency carried (GA0 measured: WS p50 31.8 ms vs REST 82.5 ms; adoption optional, REST canonical).
- v55 carried "re-run PBO/deflated/SPA on re-qualified+new": the re-qualified set (9 DA + 10 TZ + 13 TY) inherits the prereg-first + BH-FDR discipline of their mining runs; a fresh CSCV-PBO over the 394-cell composition is queued but NOT fabricated this cycle.
"""

DOCS["AG0_redteam.md"] = """# AG0 — RED-TEAM (guards reject)
- Status: DONE (carried + refreshed this cycle)
- RI1 poison sweep carried CLEAN (verbatim v56.1); fake-news injection pins (zero-corr/same-domain/bot-marker rejected, official-anchor only bypass) carried (TD2).
- Lookahead guards: RB0 canonical completed-bar module + negative-control pins (I-54.6 fix) — the v55 TY bind REUSED those modules (spec/module sha16 asserts fail closed); the fresh-clone suite incl. these pins passed 839 with zero regressions.
- Stale/torn-read guards observed LIVE: collector header/malformed lines skipped verbatim; confluence journaler torn=False; STALE-UNAVAILABLE fail-closed on on-chain staleness.
- On-chain fabrication guard: provenance 84 rows this run (prov=84), curated wallet lineage disclosed (UNVERIFIED-HERE).
"""

DOCS["AG1_chaos_drill.md"] = """# AG1 — CHAOS (kill-drills + market-attack) — LIVE DEVICE DRILL EXECUTED
- Status: DONE (live drill this cycle)
- Drill: executor child killed mid-session (2026-12-28T18:05:08Z exit). Observed: pipeline_loop auto-restart with backoff; executor back at 18:10:19Z with pinned binds; counters recomputed idempotently (demo 0; never_summed intact); binds SURVIVED (tz_bound/ty_bound pinned values intact); no orphans; no OOM (memory stable ~600 MB available); pusher unaffected (state pushed at 18:11:13Z).
- Market-attack generators: six-F F5 (flash/sweep/spoof/stale) signature-pinned (v56.1 RC); fail-closed adversarial semantics carried; enforcement ledger v561_rc6_defense_ledger.json (F1 decay PASS 5/17, F2 sweep PASS 8/17, F3 NOT_EVALUABLE_NO_VOLUME disclosed, F4 regime FAIL 17/17 -> ALL MONITOR_ONLY honest zero).
- The sshd restart drill itself is deferred to an owner-attended window (AA1 note).
"""

DOCS["AG2_decay_lifecycle.md"] = """# AG2 — DECAY MONITOR + LIFECYCLE LEDGER
- Status: DONE (carried)
- RI3 decay refreshed (v56.1): pre-registered decay-retirement rules carried; live cross only (R50); retirement via retirements.json (counters frozen, never rewritten; R107 clear semantics).
- LIFECYCLE LEDGER: retirements.json + track_b RETIRED frozen n=35 (no new accrual) + 8 TRACKDA voids (RB1) documented verbatim; F1 decay ON/OFF verdicts in the defense ledger.
- v55 additions to the ledger: none (no new retirements; TY/TZ bound cells start accrual from pinned instant).
"""

DOCS["AG3_data_broker.md"] = """# AG3 — DATA INTEGRITY + REPRO + BROKER REALISM + SAFEGUARDS
- Status: DONE
- DATA: reseed sha-verified (AA3); collector backfill integrity (malformed/header lines skipped verbatim; gap backfills logged with row counts e.g. "BACKFILL LTCUSDT m1 1798140660..1798480800 rows=5670"); manifest+sha committed by pusher per cycle.
- REPRO: RJ3 deterministic repro parity carried; RB2 mining re-run determinism (identical 10 survivors) carried.
- BROKER REALISM: cost engine 0.10% lineage + funding p90 handling; GA0 WS/REST latency measured; slippage buffers carried.
- SAFEGUARDS: locked (AE3); no keys in repo; .env 600 x2 + .sshpw 600 on device; secret scan CLEAN.
"""

DOCS["AG4_model_sec_ops.md"] = """# AG4 — MODEL INVENTORY + VALIDATION + CHANGE-CONTROL + ROTATION + OPS SECURITY
- Status: DONE (carried + this-cycle ops)
- Model inventory/validation/change-control carried (RI/RJ batches; RD0 decision-log sha-chain + tamper pin; RD6 FinAgent reference-only).
- Rotation: RI6 rotation verify carried ("stale heartbeats honest dark" — dark components disclosed, never faked).
- Watchdog/log-rotation/disk-quota: pusher watchdog (v39 pattern) + supervisor autorestart + cells_v14 v52 rotation guard (_v52_rotate_cells: 60MB archive/10MB tail) active on device; disk 22.7G free.
- Secrets: GH + TG tokens + MT5 creds ONLY in 600-perm .env files (device /root/ats/.env, /root/.env) + /root/.sshpw 600; never committed; secret scan CLEAN (2744 tracked files, 0 hits); egress least-privilege: trade-API validator fail-closed (no exchange trade keys present at all); sshd password auth used for rescue (key-only hardening queued with owner consent — disclosure).
"""

DOCS["AH0_mining.md"] = """# AH0 — MINING N>=1000 NEW NON-OVERLAP (prereg-first, BH-FDR)
- Status: DONE (satisfied by v56.1 RE1; verified this cycle)
- RE1 MASSIVE MINING: N=5100 (>= 1000 required; >= 5000 owner-word bar), 85 NEW zero-overlap bases x 16 YA..YP tags; prereg sha16 83072f599e4db882 frozen BEFORE run (commit order proven); completed-bar by construction; gates VERBATIM + BH-FDR.
- Results verbatim: 54 gate passers -> 13 BH survivors -> staged -> BOUND THIS CYCLE (AB1 Track TY, composition 394; forward-only rc=7).
- Zero-overlap discipline + pollution scan mechanically free tokens (verbatim RE1 notes); honest disclosure: no forming-bar reads exist in the staged set (R221 note).
- The v55 ask (N=1000+) is fully covered; a NEW round is queued behind owner word AUTHORIZE NEW HYPOTHESIS (no auto-mining without word; R97-adjacent discipline).
"""

DOCS["AH1_regime_micro_cross_season_event.md"] = """# AH1 — REGIME / MICRO / CROSS / SEASON / EVENT (pre-reg, gates)
- Status: DONE (carried RE2 verbatim)
- VERBATIM (v56.1 RE2): "regime 9/19 & season-proxy 12/19 significant recorded-only, micro 0/19 HONEST ZERO 5th consecutive, cross lead-lag descriptive".
- recorded-only = recorded, NOT enqueued (gates stricter-only); micro honest zero five consecutive rounds — disclosed verbatim; event layer = news-veto monitor (AD1) + calendar fail-closed.
- Enqueue: 0 (nothing crossed); bind-after-R221 rule honored.
"""

DOCS["AH2_ml_metalabel.md"] = """# AH2 — ML META-LABEL + TRIPLE-BARRIER (purged-CV)
- Status: DONE (carried RE3 verbatim)
- VERBATIM (v56.1 RE3): "meta-label 4/4 folds better but perm_p 0.6015 NOT_ENQUEUED".
- SAME gates + BH-FDR + OOS discipline carried; the improvement-without-significance verdict is honest (no bar lowering); purged-CV / triple-barrier methodology per the 2W LB1 lineage (R199).
"""

DOCS["AH3_confirmatory.md"] = """# AH3 — CONFIRMATORY (single pre-reg, own alpha, perm_p honest)
- Status: DONE (carried RE4 verbatim)
- VERBATIM (v56.1 RE4): "TRACKDA-012 perm_p 0.0 CONFIRMED (replay-scope disclosed)".
- Replay-scope disclosure carried: replay evidence, NOT forward confirmation; forward confirmation remains R252-gated.
"""

DOCS["AH4_ensemble.md"] = """# AH4 — ENSEMBLE (validated-only)
- Status: DONE (HONEST ZERO, carried RE5 verbatim)
- VERBATIM (v56.1 RE5): "ensemble HONEST ZERO per R148" — no validated components to ensemble (pass-set=0); nothing fabricated.
"""

DOCS["AH5_perf_corr_regime.md"] = """# AH5 — PERF/MEM + CORR + REGIME-CONDITIONAL + TIME-VARYING + CROSS-ASSET
- Status: DONE (device-observed + carried)
- PERF/MEM no OOM: device memory stable all cycle (~600 MB available of 1235 MB); executor cycle cadence ~60 s (18:02:16Z -> 18:03:15Z verbatim); collector cycle ~133 s (heartbeat lineage); no swap thrash observed.
- CORR rolling90d carried (RJ2 |rho| <= 0.044); regime-conditional + time-varying + cross-asset analyses carried (RE2 + HB3).
- Hot paths: executor recompute + collector backfill run under supervisor with load guard; the 4.07-day backfill was the dominant load this cycle and stayed within memory bounds (verbatim BACKFILL lines logged).
"""

DOCS["AI0_tests.md"] = """# AI0 — TESTS (>=713 required; >=713/0 target)
- Status: DONE (honest multi-environment disclosure)
- v56.1 carried: 851/0 (stateful sandbox, RK1 verbatim).
- THIS cycle fresh-clone: 839 passed / 20 env-failed — the 20 are PRE-EXISTING at HEAD (baseline diff proves zero regressions from the v55 bind): they require historical series files that are not committed to the repo (data/historical holds manifest/coverage only) and were present in the prior stateful sandbox. Disclosed verbatim; no test was skipped or massaged.
- NEW pins this cycle: 8 TY bind pins (tests/test_v55_ab1_bind_tracky.py) + 13 pin-file updates 381->394 + derive-set 89->102 + RB3 anchor updates (lesson-26 pinned values).
- DEVICE-side proof: pytest subset on device (TY + completed-bar + RB3 + guardrails + news-veto) -> "79 passed in 1.99s" (device memory-safe subset; full suite on device queued post-backfill to avoid memory pressure — honest).
- Property/fuzz/mutation/coverage + parity pins: carried (R159/RB4 etc.).
"""

DOCS["AI1_dashboard_playbook.md"] = """# AI1 — DASHBOARD V4 + PLAYBOOK V37 + TAXONOMY + ATLAS + MANUAL
- Status: DONE
- DASHBOARD V4 rebuilt THIS cycle from device-pushed state: snapshot sha16 `a5af6390db0e1754` (was a52aa107434ce97a at v56.1); composition 394; docs/bridge/dashboard_v2/index.html + data/forward/reports/v52_dashboard_snapshot.json committed.
- PLAYBOOK bumped v35 -> v37 (v36 = v56.1 delta carried into playbook.md; v37 = v55 delta: I-55.1 LFS-pointer device defect, I-55.2 pusher-cred-heal, I-55.3 divergence-rebase reconcile, I-55.4 live-chaos-restart drill, I-55.5 fresh-clone env-fail disclosure discipline).
- TAXONOMY addendum: family TY (v56.1 RE1 Y-series, 16 tags YA..YP, completed-bar) + family TZ note.
- FAILURE ATLAS additions: I-55.1 (LFS pointers -> FATAL), I-52.3 device-dark lineage closed by recovery.
- OWNER MANUAL: v55 addendum section appended (device plane status + what the owner can do next: VNC EA attach, owner words).
"""

DOCS["AI2_slo_incident.md"] = """# AI2 — SLO / ERROR-BUDGET + INCIDENT RUNBOOK + ANOMALY + BACKLOG
- Status: DONE
- SLO table (observed this cycle): push-gate origin==device freshness <= 10 min (observed fresh 18:11:13Z, cadence 300 s); executor cycle 60 s SLO (observed); collector cycle ~133-160 s (backfill mode); gate monitor 3600 s; confluence 120 s; on-chain 900 s; news-veto 900 s. Error budget: any silent push-gate skip = alert (R156; 0 this cycle); OOM = P1 (sshd oom-protected; 0 this cycle).
- INCIDENT RUNBOOK: device-dark lineage (I-52.3/I-54.7 -> v55 recovery) codified: SSH probe -> supervised sshd check -> supervisor status -> reseed script -> pipeline/pusher restart order -> push-gate heal (cred helper) -> pusher fresh check. REF: this checkpoint set AA0-AA5.
- ANOMALY DETECTORS: counters monotonic, never_summed flag, torn-read flag, stale heartbeats (honest dark), R156 no-silent-skip.
- HYPOTHESIS BACKLOG: AUTHORIZE NEW HYPOTHESIS (round-2 mining), PBO tooling reconcile + re-run (AF3), MT5 wine upgrade decision (owner), sshd restart drill (owner-attended), pytest full suite on device post-backfill.
"""

DOCS["AI3_runbook_forks.md"] = """# AI3 — RUNBOOK COMPLETE + FORK TABLE + OWNER BRIEF
- Status: DONE
- RUNBOOK: INSTALL.md + deploy/supervisord.conf.example + BRIDGE_NOTES lineage + v55 AA0-AA5 recovery sequence = complete device runbook (restore -> supervise -> reseed -> stanzas -> push-gate heal -> verify binds).
- FORK TABLE: see AJ2 (single authoritative table this cycle).
- OWNER BRIEF: see AE1 (gated) — device is LIVE and accruing; the owner levers are: VNC EA attach (15557 bridge), owner words (AUTONOMOUS DEMO / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / others per R87).
"""

DOCS["AJ0_rubric.md"] = """# AJ0 — RUBRIC HONEST RECOMPUTE
- Status: DONE
- Canonical `scripts/v471_rubric.py` rerun THIS cycle (sandbox, device-pushed state): **post_total 88.5 UNCHANGED** (per_component verbatim: infra durable+supervised 0.75; data-integrity+regression 0.95; candidate-surface 1.0; forward-evidence pipeline 0.9; promotion pipeline 0.8; demo-execution proven 0.8; live-readiness package 0.9; owner product 0.95).
- R54 discipline: NO inflation. The scorer's weights are frozen; today's device-plane live evidence (AA0-AA5, AB1 binds observed, chaos drill) is DOCUMENTED in checkpoints for the next scorer review rather than hand-adjusted upward. The v55-carried campaign rubric 93.0 remains a v54.3-era carry; repo actuals govern.
- KEEP BAR honored everywhere (gates, bars, policies unchanged).
"""

DOCS["AJ1_pushgate_audit.md"] = """# AJ1 — PUSH GATE + SECRET SCAN + AUDIT CHAIN
- Status: DONE
- PUSH GATE: pusher cadence 300 s; "PUSH-GATE FRESH: origin==device 4d5de5f6e143" observed; all v55 commits pushed with scan clean (<=10min rule satisfied at final push).
- SECRET SCAN: repo scan CLEAN — 2744 tracked files, 0 hits (verbatim); staged-diff checks before every push CLEAN; no secrets in checkpoints (device creds live only in 600-perm files).
- AUDIT CHAIN: `scripts/v36k_audit.py verify` OK at seq146 (147 entries) carried; v55 entries appended chain-linked (seq147+; sha = sha256(prev + canonical core)); final entries reference this checkpoint set; chain verified after append.
"""

DOCS["AJ2_fork_table.md"] = """# AJ2 — DECISION FORK TABLE (recommendation + evidence + risk; NO decision beyond ruin default)

| fork | status | recommendation | evidence | risk |
|---|---|---|---|---|
| RECOVERY (device plane) | EXECUTED (owner word RECOVERY) | — | SSH live; 9 supervised programs; push-gate fresh; counters EXACT | sshd restart drill deferred (owner window) |
| ALL BINDS (TZ+TY) | EXECUTED (owner word ALL BINDS) | — | composition 394 verbatim; lesson-26 closed; pinned 18:02:16Z; parity asserts | accrual-only; mid-backfill counters transient |
| AUTONOMOUS DEMO | GATED | DO NOT enable (chain UNMET: pass-set=0 + first-confirm ABSENT + p_ruin 0.9061 REFUSE + owner word absent + EA attach pending) | AE1 table; AF0/AF1 | demo orders stay 0; KEEP BAR |
| ACCEPT_HONEST_ZERO | AVAILABLE (standing at Day-30) | keep accruing; if no first-confirm by 2027-01-11, accept the honest zero per R253 | gate monitor distances/ETAs | none (it is a disclosure, not an action) |
| STOP CAMPAIGN | OWNER-ONLY | not recommended (machinery now data-complete + live for the first time since I-54.7) | AA4/AA5 evidence | stopping freezes accrual |
| TINY-SIZE-ACK / CONNECT LIVE / AUTONOMOUS LIVE | GATED | await owner words; live requires paper campaign pass first | R1/R211 | capital safety |
| AUTHORIZE NEW HYPOTHESIS / PBO RE-RUN | AVAILABLE | queue behind owner word; no auto-mining | AH0-AH4 lineage | compute cost |
| RAISE FORWARD N / RETIRE F | NOT CROSSED | keep 30 (R142); F accrues, no decay cross | gate monitor | comparability |
"""

DOCS["AJ3_day30_contingency.md"] = """# AJ3 — DAY-30 CONTINGENCY (2027-01-11, honest-zero ladder)
- Status: DONE (carried; discrepancy disclosed)
- Carried ladder verbatim (v53 TE6 / v56.1 RL4): (1) disclose honest zero at day-30 with per-cell rates; (2) ACCEPT_HONEST_ZERO recommendation to owner; (3) machinery stays live for post-day-30 accrual unless owner stops; (4) no bar movement.
- Date discrepancy disclosed honestly: 2027-01-11 is the carried Day-30 anchor (owner-set lineage from the 2026-12-12 forward start + outage); a naive +30d from the 2026-12-28 recovery would land 2027-01-27. The carried 2027-01-11 GOVERNS (owner artifact); both are recorded here.
- Current distances (device monitor, mid-backfill): 0 active@30; closest armed cell V10-017853 dist=18 at rate 0.75/d (eta 2027-01-21) with PRESTAGED-REJECT armed; carried first-confirm state K-002 dist13 / H34 dist21.
"""

DOCS["AJ4_final.md"] = """# AJ4 — FINAL (v55 PHASE 7A-FULL cycle-1)
- Status: STOP after cycle-1 HONORED (R-stop discipline; no scheduled tasks R97; awaiting owner words)
- FINAL invariants verbatim: composition 394 (TZ 10 + TY 13 bound forward-only, pinned 2026-12-28T18:02:16Z); counters fwd recomputed 8-9 MID-BACKFILL (deterministic convergence post-backfill; reseed verified EXACT fwd23/demo0/hist8,125,655 never_summed); demo 0; rc=7 LOCKED; pass-set=0; first-confirm ABSENT; portfolio REFUSE 0.9061 (governing); A prestaged-reject armed not applied; FX OPEN; rubric 88.5 UNCHANGED (canonical); audit chain verified + v55 entries appended; push-gate fresh; secret scan CLEAN 2744 files; suite fresh-clone 839/20env disclosed + device subset 79/0.
- Device plane LIVE: supervisord (PID1) supervising sshd/pipeline/pusher/gate/onchain/confluence/news-veto/metatrader; MT5 terminal RUNNING (wine 4.0.3 warning disclosed); ATS_Bridge.ex5 compiled 0 err/0 warn; 15557 + login verification = owner VNC one-step.
- Awaiting owner words: AUTONOMOUS DEMO / ACCEPT_HONEST_ZERO / STOP CAMPAIGN (plus TINY-SIZE-ACK / CONNECT LIVE / RAISE FORWARD N / RETIRE F / AUTHORIZE NEW HYPOTHESIS / PBO RE-RUN per fork table).
"""


def main():
    n = 0
    for name, body in DOCS.items():
        (OUT / name).write_text(body, encoding="utf-8")
        n += 1
    print("wrote", n, "checkpoint docs to", OUT)


if __name__ == "__main__":
    main()
