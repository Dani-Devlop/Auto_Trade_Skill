# PHASE 2N — v23 SUMMARY (cycle-1, 2026-12-16, STOP point reached)

Directive: PERSISTENT WINE RESTORE (/root) + BRIDGE B4 + FORWARD CONTINUATION (v23; no image rebuild).
All missions W1-W8 executed; every claim below traces to a committed artifact in this folder.

## Results at a glance
| Mission | Result | Evidence |
|---|---|---|
| W1 SSH diagnose | DONE (verdict: /opt/wine-edge INTACT; owner premise reconciled — checked path bin/wine never existed) | W1_diagnosis.md |
| W2 wine -> /root | DONE via COPY (774MB, wine-11.21, exit 0; resolver p:-fix staged as fallback, not executed; no download needed; NO compile) | W2_wine_restore.md |
| W3 persistent launcher | DONE (/root/launch_mt5.sh; pid 3018; ini Expert=ejtraderMT.ex5 corrected) | W3_launch.md |
| W4 bridge verify | PASS attempt 1 (15557 LISTEN; Bound/authorized/hedging/demo journal lines; instance-1 untouched) | W4_verify.md |
| W5 B4 read-only | PASS on-device localhost; PUBLIC route FAIL 2/2 (ConnectionReset; Railway proxy fronts only) | W5_b4.md + b4_result_local.json |
| W6 prereg + wiring | prereg_v22_broker_source committed (PREREGISTERED-NOT-ACTIVE; AD-017; namespace data/forward/broker/ isolated; forward_start unchanged); real-spread calibration evidence recorded; broker M1 bars BLOCKED (EA v3.04 has no RATES) | docs/bridge/prereg_v22_broker_source.md + data/preregistration/prereg_v22_broker_source.json + data/forward/broker/NAMESPACE.md |
| W7 persistence hardening | /root/boot_restore.sh staged+syntax-checked (owner pastes ONE line after any redeploy: `sh /root/boot_restore.sh`); branches dry-verified | boot_restore.sh |
| W8 forward pipeline | LIVE: 67 cycles, collector_rc=0 executor_rc=0, failures=0; counters forward 0/0, research 50; historical 8,125,655 NEVER summed; pass-set=0; no order code | data/forward/counters.json + forward_service_heartbeat.json |

## Honest disclosures (verbatim, no bar lowering)
1. Owner premise "redeploy wiped /opt" does NOT hold on the container reachable at ssh:53142 —
   /opt/wine-edge (774MB) and the /usr/bin/wine wrapper (Dec 15 23:15) are intact and functional
   (wine-11.21 exit 0). Owner checked /opt/wine-edge/bin/wine — nonexistent layout (real: usr/bin/wine).
   The persistent /root/wine-edge copy was still completed per the v23 goal (survives future redeploys).
2. B4 public route (tramway:15557) resets ZMTP data 2/2 attempts — same signature as v22 when no peer
   behind the proxy; EA proven bound on-device. bridge=UP-LOCAL / PUBLIC-UNREACHABLE. Owner-side item:
   check Railway TCP port mapping for 15555-15558. No rebuild performed (R2).
3. EA label (EURUSD,H1) despite ini ExpertPeriod=M1 — identical to v21-proven launch3; read-only
   actions unaffected.
4. Broker M1 bars NOT pullable (EA v3.04 lacks RATES action; HISTORY params never archived, never
   guessed) → broker namespace starts with quote-snapshot evidence only (EURUSD spread=3 points).
5. boot_restore.sh syntax-checked + branch-dry-checked only; NOT fully executed now (would kill the
   live bridge instance-2 to relaunch it — unnecessary downtime; idempotency verified by inspection).

## System changes on container (R4, all under persistent /root or transient /root/src)
1. /root/wine-edge (new, 774MB copy) 2. /root/src/wine_resolver_p.py (new, staged fallback)
3. /root/launch_mt5.sh (new) 4. /root/boot_restore.sh (new) 5. mt5_login.ini rewritten (600)
6. /root/src/w23_*.sh diagnostic scripts (new) 7. MT5 instance-2 process started (pid 3018)
8. /root/src/mt5_inst2.log appended. NOT touched: supervisord services, instance-1, root pw,
   /opt, /usr — R2/R3 preserved.

## Forward state (unchanged invariants)
forward_start=2026-12-12T16:53:54Z (epoch 1797094434); Track A pullback_ma__p1__be1r_t__long @0.10%;
Track B DEFAULTS squeeze_break+vol_breakout ACTIVE 2/2; Track C research-only (50 trades, never counts);
PASS SET=0 — nothing votes/executes; V8 rc=7 guard intact; counters increment only on real forward
occurrences; MC 10,000 separate; per-candidate accrual toward n>=200 FORWARD continues (0/0 today).

## STOP
Cycle-1 report complete. Awaiting owner words: done / REBUILD_IMAGE / CONNECT MT5 / CONNECT LIVE /
AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / STOP CAMPAIGN / ROTATE NOW.
