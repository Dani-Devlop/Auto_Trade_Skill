# v26.1 cycle-1 phase summary — PHASE 2Q.1 (PERSISTENT ON-DEVICE ACCRUAL + DATA-STARVATION FIX + 3-MONTH TRACK A/B)

Date: 2026-12-16 (device UTC). Owner words effective this cycle: **AUTHORIZE DATA FIXES P1-P3**; **CONTINUE_3MONTH** (PATH 1). Stop word available: ACCEPT_HONEST_ZERO. CONNECT MT5 / CONNECT LIVE remain separately gated. Track D RETIRED (not revived, R12).

## Mission matrix

| Item | Status | Evidence |
| --- | --- | --- |
| V0 persistent on-device runner | DONE | /root/ats (codeload tarball b816354) + /root/forward_state volume; pipeline_loop.sh supervisor (collector daemon + executor 60s + tg_daily + heartbeat); 2+ cycles rc0; boot_restore.sh extended (sshd+inst2+inst3+resub+pipeline), idempotent self-test passed |
| V1 data fixes P1-P3 | DONE | P1: 15m wired for SI=F + CHFJPY=X (chunked, resume-safe; 11 forward day-files accrued); P2: contexts rewritten h1=2400/2400/2400, m15=1200x3, d1=700x3 (sha manifest updated); P3 starvation fixed (was: h1 ctx 1575-1692 < 2400 -> h4 series <= 600 buckets -> "insufficient forward/context bars yet"); data/historical h1 already 11,054-11,855 >= 2400 (verified, no change needed) |
| V2 unblock verify | DONE | STARVED_CELLS 0/17 (was 9/17). Track A cell-trades 11 (rate 2.71/day -> n200 ~74d ~2027-02-28); Track B 10 (2.46/day -> ~81d ~2027-03-07); honest linear, regime-dependent; h4 cells load+replay with 0 signals yet (honest, no fabrication) |
| V3 accrual + auditor | DONE (cycle-1) | Device pipeline runs 24/7; sandbox SFTP-fetched /root/forward_state -> repo data/forward; counters recomputed by engine only; historical 8,125,655 never summed |
| V4 broker ACTIVE isolated | VERIFIED | instance-3 AgentBridge M1 wire age 6s at fetch; resub loop 4/4 symbols; spread snapshots flowing; counted source stays exchange feeds (R9/AD-017) |
| V5 ledger+anatomy | DONE | Lessons 17-19 appended to Learned4BookAfterBackTest.md; anatomy refreshed with v26.1 state |
| V6 demo ladder | LOCKED | Stage0 paper NOW; Stage1 needs FULL forward bar pass AND owner CONNECT MT5; never auto-live |
| V7 honest fork | Owner chose CONTINUE_3MONTH | Running |
| V8 promotion | NOT TRIGGERED | PASS SET = 0 (enforced); StrategyAfterPassedBackTest.md untouched |

## Deviations disclosed verbatim (R4)

1. **numpy/pandas via Alpine musl-native apk binaries (py3-numpy 1.19.5, py3-pandas 1.1.5), not manylinux wheels**: Alpine 3.13.4/musl python3.8 has NO musllinux numpy wheels for py3.8 (musllinux starts 1.26/py3.9) and manylinux wheels are glibc-linked (import would fail). No compile anywhere (R6 satisfied). sliding_window_view shim added (validated byte-identical vs native, incl. NaN + ValueError parity).
2. **curl absent on device** -> tarball fetched via python urllib (codeload reachable; GH API OK).
3. **forward_execution runs --no-collector**: the supervisor runs the collector as its own daemon; the in-service collector would double-poll exchange APIs. Design choice disclosed; engine semantics unchanged.
4. **COT CHFJPY: unsupported (0 records)** verbatim from device collector log (CFTC fetcher reports unsupported for the cross); historical COT side still merged from script repo.
5. **v26_tg_daily.py SyntaxError (device, 18:12-18:25Z, child crash-restarted 8x under bounded backoff)**: string-literal + `%` tuple split across lines; fixed b816354; compile-checked py3.8 + live send test. A sandbox test-send (780 chars, PRE-fix test-root numbers) hit the owner chat first; canonical device daily #1 delivered 766 chars after the fix.
6. **bridge_alive.json last full write 12:04:27Z while .tmp refreshed 18:17Z** — operative freshness proof = M1_*.csv age <10s; alive-json cadence anomaly noted verbatim, not yet root-caused (UNTESTED hypothesis: EA write interval).

## Stop condition

STOP after cycle-1. Awaiting owner words: CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW.
