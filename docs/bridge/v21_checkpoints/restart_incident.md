# v21 checkpoint: restart incident + post-restart state (verbatim evidence, 2026-12-15T23:3xZ - 2026-12-16T00:0xZ)

## Incident timeline (all times UTC)
- 23:28 MT5 instance 2 RUNNING under Wine 11.21, EA attached, 0.0.0.0:15557 LISTEN (wineB2_launch3.md)
- 23:31 ZMQ tunnel attempt from sandbox FAILED verbatim: `Secsh channel 0 open FAILED: open failed: Administratively prohibited`
  (container sshd has AllowTcpForwarding disabled; NOT restarted per R2)
- 23:31 pyzmq source build (build-base/gcc) started detached + two `wineboot --update` processes on /root/.wine
- ~23:33-23:35 SSH banner resets from all retries (sshd dead); X session died (SLiM login prompt reappeared);
  MT5 instance 2 died; pyzmq build killed
- ~23:4x Railway restarted the CONTAINER (same container id `rep-a7119862-23dea795ce37-0-0`; fs PERSISTED —
  proven by /usr/bin/wine wrapper surviving and being used by the supervised metatrader unit after restart).
  Suspected OOM (unproven hypothesis, logged verbatim as hypothesis).
- Post-restart supervisord: metatrader unit AUTO-STARTED (instance 1, build 6410, chart [EURUSD,M1] open —
  window title `MetaTrader 5 - Netting - [EURUSD,M1]`; NO account logged in, first-run wizard showing);
  slim/x11vnc RUNNING (x11vnc unstable/flapping); dbus/envstart FATAL (as before); sshd DEAD (manual proc).

## R5 alert sent (Telegram ok=True message_id=1259) and status updates 1260, 1261.

## Bounded GUI automation attempts (R8 — then stopped)
1. SLiM login: field click/typing misfires, Tab ignored, Enter submits; sequence eventually SUCCEEDED
   (session started) but the session starts NO terminal (no WM; st not autostarted) — no shell path.
2. MT5 wizard (instance 1): row/link clicks unreliable via VNC (pointer events inconsistent on wine windows);
   6 attempts, no dialog progression. Stopped per R8.
3. EA attach via Navigator: tree located (Expert Advisors > Advisors/Examples/Free Robots + root ejtraderMT),
   collapse click did not register. Stopped per R8.

## What survived / what died (fs intact)
SURVIVED: /opt/wine-edge (wine 11.21 + 93 pkgs), /usr/bin/wine wrapper, /root/.wine (+ .wine.bak403 backup),
/root/.env (600), /root/src (BRIDGE_NOTES.md, checkpoints v21_recon*.md, wineA*/B* md, zmtp_ro_client.py,
mt5_login.ini with Expert=ejtraderMT.ex5, mt5_inst2.log), build tools + git, apk repos cleaned (A1).
DIED: sshd (manual), MT5 instance 2 (manual setsid), pip pyzmq build (incomplete), ZMQ 15557 listener.

## Consequence
Bridge = READY-BUT-UNREACHABLE: charts+EA+ZMQ proven (launch3), but the EA instance died with the restart and
cannot be relaunched without shell. Owner words awaited (Railway Shell steps in BRIDGE_NOTES_v21_ADDENDUM.md §5)
or REBUILD_IMAGE decision. B4 read-only ZMQ test = UNTESTED (not failed).
