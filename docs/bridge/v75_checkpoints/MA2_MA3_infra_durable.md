# MA2+MA3 INFRA DURABLE + PATCHER SAFETY (v75) — 20261231T105738Z
- boot-order priorities set: dbus=5 slim=10 envstart=15 x11vnc=20 metatrader=30; metatrader startretries=20
- R266 safety: section-aware configparser parse (strict=False); candidate validated via supervisor.options.ServerOptions.realize BEFORE swap; EOF-reparse guard; last-known-good backup taken BEFORE swap; atomic copy
- reread verbatim: No config updates to processes
- update DEFERRED to boot (priorities are boot-order semantics; reread-only avoids restart storm; MA6 drill exercises supervised restart separately)
- metatrader command unchanged: /bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_attach.ini
# MA2 conf evidence (boot-order lines verbatim)
[program:slim]
priority=100
[program:x11vnc]
priority=200
[program:dbus]
priority=300
[program:envstart]
priority=400
[program:metatrader]
