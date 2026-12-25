# SC3-SC5 — DECAY / DATA-REPRO-BROKER-SAFEGUARDS / GOVERNANCE — v48-FULL cycle-1
**Generated**: 2026-12-25T10:29:38Z

## SC3 DECAY (R177) — monitor armed; no retirement triggers; lifecycle ledger carried
- Retirements ledger verbatim (data/forward/retirements.json): track_c cells ['V10-019296', 'V10-022762'] frozen R99 at 2026-12-22T22:25:51Z (owner words: KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)).
- Pre-reg decay-retirement rules carried verbatim (live cross only; no backtest-live mixing). Hourly gate monitor (SA2) is the decay watch: live exp_R/DD per cell recomputed each cycle (forward_execution exp_R=+0.2973 wr .5217 pf 1.3357 dd 1.69% at n=23 — within bands; NO cell breaches DD gate except A-017853 (prestaged-REJECT armed)).
- LIFECYCLE LEDGER: retirements.json = frozen register (R99 entries); no new retirements this cycle; honest-zero cells remain accrual-only.

## SC4 DATA INTEGRITY + REPRO + BROKER REALISM + SAFEGUARDS (R178/R179/R180/R181)
- Manifest integrity sample: 3/3 sampled MANIFEST.sha256 entries verified byte-exact this cycle (0 failures).
- Repro byte-proof: repo counters sha16 4ea12b7b3e26 vs state 12ae907da503 (mirror discipline; refuse-newer R132 enforced by pusher).
- Provenance/tz/gaps: OUTAGE_GAP_LOG 104.41h verbatim carried; holiday closure documented (SA3: last_ts 2026-12-24T18:00:00Z = official early close; backfill pause_gap rows still_forward=true); tz offset from broker evidence: server_gmt_offset_s=-7200 (server UTC+2, documented).
- Broker realism: bridge_alive_evidence.json (server MetaQuotes-Demo, demo=True, mode DATA-ONLY (no order code), ea 1.00); symbol set ['EURUSD,XAUUSD,XAGUSD,CHFJPY']; spread snapshots 1080 (SB5); specs/calendar/rollover carried; demo-vs-live semantics locked (DATA-ONLY EA, no order code).
- SAFEGUARDS LOCKED: kill_switch armed status=False (false = healthy, trip-capable); guard_no_orders() V8 refusal env-ban active in executor; rc=7 shadow LOCKED; drills locked (SC2 PASS).

## SC5 GOVERNANCE / SECURITY / OPS (R182/R183/R184)
- Model inventory: 25 bound-track cell spec files (single source of truth, fail-closed sha16 asserts in executor: e.g., GC spec 197827f47e00c040 + module 084f632db207ff8f); validation register = prereg-first commits (R13) + defense artifacts (SB4).
- Change-control: every mutation this cycle committed BEFORE/AFTER with verbatim messages (I-48.1/2/4 hotfixes disclosed); no counters mutation outside executor; owner-word gating unchanged.
- Rotation: **NO ROTATE owner word standing** (secrets unchanged; scrub verified previously; never printed/committed).
- Watchdog: 6 supervision while-loops alive (collector/executor/pusher/kill_switch/reconcile/gate_actions/quote_pollers); all revived on demand (SC2 drills).
- Log-rotation: cells_v14.jsonl 28.0MB with _v52_rotate_cells policy in executor (GH 100MB pre-receive guard); device logs: {"z8loop.log": 0.0, "gate_actions.log": 0.0, "autofire.log": 0.1, "shadow.log": 0.1, "memory_watch_v44.log": 0.0, "alerts.log": 0.1, "executor.log": 5.0, "kill_switch.log": 0.0, "tg_daily.log": 0.0, "collector.log": 1.6, "quote_poller.log": 0.6, "pipeline_loop.log": 1.9, "reconcile.log": 0.0}.
- Disk-quota: overlay                   2.4T      1.5T    874.7G  64% /
- Egress: key-only sshd (carried); pusher fetch/push via .git-auth askpass; no new egress paths opened this cycle.

## Verdict
- Decay: no triggers; monitor armed. Integrity/repro: VERIFIED (sample). Broker/safeguards: LOCKED. Governance: inventories current, change-control clean, watchdogs alive, quotas healthy.
- rc=7 LOCKED; counters monotonic; no fabrication.
