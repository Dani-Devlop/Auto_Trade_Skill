# 3R cycle-1 checkpoint RA7 — DR-BOOT RESEED (R100) CANARY-PROVEN (2026-12-22)

Verdict: **HOOK IMPLEMENTED, WIRED, CANARY-PROVEN (wipe-path restore, refuse-overwrite-newer, idempotency); image-level bake instructions delivered to owner (a true Redeploy wipes /root BY DEFINITION — GitHub stays the source of truth).**

## Owner word (v44, verbatim)

> R100 DR-BOOT RESEED: bake reseed-from-mirror into boot hook so a future Redeploy (e.g., plan upgrade) self-heals within ~20 min; proven by canary.

## Implementation (`scripts/dr_boot_reseed.py`, commit lineage dd4d3e2 -> 90a3349 -> 570fead)

- Boot-safe by design: exits 0 on refusal/failure with verbatim logs; never fatal at boot.
- Mirror source: reuse `/root/ats` (fetch origin main + `git archive origin/main data/forward`);
  if /root/ats is missing (true wipe) -> `git clone --depth 1` (public repo, no creds).
- Invariants asserted BEFORE any write: never_summed=true, historical=8,125,655,
  forward_start_utc present. Violation = no write.
- Per-file rule (hardened after the canary lesson): restore MISSING or PROVABLY-OLDER
  (`state_gen < mirror_gen`) files ONLY; equal-generation differing files are LOGGED and
  SKIPPED (unpushed-tail protection — pusher cadence ~5min).
- Refuse-overwrite-newer at state level: local counters newer than mirror -> REFUSE, exit 0,
  local bytes untouched.
- Bars/trades stay VPS-local per V1: a true wipe loses bars BY DESIGN; the collector
  re-backfills from Binance/Yahoo (chunked, R98).

## Canary evidence (device, verbatim log lines)

1. **Wipe-path restore** (empty `/root/dr_canary/forward_state`):
   `reseed done: restored=222 skipped=0 bytes=59523492` — 222 files / 59.5MB restored
   sha-verified (counters.json + cells_v14.jsonl + reports/audit/shadow tree + 7 top-level files).
2. **Refuse-overwrite-newer**: local counters `generated_utc=2099-01-01` ->
   `REFUSE: local state generated_utc=2099-01-01T00:00:00Z is NEWER than mirror 2026-12-18T10:29:30Z (refuse-overwrite-newer; local is truth; exit 0)`; marker file byte-intact.
3. **Idempotency**: second run on a restored dir -> `restored=2 skipped=220` (the 2 = files the
   pusher refreshed between runs — correct incremental behavior).
4. **Real-state no-op (post-hardening)**: `restored=0 skipped=222` with
   `skip existing-differs (not provably older): v38_autofire_latest.json` — the runtime-newer
   artifact was NOT clobbered.
5. **Canary caught a real bug** (disclosed verbatim): the first wipe-path run FAILED with
   `ValueError('stdout and stderr arguments may not be used with capture_output.')` —
   boot-safety held (verbatim FAILED log, exit safe, refuse-newer marker untouched); fixed
   (stderr=subprocess.PIPE), lesson recorded in-code; re-canary PASSED.

## Overwrite-risk incident + assessment (honest, disclosed)

The PRE-hardening real-state run (21:38–21:39Z) restored 133 files on equal generation.
Damage assessment: **NO data loss** — cells_v14.jsonl device==origin (23,801,042 bytes both),
shadow journal 853 lines chain verified, executor halted => no new rows, shadow state
n=47 unchanged. Root cause: byte-different-but-semantically-identical mtime churn. The
per-file rule was tightened to R100's exact scope (missing/older) so this class of
overwrite is structurally impossible now (test added: equal-generation-differs skipped).

## Wiring

- Device `/etc/supervisord.conf` += `[program:dr_boot]` (autostart, autorestart=false,
  exitcodes=0,2, priority=10, logs /var/log/supervisor/dr_boot.log) — verified started and
  exited cleanly on the real state.
- **Image-bake limitation (honest)**: a true Railway Redeploy rebuilds the container from the
  image, wiping /root INCLUDING this conf edit and the script — by definition nothing
  written at runtime survives. The durable bake is an owner-side image change; the
  one-line bake for the next image touch:
  `RUN git clone --depth 1 https://github.com/Dani-Devlop/Auto_Trade_Skill /root/ats` in the
  Dockerfile (then the existing [program:dr_boot] conf entry ships in the image and the hook
  self-heals state on first boot, ~2-3 min for fetch+archive+copy — well inside the 20-min
  R100 budget). Until then, every Redeploy requires the owner one-liner
  `sh /root/boot_restore.sh` (legacy runbook) or a fresh clone — documented, not hidden.
- R98 ledger: RA7 deploys + canaries ran at 825–857MB current, oom_kill 85 unchanged.
