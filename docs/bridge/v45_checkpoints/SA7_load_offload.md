# SA7 — LOAD OFFLOAD (R101) — 2026-12-23 00:38–00:53Z

## Verdict

**SA7 COMPLETE — load guard LIVE on device (functionally proven end-to-end),
group-kill verified, tree audit clean (zero orphans, zero duplicates).**

## Audit-first findings (verbatim, one hypothesis refused on evidence)

1. **NO ORPHANS in the pre-existing tree.** All 10 extra `/bin/sh
   pipeline_loop.sh` instances had PPID=10 (the supervised supervisor) — they
   are the legitimate `child()` background subshells; the carried "11 children"
   design was confirmed, not a leak. The kill-hypothesis was REFUSED before any
   kill was attempted.
2. **`/proc/loadavg` 24–29 is RAILWAY HOST load** (multi-tenant, no lxcfs
   masking in this container): cgroup CPU was 56% idle / 9% io / 0 D-state,
   heaviest worker 2% CPU. The load figure is neighbor noise, NOT our pipeline —
   therefore the guard is deliberately BOUNDED (see below) or neighbors' load
   would freeze our restarts forever.
3. **Real hazard found**: any pipeline_loop restart would orphan the 10 child
   subshells + python workers and the new instance would spawn duplicates
   (double collector = double API polling). Device
   `/etc/supervisord.conf` `[program:pipeline_loop]` ALREADY carried
   `stopasgroup/killasgroup` (lines 68-69; my earlier head-8 view truncated the
   section — first "already patched" reading was correct); `[program:metatrader]`
   lacked them and was patched (backup `/etc/supervisord.conf.bak_v45_sa7*`,
   verbatim disclosure: this restarted MT5 under supervision R91 — it happened
   BEFORE any owner attach, no bridge state existed, terminal relogin verified
   pid 8375). Repo `deploy/supervisord.conf` `[program:pipeline]` patched too
   (future rebuilds).

## Implementation (owner spec: warn>4, defer>8)

- `scripts/pipeline_loop.sh`: `load_check()` — `GUARD_WARN` (load1>4),
  `GUARD_DEFER` (load1>8, 60s ticks), `GUARD_DEFER_CAP` after 5 ticks =
  FAIL-OPEN per R5 (the pipeline never silently stalls on neighbors' load);
  wired into `child()` start path; overrides `ATS_LOADAVG` / `ATS_GUARD_TICK_SEC`
  / `ATS_LOGD` (tests); `ATS_GUARD_SELFTEST=1` hook exits BEFORE any state
  mutation. Host-load disclosure in-code.
- Tests `tests/test_v45_load_guard.py` 6/6 — FUNCTIONAL on the real shipped
  shell code via the selftest hook + synthetic loadavg files (defer-above-8
  bounded + fail-open; warn band 5.5; silent below 4; selftest purity;
  static pins incl. thresholds/overrides/disclosure; group-kill pin).

## Device deploy + verification (chronological verbatim)

1. Pull `/root/ats` -> HEAD 3cb5c38 (pusher had already rebased SA7 onto its
   state; GUARD code present on device before restart).
2. Supervised restart `pipeline_loop` (R91; group-kill active): new supervisor
   pid **8712**, 10 fresh wrappers 8716–8734 all PPID=8712 — **zero orphans,
   zero duplicates**.
3. Guard ran LIVE exactly as specified: `GUARD_DEFER <child> (load1=23.45 > 8;
   tick 0/5)` × 10 children at boot, ticks 1–4, then `GUARD_DEFER_CAP ... after
   5 ticks (load1=19.65) — FAILING OPEN per R5` and all children started
   ~00:48:35Z.
4. ONE orphan detected and fixed: old collector pid 34 (PPID=1, age 5109s,
   pre-restart era) survived the group TERM — killed by EXACT pid (TERM → KILL,
   R19 pattern). New single collector pid 9392 (PPID=8716).
5. Final worker roster: collector 9392 / executor 9459 / shadow 9396 /
   kill_switch 9417 / reconcile 9453 / gate_actions 9434 / autofire 9451 /
   alerts 9408 — single instances each.
6. R98 ledger: `oom_kill 7 → 7` constant through both restarts + guard window;
   memory.current 476MB (post-mt5-restart) → 710MB (settled) — inside budget.

## Honest deltas

- MT5 supervised restart at ~00:44:35Z (metatrader section patch consequence)
  — disclosed above; relogin verified; 15557 still 0 listeners (no EA attached
  yet — SA2 owner step pending).
- Shadow engine gap ~4 min (00:44:35 → 00:48:35 restart window) — journal
  chain persists (files preserved, append-only); the R96 sustain wall-clock
  includes this disclosed gap.
- Invariants: honest zero 8,125,655 untouched; fwd_demo=0; pass-set=0; rc=7
  LOCKED; no orders; no scheduled tasks (R97).
