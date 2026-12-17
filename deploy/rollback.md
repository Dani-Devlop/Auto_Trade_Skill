# Rollback + coexistence plan (O2 proposal — NOT executed)

## Principle
The live device and its state volume are NEVER put at risk by a proposal build.
Everything below happens only after the owner word `REBUILD NOW`, in stages, each
reversible in minutes.

## Stages

S0 (now, committed): proposal documents only. Live untouched.

S1 (post `REBUILD NOW`): build image in CI/sandbox, run OFFLINE soak >= 24h:
   - collector + executor cycle rc0, selfcheck anomalies=0,
   - SSH + noVNC reachable, MT5 instances log in, M1 bridge fresh,
   - counters rehearsal: mount a COPY of the state volume; verify counters.json
     byte-identical pre/post dry-run (monotonic; hist 8,125,655 constant;
     all track bounds intact). Any drift = STOP, report verbatim.

S2 (cutover window chosen by owner):
   1. Snapshot live volume manifest sha256 (fetch state tree manifest first).
   2. Stop NEW container's pipeline before attaching volume (no double collectors).
   3. Attach volume read-write, start supervisord.
   4. Verify in <=15 min: heartbeat fresh, executor cycle rc0 with the SAME
      `45 scenarios (A 3 / B 14 / E 5 / F 5 / C 18)` line (plus any owner-authorized
      new tracks), counters monotonic vs pre-cutover snapshot, 15557 LISTEN,
      3 MT5 terminals, bridge M1 fresh.
   5. If ANY check fails -> ROLLBACK (below) and report verbatim.

## Rollback (any time, target < 10 min)
   1. Stop new container (supervisord PID from pid file; exact-PID kill only).
   2. Start the OLD live container (it is kept untouched until S2 check 4 passes).
   3. Run `sh /root/boot_restore.sh` via SSH (it is idempotent; v32.1 O1 interpreter
      pin included) — this is the exact known-good recovery path the owner already used.
   4. Verify the same 6 checks as S2.4.
   5. State volume is never reformatted in any stage; rollback is process-level only.

## What is NEVER acceptable
- Two collectors polling simultaneously (double-poll guarded by --no-collector design).
- Any rebuild step that writes counters.json (recompute-only design stays).
- Replacing boot_restore.sh before the new firstboot proves rc0 soak.
