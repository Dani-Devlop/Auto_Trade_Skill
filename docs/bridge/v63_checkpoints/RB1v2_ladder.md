===RB1v2 DIAG + LADDER===
Thu Dec 31 06:50:28 UTC 2026
--- full today log: network/login lines ---
NR	2	06:22:42.351	Accounts	deleted due security reason
(count: 0)
--- terminal config dir ---
ls: /root/Metatrader/config/: No such file or directory
--- charts profile dir now ---
total 16
drwxr-xr-x    2 root     root          4096 May 20  2025 .
drwxr-xr-x    6 root     root          4096 May 20  2025 ..
-rw-r--r--    1 root     root          2754 May 20  2025 chart01.chr
-rw-r--r--    1 root     root            28 May 20  2025 order.wnd
=== attempt A1: Expert without extension ===
1
metatrader: stopped
metatrader: started
--- status ---
metatrader                       RUNNING   pid 12187, uptime 0:01:17
--- EA journal ---
EA journal EMPTY
--- ports ---
not listening
--- Expert lines in terminal log ---
=== attempt A2: Expert with Experts\\ path ===
[StartUp]
Expert=Experts\ATS_BridgeV9OrderV2_dedup_attach.ex5
metatrader: stopped
metatrader: started
--- status ---
metatrader                       RUNNING   pid 12271, uptime 0:01:16
EA journal EMPTY
not listening
--- Expert lines ---
===RB1v2 DONE===
