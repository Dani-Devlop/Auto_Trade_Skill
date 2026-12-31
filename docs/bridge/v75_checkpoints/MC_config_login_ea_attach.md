# MC CONFIG-LOGIN + HEADLESS EA ATTACH (v75) — 20261231T111323Z — RESULT: WAITING (verbatim)
## MC0-MC2 login ladder (R276)
- attempt 1: fresh-cred ini rebuilt at runtime from /root/.env (UTF-8 no BOM; values never echoed; backup device_run/mt5_attach.ini.pre_v75_*); supervised restart 11:06:21Z; journal: ZERO authorization attempt (only carried 07:21 FPMarketsKE-Live Invalid-account line from OLD ini era, before rebuild)
- attempt 2: UTF-16LE ini variant; cold start (wineserver -k + supervisor restart) 11:07:14Z; journal: ZERO authorization attempt again
- v73 verdict RE-VERIFIED: MT5 6416 under wine 11.21 ignores /config [Common] Login/Password/Server (two encodings). MC3: STOP + disclose; no retry storm.
## MC4-MC7 headless EA attach ladder (R279, HEADLESS-ATTACH owner word)
- MC4/MC5: chart01/ch02 expert blocks injected (chart01=ATS_Bridge; chart02=ATS_BridgeV9Order; ex5 sha check: ATS_BridgeV9Order.ex5 == ATS_BridgeV9OrderV2_attach.ex5 = 191bdae6973f0911 -> baked InpEnableOrders=true variant; flags=339 expertmode=3 allowdll=1)
- attempt 1: block after </chart> closing tag -> NO load (MQL5/Logs empty)
- ROOT CAUSE discovered: .chr is XML-ish (<chart>...</chart>); first injection landed OUTSIDE root
- attempt 2 (MC6 cold start): block INSIDE </chart> + period_flags=0 + algorithm=1 -> NO load (MQL5/Logs STILL empty since dir creation; no 'loaded successfully' anywhere)
- MC7: Experts log 'loaded successfully' = ABSENT (MQL5/Logs/ empty) verbatim
## MC8/MC9
- 15557 PONG: NO REPLY (Again) verbatim; 15558 PONG: NO REPLY (Again) verbatim; M1 age check: UNREACHABLE (no bridge)
## MC10 hygiene
- mt5_attach.ini 600 untracked; tracked-tree value scan rerun -> clean (see MA10 evidence)
## MC11 final tier
- MT5 TIER = WAITING verbatim (login BLOCKED_CONFIG_IGNORED + EA attach BLOCKED_CHR_INJECTION_IGNORED); paper tier UNAFFECTED (R274)
- bridges 15557/15558 DOWN verbatim; MA6 restart drill PARTIAL: X alive (MB6 screenshot proof) + MT5 supervised RUNNING across 3 restarts + bridges-down disclosed (EA auto-attach unachievable without owner)
- OWNER ASK queued (TG): single owner login via VNC (turntable.proxy.rlwy.net:28066) + manual EA attach would unlock DATA+ORDER bridges; zero owner actions REQUIRED by this cycle (owner may rest)
# MC10 hygiene post-attempts — 20261231T111323Z
- value-based hits after login attempts + ini rebuilds: 95 (tracked tree)
