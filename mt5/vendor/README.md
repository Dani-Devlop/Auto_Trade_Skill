# mt5/vendor/ — build-dependency provenance for the v45 SA1 compile (R104)

## Why this directory exists

The deployment image ships image-native ZeroMQ MQL5 headers
(`Include/Zmq/*.mqh`, May-2025 vintage, third-party dj/mql-zmq lineage) that
`mt5/ATS_Bridge.mq5` includes. The device's CURRENT MetaEditor (build-6410-era
binary uploaded during the v42 PA1 repair, plus the terminal's own LiveUpdate)
enforces stricter `char[]`/`uchar[]` conversion rules than the MetaEditor that
originally compiled these headers. SA1 compile attempt 2 (2026-12-23) therefore
failed with **26 errors + 2 warnings, ALL inside the image headers** — zero
errors in ATS_Bridge.mq5 itself:

- `Socket.mqh(98-101,105)` import decls `const char &addr[]` vs `uchar[]` call sites
  (`StringToUtf8` produces `uchar[]`); bind/unbind/connect/disconnect buffers `char arr[]`
- `ZmqMsg.mqh(55)` `zmq_msg_gets(...,const char &property[])` vs `uchar buf[]` call site
- `SocketOptions.mqh(335,351)` `char buf[]` in getStringOption/setStringOption
- `Zmq.mqh(44)` `zmq_has(const char &capability[])` vs `uchar capstr[]` call site

## Contents

| Path | What | Provenance |
| --- | --- | --- |
| `Zmq_original_may2025/` | 8 pristine header files, byte-exact | extracted from the device image tree `/root/Metatrader/MQL5/Include/Zmq/` on 2026-12-23 00:10Z; snapshot tgz sha256 `b1a6e597d550aa24874e1902e8787e7d4720f5c214c31f3e1520406a5e7c2621` committed by the device pusher to `data/forward/reports/v45_zmq_include_snapshot.tgz` |
| `Zmq_patched_v45/` | 8 headers, minimal type-level patches | built by `scripts/v45_vendor_patch.py` (counted replacements, fails loudly on drift) |

Patches (TOTAL = 5 import decls + 6 buffer decls, NOTHING else changes):

1. `Socket.mqh`: `const char &addr[]` -> `const uchar &addr[]` in
   zmq_bind / zmq_connect / zmq_unbind / zmq_disconnect / zmq_socket_monitor
   import decls; `char arr[]` -> `uchar arr[]` at the 4 call sites.
2. `ZmqMsg.mqh`: `const char &property[]` -> `const uchar &property[]` in
   zmq_msg_gets import decl.
3. `SocketOptions.mqh`: `char buf[]` -> `uchar buf[]` in getStringOption +
   setStringOption.
4. `Zmq.mqh`: `const char &capability[]` -> `const uchar &capability[]` in
   zmq_has import decl; file re-encoded UTF-16LE -> UTF-8 with BOM (content
   otherwise identical).

## ABI safety

MQL5 DLL-import array parameters pass a pointer regardless of the
`char`/`uchar` element type — the change is compile-time type checking only;
the wire bytes (`StringToUtf8` output, UTF-8) and call targets are identical.
`StringToUtf8(const string, uchar&[], bool)` is the image's own native helper
(`Include/Mql/Lang/Native.mqh`), so every patched call site now feeds it
exactly the buffer type it declares.

## Deployment (SA1)

- Device originals backed up to `/root/Metatrader/MQL5/Include/Zmq_orig_backup_v45/`
  before any overwrite (reversible; original sha256s pinned in the test).
- Patched files copied over `Include/Zmq/`; image-native `ejtraderMT.ex5` is
  precompiled and unaffected (never recompiled, never attached — R104).
- Recompile is the bounded variant 3/3 of the SA1 playbook (attempt 1: missing
  DISPLAY — wine exited silently; attempt 2: 26 header errors; attempt 3: this
  vendor deploy). If it fails, the bridge stays WAITING_FOR_EA honestly.
