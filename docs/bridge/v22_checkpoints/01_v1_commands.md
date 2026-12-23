# PHASE 2M — V1: THE 3 HUMAN-PASTE COMMANDS (emitted 2026-12-16, verbatim as shown to owner)

Where to paste: Railway web terminal OR VNC desktop 'st' root terminal
(VNC: shortline.proxy.rlwy.net:37847, desktop login root). Paste (a), then (b), then (c).
No secrets are embedded — credentials are read on-device from /root/.env (chmod 600) and never printed.

--- COMMAND (a) — restore sshd ---------------------------------------------
ssh-keygen -A 2>/dev/null; /usr/sbin/sshd; sleep 1; netstat -tlnp | grep sshd || echo FAIL_NO_SSHD_LISTENER

SUCCESS CHECK: you see a line like
  tcp  0  0 0.0.0.0:22  0.0.0.0:*  LISTEN  <pid>/sshd
=> "SSHD OK". (Railway maps public 53142 -> internal 22, per v20 evidence.)

--- COMMAND (b) — relaunch MT5 instance-2 under wine-edge with corrected EA autostart ---
# (v21-proven launch pattern, launch3; kills ONLY a previous instance-2 — pattern
#  'config:mt5_login.ini' is unique to instance-2; supervisord services untouched, R2)
pkill -f 'config:mt5_login.ini' && echo "killed previous instance-2" || echo "no previous instance-2 running"
python3 - <<'PYEOF'
login = server = password = None
for line in open("/root/.env"):
    k, _, v = line.strip().partition("=")
    if k == "MT5_LOGIN": login = v
    elif k == "MT5_PASSWORD": password = v
    elif k == "MT5_SERVER": server = v
ini = ("[Common]" + chr(10)
    + "Login=" + (login or "") + chr(10)
    + "Password=" + (password or "") + chr(10)
    + "Server=" + (server or "") + chr(10)
    + "NewsEnable=0" + chr(10)
    + "[StartUp]" + chr(10)
    + "Expert=ejtraderMT.ex5" + chr(10)
    + "ExpertSymbol=EURUSD" + chr(10)
    + "ExpertPeriod=M1" + chr(10))
open("/root/Metatrader2/mt5_login.ini", "w").write(ini)
import os
os.chmod("/root/Metatrader2/mt5_login.ini", 0o600)
print("ini written: Expert=ejtraderMT.ex5 (corrected; no doubled Experts)")
PYEOF
mkdir -p /root/src
cd /root/Metatrader2
WINEPREFIX=/root/.wine DISPLAY=:0 setsid nohup /usr/bin/wine terminal64.exe /portable /config:mt5_login.ini < /dev/null >> /root/src/mt5_inst2.log 2>&1 &
echo "launched pid=$! - wait ~110s for boot+login+chart+EA, then paste command (c)"

SUCCESS CHECK: "ini written: Expert=ejtraderMT.ex5" printed AND "launched pid=<N>" printed.
(If /usr/bin/wine is missing — it persisted across the restart per v21 — report the error
output verbatim; do NOT improvise.)

--- COMMAND (c) — verify bridge (eyeball) ----------------------------------
netstat -tlnp 2>/dev/null | grep 1555 && echo "PORT_OK: 15557 LISTENING" || echo "PORT_FAIL: nothing on 1555x"
E=$(ls -t /root/Metatrader2/MQL5/Logs/*.log 2>/dev/null | head -1)
[ -n "$E" ] && iconv -f UTF-16LE -t UTF-8 "$E" 2>/dev/null | grep -a "Bound\|15557\|ejtrader" | tail -6
T=$(ls -t /root/Metatrader2/logs/*.log 2>/dev/null | head -1)
[ -n "$T" ] && iconv -f UTF-16LE -t UTF-8 "$T" 2>/dev/null | sed 's/[MT5-LOGIN-SCRUBBED-v48-R122]/[ACCT]/g' | grep -a "authorized\|Expert\|chart" | tail -6

SUCCESS CHECK (both lines = BRIDGE UP):
  PORT_OK: 15557 LISTENING
  a journal line: Bound 'System' socket on port 15557
If PORT_FAIL: paste the FULL output of (c) back to the agent — do not retry blindly (R8).

--- AFTER (c) ---------------------------------------------------------------
Reply "done" (or paste the (c) output). The agent then runs B4 READ-ONLY via the PUBLIC port
tramway.proxy.rlwy.net:15557 from the sandbox (validated pure-stdlib ZMTP 3.1 NULL client;
actions ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO only; TRADE is never sent; pass-set=0).
No sshd needed for B4. Owner may also eyeball the chart on VNC (EURUSD M1 chart + EA label).
