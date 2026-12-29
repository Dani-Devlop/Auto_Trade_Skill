# v62 RB0 — ROOT-CAUSE: REPEATED BOOT FAILURES + TODAY'S SSH-DARK INCIDENT — 2026-12-29 cycle

## RB0.1 The carried defect class (verbatim from v58 FA, committed affd1e0 lineage)

Recurring pattern on every unclean container/VM restart (Alpine 3.13.4, supervisord as supervisor):

1. **slim FATAL (Exited too quickly)** — stale `/var/lock/slim.lock` from the previous run -> slim exits without spawning X.
2. **Xorg refuses :0** — stale `/tmp/.X0-lock` + `/tmp/.X11-unix/X0` from a dead Xorg -> "slim: unable to connect to X server ... Giving up".
3. **x11vnc FATAL** — `-auth /var/run/slim.auth` unreadable because slim (which regenerates the authfile) never came up; x11vnc has NO wait/backoff and exits instantly.
4. **metatrader exit69 chain** — X down -> `nodrv_CreateWindow`; X up but XAUTHORITY unset -> `Invalid MIT-MAGIC-COOKIE-1`; wine 4.0.3 version gate; config path backslash mangling; server build gate; chart-load race (all individually fixed+verified in v58 FA3).
5. **envstart respawn spam (1-2 s)** — `[program:envstart]` ran `winecfg` (needs a window) with `autorestart=true` -> instant-exit loop, 116 KB stderr spam (FA5/FA6 fixed on device by rewriting /root/start.sh).

## RB0.2 DURABILITY GAP — the actual root cause of "repeated" failures

The v58 FA fixes were applied **device-side only** (`/root/slim-safe.sh`, `/root/x11vnc-session.sh`, `/root/mt5-run.sh`, `/root/start.sh`, `/etc/supervisord.conf` edits). They are **not repo-owned**: any container re-image / volume reset / config reversion silently loses them and the boot race returns. That is why the class is "repeated VM restarts with slim+x11vnc FATAL + metatrader exit69 + envstart spam" instead of "fixed once".

**R227 closure = make the bundle repo-owned, idempotent, and AUTO-APPLIED at every boot** (RB1 commits scripts/device_boot/*; the additive supervisord patch also installs the watchdog so recovery and alerting survive restarts unattended).

## RB0.3 Today's live incident (evidence, 2026-12-29)

- 09:28Z container restart (FA evidence; supervisor uptime 0:10:48 at 09:39).
- 09:38-11:05Z FA repairs; 11:05Z all 12 services RUNNING; sshd serving (v60 probes 12:47Z OK).
- ~11:27Z forward service instance start (heartbeat cycles=182 at 14:25Z, cycle_s 59.7).
- (12:47Z, 14:27Z] — **SSH + VNC inbound planes went dark** while the forward service + pusher kept running (commits deb3c8b 14:25:36Z etc.; heartbeat fresh; collector bars fresh 14:23-14:28Z).
- Probe evidence: TCP edge accepts in 0.04-0.11 s then immediate EOF (x9, 14:26:55Z-14:40:12Z+); VNC turntable:28066 same signature; last-good SSH 12:47:42Z.

Ranked hypotheses (no device access => NOT adjudicated, disclosed honestly):
- **H1 (primary): sshd + x11vnc children went FATAL** (crash-loop exhausted startretries, or supervisord group churn during the AA4 repair window) and supervisord stopped retrying; X-less children share the failure mode (x11vnc) while sshd's is independent — both must be re-verified on device. The RB1 patch raises startretries + autorestarts and adds the watchdog, which BOTH alerts TG and re-attaches.
- **H2: Railway TCP-proxy plane desync** (edge accepting, upstream mapping lost) — would self-heal on Railway side; watcher will confirm.
- **H3: full supervisord death** — REFUTED for the forward service namespace (heartbeats/commits keep flowing), so at most a partial supervisord state.
- **H4: AA3/AA4 side effects** (pip pyzmq install, supervisorctl restart metatrader + template repair) — no plausible mechanism for sshd death identified; disclosed for completeness; the RB1 bundle re-applies ALL FA semantics idempotently, closing any revert vector.

## RB0.4 What the bundle guarantees once applied (RB2 drill proves on device)

Any unclean restart: wrappers clear stale locks ONLY when no live process holds them (crash-safe), x11vnc waits bounded (<=120 s) for X+authfile, envstart is ONESHOT (autorestart=false — spam structurally impossible), metatrader wrapper re-adopts/retries chart+template, watchdog re-checks 15557 every 60 s and alerts TG if dark >5 min + attempts one re-attach per episode. Drill verdict lands device-side in data/forward/reports/v62_restart_drill.json (whitelisted => reaches origin).

**RB0 verdict: root causes carried verbatim; durability gap (device-only fixes) identified as THE root cause of recurrence; bundle committed RB1; device adjudication of H1-H4 PENDING_DEVICE.**
