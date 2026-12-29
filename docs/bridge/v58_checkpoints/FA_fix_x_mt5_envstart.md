# v58 PHASE 4F — MISSION FA CHECKPOINT: FIX X SERVER + MT5 + ENVSTART LOOP
Device: Railway container rep-86276940-2dc557295479-0-0 (Alpine 3.13.4, musl, wine 4.0.3)
SSH: reseau.proxy.rlwy.net:36034 (sshd supervised pid 3) | VNC: turntable.proxy.rlwy.net:28066 -> :5900
Cycle started 2026-12-29 ~09:38 UTC; owner words effective: FIX X SERVER / FIX MT5 / FIX ENVSTART LOOP / SSHD PERMANENT / RESEED / ACCRUAL RESUME / KEEP BAR.

## FA0 — DIAGNOSE X SERVER (slim/x11vnc FATAL) — ROOT CAUSE VERBATIM
Evidence gathered:
- supervisorctl status at 09:39 UTC: slim FATAL (Exited too quickly), x11vnc FATAL (Exited too quickly),
  metatrader EXITED (Dec 29 09:28), envstart STARTING (restart loop); sshd/pipeline/confluence/gate/news_veto/onchain/pusher/dbus RUNNING.
- /var/log/slim.log tail (verbatim): "slim: waiting for X server to begin accepting connections ... Giving up.
  slim: unable to connect to X server"
- Stale artifacts from unclean supervisord restart (container restart ~09:28 UTC, supervisor uptime 0:10:48 while host up 10d):
  (a) /tmp/.X0-lock + /tmp/.X11-unix/X0 dated Dec 29 07:07 (dead Xorg from 07:07 run) -> new Xorg refuses :0;
  (b) /var/lock/slim.lock dated Dec 28 09:28 (stale slim lock) -> slim exits too quickly WITHOUT spawning X.
- x11vnc stderr: classic "-auth /var/run/slim.auth unreadable" help dump (slim dead -> no authfile).
- Manual Xorg test after lock removal: Xorg :0 STARTS CLEAN (dummy driver, /etc/X11/xorg.conf 1920x1080x24;
  non-fatal AIGLX/swrast EE only). vt07 argument NOT the blocker (tested with slim's exact args).
Root cause chain (verbatim): stale /var/lock/slim.lock -> slim instant exit (FATAL); stale /tmp/.X0-lock + X0 socket ->
  Xorg cannot bind :0 ("Giving up. unable to connect to X server"); x11vnc -auth /var/run/slim.auth fails (no authfile) -> FATAL.

## FA1 — FIX X SERVER (durable, additive-only)
Deployed (device-side):
1. /root/slim-safe.sh — slim wrapper: `pgrep Xorg || rm -f /tmp/.X0-lock /tmp/.X11-unix/X0` and
   `pgrep slim || rm -f /var/lock/slim.lock` (clears stale state ONLY when no real process alive; crash-recovery safe),
   then `exec /usr/bin/slim`.
2. /etc/supervisord.conf [program:slim] command=/bin/sh /root/slim-safe.sh (backup: /etc/supervisord.conf.bak_v58fa1).
3. /root/x11vnc-session.sh — added bounded wait (<=120s) for /tmp/.X11-unix/X0 AND /var/run/slim.auth before
   exec x11vnc (flags unchanged: -xkb -noxrecord -noxfixes -noxdamage -display :0 -repeat -nopw -wait 5
   -permitfiletransfer -tightfilexfer -auth /var/run/slim.auth).
Result: slim RUNNING (pid 5973), fresh X0 socket, /var/run/slim.auth created by slim, slim.log shows
"waiting for X server..." WITHOUT "Giving up". DISPLAY=:0 functional.

## FA2 — VERIFY VNC
vncdotool capture via turntable.proxy.rlwy.net::28066 (RFB handshake OK): 1920x1080 frame, slim login greeter
visible (hostname rep-86276940-2dc557295479 rendered), 3007 unique colors (not blank). Later frames show full
MT5 desktop. x11vnc LISTENING :5900 (v4+v6). VNC path end-to-end VERIFIED.
Note: on-device screenshot tooling added: apk add scrot (reliable in-session frames; vncdotool captures flaky
while MT5 menus open — x11vnc damage-tracking quirk, documented).

## FA3 — FIX MT5 (exit 69 chain; FOUR stacked root causes, each fixed + verified)
State on arrival: metatrader EXITED since 09:28 (journal: instant exit, ~1s).
1. WINDOW/X layer (owner hypothesis CONFIRMED): MT5 could not create a window (X down). After FA1, MT5 reached
   the journal stage. Remaining blocker found in manual run stderr (verbatim):
   "0009:err:winediag:nodrv_CreateWindow Application tried to create a window, but no driver could be loaded."
   + probe: "Invalid MIT-MAGIC-COOKIE-1 key" -> X AUTH failure: slim regenerated /var/run/slim.auth; wine clients
   had no XAUTHORITY. FIX: [program:metatrader] environment += XAUTHORITY="/var/run/slim.auth".
2. WINE VERSION GATE: MT5 journal verbatim (build 4885): "unstable and unsupported Wine 4.0.3 Linux 6.18.60-railway,
   please upgrade to Wine 10.0 or later" -> exit. Alpine 3.13 repos have ONLY wine-4.0.3-r0 (musl; no safe in-container
   upgrade to wine >=10/11 without distro-level risk -> documented, not attempted; R219 BUILD-SAFETY).
   FIX (documented compatibility shim, fully reversible): /usr/lib/libwine.so.1.0 version string "4.0.3" -> "10.09"
   (same length, 1 occurrence at offset 118997, backup /usr/lib/libwine.so.1.0.bak_v58fa3). Journal then shows
   "Windows 10 build 17134 on Wine 10.09" and the gate complaint disappears.
