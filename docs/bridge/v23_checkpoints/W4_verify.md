# v23 W4 — BRIDGE VERIFY: 15557 LISTEN + JOURNAL EVIDENCE (attempt 1 of <=2, PASS)

`sh /root/src/w23_w4.sh` at 2026-12-16T10:21:45Z (after 110s wait). Verbatim:

```
--- instance-2 processes:
 3018 root      0:19 {main} terminal64.exe /portable /config:mt5_login.ini
--- netstat 1555x:
tcp        0      0 0.0.0.0:15557           0.0.0.0:*               LISTEN      16/wineserver
--- supervised instance-1 (must still be alive, R2):
 2773 root      1:53 {main} /root/Metatrader/terminal64.exe /portable
--- terminal journal (newest=/root/Metatrader2/logs/20261216.log, acct masked):
EK	0	10:19:48.562	Network	'[ACCT]': authorized on MetaQuotes-Demo through Access Point EU 1
NK	0	10:19:48.871	Network	'[ACCT]': trading has been enabled, demo account - hedging mode
LO	0	10:19:48.871	Network	'[ACCT]': balance management has been disabled - demo account
--- EA journal (newest=/root/Metatrader2/MQL5/Logs/20261216.log):
JM	0	10:19:49.090	ejtraderMT (EURUSD,H1)	Binding sockets...
MN	0	10:19:49.093	ejtraderMT (EURUSD,H1)	Bound 'System' socket on port 15557
--- mem: available 603 MB
```

## Checks vs directive
- `netstat | grep 1555` → **15557 LISTEN** PASS.
- journal `Bound 'System' socket on port 15557` → PASS (EA journal).
- journal `authorized` → PASS (MetaQuotes-Demo, Access Point EU 1).
- journal `hedging` → PASS ("trading has been enabled, demo account - hedging mode").
- demo-mode → PASS ("demo account" twice; balance management disabled).
- instance-1 supervised service untouched (pid 2773 still alive) — R2 PASS.
- Attempt count: 1 (no retry needed).

## Note (verbatim, no interpretation)
EA label shows `(EURUSD,H1)` although ini sets ExpertPeriod=M1 — same behavior as the
v21-proven launch3 (checkpoint wineB2_launch3.md, 2026-12-15T23:28). Read-only B4 actions
(ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO) are chart-timeframe-independent; recorded as-is.
