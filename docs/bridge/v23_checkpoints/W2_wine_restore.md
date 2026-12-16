# v23 W2 — WINE RESTORED TO PERSISTENT /root/wine-edge (2026-12-16T10:18:57Z)

## Route decision (evidence-driven, bounded, R6/R8)
Directive allowed: (1) re-extract cached apks, or (2) bounded re-download via edge-APKINDEX resolver.
W1 evidence: NO cached apks under /root; **BUT /opt/wine-edge INTACT** (774MB, wine-11.21 ver_exit=0).
Cheapest bounded route therefore = **COPY the intact tree** into persistent /root (zero download,
zero compile — R6 preserved; no network dependency). The fixed resolver (`p:` field) was staged at
`/root/src/wine_resolver_p.py` as the documented FALLBACK for a true post-redeploy wipe; NOT executed.

## Execution (verbatim)
```
== W2 2026-12-16T10:18:57Z restore wine -> /root/wine-edge (route: COPY from intact /opt/wine-edge) ==
copy_exit=0
du -sm /root/wine-edge           -> 774
/root/wine-edge/usr/bin/wine --version (host-musl loader mode, LD_LIBRARY_PATH=/root/wine-edge/usr/lib)
  -> wine-11.21 , rootver_exit=0
wineserver --version -> Wine 11.21
/root/wine-edge/lib/ld-musl-x86_64.so.1 -> 670312 bytes (present)
df: 24.6G total, 4.4G used, 20.2G free (18%)
free -m: available 804
```

## System changes (R4)
1. New directory: `/root/wine-edge` (774MB, copy of /opt/wine-edge, `cp -a`, mtimes preserved).
2. New file: `/root/src/wine_resolver_p.py` (fallback resolver, provides `p:` field — fixes v21
   `I:`-as-provides bug; staged only, not executed).
3. New files on device: /root/src/w23_w1_diag.sh, w23_w1b_verify.sh, w23_w2.sh (diagnostic/restore scripts).
No service touched; no compile; no host mutation outside /root (R2/R6).

## Verification requirement (directive)
`/root/wine-edge/usr/bin/wine --version >= 11` → **wine-11.21 PASS (exit 0)**.