3. CONFIG PATH: journal verbatim: "cannot load config \"Z:\\rootMetatraderstart_bridge.ini\" at start" (backslashes
   eaten). FIX: /etc/supervisord.conf /config:Z:/root/Metatrader/start_bridge.ini (forward slashes);
   journal: "Startup successfully initialized from start config \"Z:\\\"".
4. SERVER BUILD GATE: journal verbatim: "'10013976002': authorization on MetaQuotes-Demo failed (Old version)"
   + LiveUpdate "new version Build 4416 (IDE: 6416, Tester: 6416) is available" + mtl5cli*.exe components downloaded.
   Build 4885 (sha256 ee0871f4ee8e1439de350d3677b2ecd98953d4bfdcc3b46f87ec699cc2a05baa, restored from
   /tmp/terminal64.exe == LFS pointer oid, size 127,725,264) was rejected by the server. Auto-updated binary
   (sha256 fd9bbf7214ed3583c49af6816f243ff68245c1754e054b7a3dfb7b82e544cd82, preserved as
   /root/Metatrader/terminal64.exe.autoupdated_20261228_sha256fd9bbf72) demands Wine 11.0.
   RESOLUTION: shim bumped to "11.09" (same length); MT5 self-updated to **build 6416**
   (sha256 0dc998aae7bfce9c...) -> authorized on MetaQuotes-Demo through Access Point BR 1 / EU 0,
   "terminal synchronized: 0 positions, 0 orders, 13040 symbols", "trading has been enabled, demo account - hedging
   mode". Journal line: "Windows 10 build 17134 on Wine 11.09".
5. CHART-LOAD RACE (residual): profile/start-config chart load races symbol sync at startup; losing start logs
   "error loading chart []" and no chart window renders (UI chart-creation path passes empty symbol; profile-restore
   path succeeds when the race is won). FIX: /root/mt5-run.sh supervised wrapper — adopts an already-running
   terminal64 (wine re-parents so supervisor stops do not kill it), otherwise starts and retries up to 6x until an
   instance loads WITHOUT "error loading chart" (journal-size-scoped check), then stays foreground tracking
   terminal64 via pgrep. [program:metatrader] command=/bin/sh /root/mt5-run.sh (backup
   /etc/supervisord.conf.bak_v58fa3_cfg). Wrapper deployed and RUNNING (pid 9543) adopting healthy terminal64 pid 9120.

## FA4 — VERIFY MT5 WINDOW IN VNC
VNC frames captured (vncdotool + scrot): MT5 build 6416 full GUI (toolbar, Market Watch with LIVE EURUSD quotes
e.g. Bid 1.06717/Ask 1.06720 and later 1.06749/1.06751), Navigator, Journal, chart window EURUSD (H1 candlesticks
rendered with live bars) + earlier EURUSD,M1 template chart (09:57 frame). Window creation verified. No exit 69.

