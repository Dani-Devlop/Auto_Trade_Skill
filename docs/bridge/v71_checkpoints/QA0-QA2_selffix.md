# v71.2 QA0-QA2 SELF-FIX (fresh-device blockers) — 2026-12-30T21:50..22:49Z

## QA0 (windows #1-#2): banner+auth PROVEN; fresh-device truth (verbatim)
- Alpine v3.13 / py3.8.15 / pip 20.3.4 / numpy 1.19.5 PRESENT (prompt's "numpy missing" superseded; disclosed) / pyzmq MISSING / NO bash / NO jq
- /root/ats HEAD = 8cd314a EXACT origin (owner clone clean)
- /root/forward_state baked (v70_dispatch/v70_watch/2-line decisions/ladder_counters; counters.json ABSENT -> R267 wipe-repair pending)
- MTDIR /root/Metatrader (terminal64+metaeditor64) + wine 4.0.3 alive; terminal64 NOT running; supervisord metatrader FATAL
- device .env ABSENT (no MT5 creds; watcher crashed on it earlier today per v702_watch.log)

## QA1 (window #5): DEPS LADDER -> DEPS_OK
- bash installed; pip 25.0.1; pyzmq generic 27.1.0 install-broken-import -> pin 26.4.0 OK
- DEPS_OK numpy=1.19.5 zmq=26.4.0 libzmq=4.3.5 py=3.8.15 (verbatim)

## QA2 (windows #5-#20): LFS/pointer repair (R267/R270 adapted to device truth)
- ROOT CAUSE: image MT5 binaries = 134/133-byte Git LFS pointers ("Bad EXE format" reproduced); repo has NO LFS binaries (supersession disclosed; on-device compile path per v70.2 S6 design)
- dlls: libzmq.dll 449,536B + libsodium.dll 401,408B fetched DEVICE-SIDE from ejtraderLabs/Metatrader5-Docker LFS by pointer oid, sha256-VERIFIED, placed
- terminal64.exe 127,725,264B (ee0871f4...) + metaeditor64.exe 60,826,856B (6d35e9ab...) fetched device-side by own pointer oids, sha-VERIFIED, placed 755
- supervisord bounded patch (R266): environment=DISPLAY=:0 inserted; command += /config:/root/ats/device_run/mt5_login.ini; reread/update; FATAL->RUNNING
- /root/ats/.env (600) rebuilt from owner-provided values (never echoed/committed); login ini 600 with [StartUp] Expert=ATS_BridgeV9Order.ex5
- EA compiles: ATS_BridgeV9OrderV2_attach.ex5 (InpEnableOrders=true variant, owner word AUTONOMOUS_DEMO+TINY-SIZE-ACK; disclosure in source header) + V2/dedup + DATA EA ATS_Bridge.ex5 compiled; v1-name ATS_BridgeV9Order.ex5 detached-compile in progress
- terminal build 4885 -> LiveUpdate build 6410 downloaded (journal verbatim "LiveUpdate downloaded successfully"); chart-creation failure on Wine 4.0.3 = known v20 limitation (carried)
- window discipline (R260): 20 windows logged in scripts/v712_windows.log (2 local runner bugs disclosed: bash-absent rc=127, timeout-arg parsing; 1 tool 10-min ceiling kill at window #6b -> detached nohup+poll pattern adopted)
