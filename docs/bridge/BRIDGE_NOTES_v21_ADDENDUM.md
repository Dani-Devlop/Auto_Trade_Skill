# BRIDGE_NOTES — v21 ADDENDUM (PHASE 2L, 2026-12-15/16 UTC)

- Author: Dani-Devlop (owner) + agent session 2026-12-15/16
- Supersedes nothing; extends `docs/bridge/BRIDGE_NOTES.md` (MASTER v20). Every claim traces to a verbatim log line or checkpoint file; failures verbatim; no fabricated connection.

## 1. Part A — Wine upgrade on the Alpine Railway container: SUCCESS (wine 11.21)

Route results (bounded per R8; `wine --version` verified after each):

| Route | Result | Evidence |
| --- | --- | --- |
| A1 clean repos | OK — removed 3 lines (edge/community, winehq 3.18 x2 duplicated); `apk update` OK (v3.13.12, 13911 pkgs) | `wineA1_A2probe.md` |
| A2 Alpine edge (correct arch path) | **SUCCESS — wine 11.21-r0 from edge/community**. Host apk-tools 2.10 solver FAILS on edge indexes (verbatim: `so:libxml2.so.2 (no such package) required by sane-1.4.0-r4`, twice incl. `--allow-untrusted` retry). Bypassed the solver: python mini-resolver over edge APKINDEX (`p:` provides), 93 pkgs / 253 MB downloaded + extracted to `/opt/wine-edge` (ISOLATED root; zero host mutation) | `wineA2_install.md`, `wineA2_install_try2.md`, `wineA2_install_try3.md` |
| A2 functional test | `wine --version` = `wine-11.21` (exit 0); `wineserver --version` = `Wine 11.21`; fresh prefix `/root/.wine11-test` created; `wine reg query ... /v ProductName` = `Windows 10 Pro` | `wineA2_functional.md` |
| A3/A4/A5 | SKIPPED per v21 stop rule (version >= 7 reached at A2) | this section |

Known degraded bit (disclosed): OpenGL via edge mesa needs edge musl 1.2.6 (`qsort_r` missing in host musl 1.2.2) → `OpenGL support is disabled` under host-loader mode. MT5 charts are GDI — charts work anyway (§2). A4 gates: disk 23.3 GB free (passes), RAM 723 MB total (Railway gave less than the 1235 MB in the v21 config; later reallocated to 1235 MB).

## 2. Part B — MT5 6410 on Wine 11.21: chart subsystem WORKS; EA attach + ZMQ bind PROVEN

Verbatim journal lines (instance 2, `/root/Metatrader2/logs/20261215.log`, account masked):

```
RO  0  23:28:18.249  Terminal  MetaTrader 5 x64 build 6410 started for MetaQuotes Ltd.
OJ  0  23:28:18.250  Terminal  Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655 96-Core, AVX2, 0 / 1 Gb memory, 21 / 24 Gb disk, GMT+0
PL  0  23:28:24.237  Experts   expert ejtraderMT (EURUSD,H1) loaded successfully
HN  0  23:28:24.428  Network   '[ACCT]': authorized on MetaQuotes-Demo through Access Point EU 1
ME  0  23:28:24.599  Network   '[ACCT]': trading has been enabled, demo account - hedging mode
```

EA journal (`/root/Metatrader2/MQL5/Logs/20261215.log`):
```
IP  0  23:28:24.858  ejtraderMT (EURUSD,H1)  Binding sockets...
CD  0  23:28:24.858  ejtraderMT (EURUSD,H1)  Bound 'System' socket on port 15557
```
`netstat -tlnp`: `0.0.0.0:15557 LISTEN 1068/wineserver`.