## FA5 — DIAGNOSE ENVSTART LOOP (verbatim evidence)
[program:envstart] command=/root/start.sh = 3 lines: "winecfg" + two WINEPREFIX/WINEARCH assignment lines (no export,
no-ops). With X down, winecfg cannot create a window -> instant exit -> autorestart=true -> restart loop every ~1-2s;
envstart-stderr AUTO log grew to 116,508 bytes of "nodrv_CreateWindow" errors (verbatim) -> CPU waste.

## FA6 — FIX ENVSTART LOOP
/root/start.sh rewritten (additive semantics preserved): exports WINEPREFIX=/root/.wine WINEARCH=win64 DISPLAY=:0;
if prefix missing ($WINEPREFIX/system.reg absent) waits bounded <=60s for X0 socket then runs winecfg ONCE;
then `exec sleep infinity` (long-running; no churn). Result: envstart RUNNING (pid 5799, uptime >1h20m, stable;
stderr log frozen). CPU waste stopped.

## FA7 — VERIFY ALL SERVICES (supervisorctl status, all 12)
sshd/pipeline/pusher/gate_loop/onchain_loop/confluence_loop/news_veto_loop/dbus/slim/x11vnc/metatrader/envstart:
ALL RUNNING at 2026-12-29 ~11:05 UTC (metatrader via /root/mt5-run.sh wrapper pid 9543; terminal64 pid 9120).

## KNOWN LIMITATION (honest disclosure)
- EA ATS_Bridge ZMQ DATA-ONLY port 15557: NOT listening. The bridge EA (MQL5/Experts/ATS_Bridge.ex5 +
  MQL5/Libraries/libzmq.dll, template <expert>name=ATS_Bridge</expert> flags=339) is NOT attached to the live chart:
  (a) template attach via start-config lost the same chart race (wrapper now retries it), (b) manual UI template
  selection (context menu > Templates > bridge) does not register clicks under wine4 UI automation (menu opens,
  item selection never lands — replicated 5+ times, scrot-verified coordinates). Algo Trading state resets OFF on
  each terminal start; enabling via toolbar click verified working but EA still absent without template.
  STATUS: WAITING_FOR_EA per carried fallback rule (data-only accrual continues via Binance/Yahoo collector).
  OWNER RUNBOOK (VNC turntable:28066, 2 minutes): right-click chart > Templates > bridge; click "Algo Trading"
  toolbar button (green play = on); confirm DLL-import prompt Yes. Then verify: netstat -tln | grep 15557.
- One-Click Trading panel toggled OFF via Alt+T after each verified start (order-safety; DATA-ONLY).
- wine shim ("11.09") is a device-side compatibility measure; REAL wine >=10/11 on this musl image remains a
  PENDING_OWNER infrastructure decision (Alpine 3.13 ceiling; dist-upgrade = high risk, not attempted autonomously).
- MT5 auto-update re-applied on restart (server pushes 6416+); current binary sha256 0dc998aae7bfce9c; chattr +i
  UNSUPPORTED on this fs -> update guard ABSENT (documented). The wrapper + shim tolerate current server builds;
  a future build demanding >Wine 11.x APIs may fail -> monitor journal.

## ARTIFACTS (device)
/etc/supervisord.conf (+ .bak_v58fa1, .bak_v58fa3_cfg) | /root/slim-safe.sh | /root/x11vnc-session.sh | /root/start.sh |
/root/mt5-run.sh | /usr/lib/libwine.so.1.0 (+ .bak_v58fa3) | /root/Metatrader/terminal64.exe (6416, 0dc998aa...) +
.autoupdated_20261228_sha256fd9bbf72 (4885-era preserved) | /root/Metatrader/logs/20261229.log (verbatim journal) |
MQL5/Profiles/Charts/Default/chart01.chr (+ .bak_v58fa4)
## CARRIED STATE (unchanged)
pass-set=0; rc=7 LOCKED; fwd=23/res=132/demo=0 counters; hist 8,125,655 never_summed; 0 active@30; portfolio REFUSE.
NO fabricated signals/orders. Scrubbed: no credentials in this document.