KEY v20 blockers now RESOLVED on Wine 11.21:
- v20 blocker "chart error loading chart [] on every path" — GONE: chart `[EURUSD,M1]` created and rendered (window title evidence on instance 1 after restart, and EA attach produced a live `EURUSD,H1` chart on instance 2).
- v20 blocker "`[StartUp] Expert` ignored by 6410" — GONE: the directive now works; the only correction needed was the path (MT5 prepends `Experts\` itself): `Expert=ejtraderMT.ex5` (a doubled path `Experts\Experts\ejtraderMT.ex5` is refused verbatim: `MQL5 expert 'Experts\Experts\ejtraderMT.ex5' not found from start config`).

ZMQ read-only client (M5/B4): staged `/root/src/zmq_ro_test.py` (pyzmq — NOT importable on container: py3.8/pip20 cannot build pyzmq 27; py3-zmq absent in 3.13 repos; verbatim in `wineB4_zmq_ro_test.md`). A pure-stdlib ZMTP 3.1 NULL client was written instead: `/root/src/zmtp_ro_client.py` (R1: sends ONLY ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO; TRADE is never sent and no code path exists for it). It was uploaded to the container but its first run was cut by the restart incident (§3) before producing output — **B4 RESULT = UNTESTED (not failed, not passed)**.

## 3. Restart incident (honest) + current container state

~2026-12-15T23:33Z, while a pip build of pyzmq (build-base/gcc) and two `wineboot --update` processes were running beside MT5, the container died and Railway restarted it (same container, fs PERSISTED; suspected OOM — unproven, logged as hypothesis):
- sshd (manual process) dead again — R5 condition; restored earlier at session start via VNC-typed `/usr/sbin/sshd`; now awaiting owner assist (§5).
- MT5 instance 2 (manual, setsid) died; instance 1 (supervisord unit) auto-started on supervisord restart and is RUNNING — window title `MetaTrader 5 - Netting - [EURUSD,M1]` proves the chart subsystem works; NO account logged in on instance 1 (first-run wizard showing).
- `/usr/bin/wine` wrapper (v21 B1, host-musl mode) SURVIVED and is what the supervised metatrader unit uses — proves fs persisted.
- `/root/.wine` was backed up to `/root/.wine.bak403` (162 MB) BEFORE any wine11 touch (rollback available).
- ZMQ 15555-15558 ARE publicly mapped on Railway (`tramway.proxy.rlwy.net:1555x` TCP-accept verified from outside) — once the EA binds 15557 again, the read-only test can run directly from outside without sshd.
- x11vnc/slim flaky (SLiM login prompt re-appeared after the restart; X session has no WM/terminal — GUI shell restoration attempts by the agent: SLiM login eventually succeeded but the session starts no terminal; wine dialog pointer events unreliable — bounded attempts exhausted per R8; see §5).

## 4. Part C/D — forward campaign pivoted to exchange feeds (per owner 2L C3)

- MT5/ZMQ bridge bars are NOT collected (no EA attached after restart; AD-017 pre-registration still required before ANY broker-bar mixing — unchanged).
- `scripts/v14_collector.py` was run from the agent sandbox (disclosed location change; container shell unavailable). Three operational bugfix commits, all DISCLOSED verbatim in the messages:
  1. `5cb4ab1` bugfix(YH_TF) — AUTHORIZED per owner 2L-C3 (normalize 1h->h1, 15m->m15, 1d->d1, 4h->h4; fixes `YH_TF['1h']` KeyError + poll-interval fallthrough).
  2. `cd5f7d9` bugfix(YH_TICKER) — engine symbol vs Yahoo ticker swap (HTTP 404 verbatim evidence); storage keys unchanged. Flagged for owner review.
  3. `813aa44` fix(COT_IMPORT) — intel/ on sys.path (`No module named 'httpc'` verbatim).
- Forward stores (append-only csv.gz + sha256-12 manifest, checkpoints, heartbeat, backfill log) under `data/forward/`; bars/trades stay execution-host-local per V1 (whitelist carries manifest+sha only).
- Cycle-1 (2026-12-16T00:05Z): 35 scenarios (A 3 / B 14 / C 18) evaluated on REAL forward bars; `forward_paper_trades=0` (Track A/B: 0 forward occurrences so far — window ~3.3 days), `research_trades=34` (Track C research-only, never counts); counters 0/0/0 for A/B/C-attribution; historical 8,125,655 never summed; pass-set=0; V8 rc=7 guard active; NO order code paths (refusal guard present).
- Honest gaps: TONUSDT Binance fetch FAIL (0 rows, logged verbatim, no fabrication); T3 liquidity gate admitted 1/5 (PEPEUSDT); COT CHFJPY unsupported (0 records, logged); bars collected to 2026-12-16T00:05Z with manifest+sha pushed (`2475999`).

## 5. Exact human steps to restore shell + instance 2 (R7 — no guessing required)

Preferred (Railway dashboard → service → Shell tab):
1. `nohup /usr/sbin/sshd >/dev/null 2>&1 &`
2. Keeper (recommended): `nohup sh -c 'while true; do pgrep -x sshd >/dev/null || /usr/sbin/sshd; sleep 30; done' </dev/null >/dev/null 2>&1 &`
3. Relaunch instance 2 (login config already on disk with `Expert=ejtraderMT.ex5`):
   `cd /root/Metatrader2 && WINEPREFIX=/root/.wine DISPLAY=:0 nohup /usr/bin/wine terminal64.exe /portable /config:mt5_login.ini </dev/null >> /root/src/mt5_inst2.log 2>&1 &`
4. Verify: `netstat -tlnp | grep 15557` then the agent runs the pure-stdlib read-only test (`python3 /root/src/zmtp_ro_client.py` or externally against `tramway.proxy.rlwy.net:15557`).
No re-login needed on instance 1; do NOT restart supervisord services; do NOT redeploy.
