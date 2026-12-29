# v62 RA0+RA1 — BRIDGE VERIFY (15557/15558, Experts init, M1 age, round-trip) — 2026-12-29 cycle

Verdict up front (R228 discipline): **BRIDGE NOT VERIFIED — WAITING_FOR_EA stands; NO accrual claims made this cycle.** Two independent blockers, disclosed verbatim:

1. **DEVICE_SSH_DARK** (R228 probe channel unavailable)
2. **EA DATA PATH ABSENT ON ORIGIN** (no bridge artifacts have ever reached GitHub)

---

## RA0.1 Inbound-plane probe evidence (sandbox-side, 2026-12-29)

| probe | result |
|---|---|
| SSH yamabiko.proxy.rlwy.net:57900 TCP connect | OPEN at edge, 0.04-0.11 s |
| SSH banner read (x9 probes 14:26:55Z-14:40:12Z, paramiko + raw socket) | `b''` (immediate EOF) every time; paramiko: `Error reading SSH protocol banner [Errno 104] Connection reset by peer` |
| VNC turntable.proxy.rlwy.net:28066 | TCP open at edge, banner `b''` (live x11vnc always sends `RFB ...` immediately) |
| noVNC :6080 | connect timeout |
| device egress (git push) | **ALIVE** — pusher commits landing every ~5 min (latest at probe time `deb3c8b` 2026-12-29T14:25:36Z) |

Interpretation (disclosed as inference, not fact): the container is up and egressing, but **sshd and x11vnc are not serving inside the container** — consistent with the carried R227 defect class ("repeated VM restarts with slim+x11vnc FATAL + metatrader exit69 + envstart respawn spam"). Last known-good SSH into this endpoint = **v60 A.5 probe 2026-12-29T12:47:42Z** (committed affd1e0). Somewhere in (12:47Z, 14:27Z] the inbound planes went dark while the v14 forward service (fresh heartbeats, cycles=182) kept running. A recovery watcher is running sandbox-side at 120 s cadence (scripts/v62_ssh_watch.py, log v62_ssh_probe.log).

**Classification: DEVICE_SSH_DARK — all device-side exec steps of RA0-RA3/RB2/RD drills are PENDING_DEVICE and are NOT claimed as done. No guessing (R87/R94); no synthetic substitutes for device probes (R51/R52).**

## RA0.2 What CAN be verified origin-side (git truth, no exec)

- `data/forward/forward_service_heartbeat.json` fresh (2026-12-29T14:25:28Z): cycles=182, collector_rc=0, executor_rc=0, degraded=false, mode "PAPER (research, V8) — no order code".
- `data/forward/manifest.json` (803 stores): prefixes **bnc_=365, yah_=437** — **zero broker/ MT5 stores, zero `mt5_` keys**. If the EA->ZMQ->bridge file-IPC path were producing broker M1 bars anywhere the collector manifest sees, kind "broker_m1" entries would appear. They do not.
- `data/forward/mt5_bridge_status.json` — **ABSENT from origin in every commit** (git log over the path is empty). The bridge has never written its status file to the repo tree.
- EA-attach device truth at 12:47Z (v60 A.1, committed): ss 15557/15558 NOT LISTENING; Experts log no EA load events; root cause bridge.tpl `expertmode=0` + expert block missing `flags=`/`window_num=` (chart loads, EA never activates). Repair was armed for AA4.
- v62 carry claims "EA ATS_Bridge ATTACHED + Algo green (owner VNC proof 2026-12-29); pyzmq 27.1.0 installed" — **UNVERIFIABLE this cycle (SSH dark)**; neither claim is counted as verified; the next device probe re-checks Experts log "initialized" + 15557/15558 LISTEN + python3 -c "import zmq; print(zmq.__version__)" verbatim.

**RA0 verdict: UNVERIFIED (DEVICE_SSH_DARK + EA data path absent on origin). 15557/15558 LISTEN, Experts "initialized", EA badge check = PENDING_DEVICE.**

## RA1 — M1 bar age < 120 s + round-trip probe

- M1 bar age: requires in-device `ss`/journal read — **PENDING_DEVICE**. No origin artifact carries broker M1 timestamps (no broker stores exist), so bar age is UNVERIFIABLE, not merely stale.
- Round-trip probe (signal -> journal -> shadow): **PENDING_DEVICE** (needs an executor-cycle observation on device). Sandbox will NOT simulate a "pass" — R51/R52: a synthetic round-trip would be fabrication.
- Compensating origin-side verification actually performed this cycle (documented, not substituted): journal-chain + counters-monotonic + reconcile checks in RA2 (they verify the RECORDS, not the live socket path).

**RA1 verdict: PENDING_DEVICE — WAITING_FOR_EA unchanged.**

## Impact on downstream missions (binding for this cycle)

- RC0 accrual resume: **0 new forward trades measured on 2026-12-29 (FX open)**; last closed forward trade 2026-12-28T20:15:00Z XAUUSD; per R228 no accrual claim is made; disclosed as WAITING_FOR_EA + EXECUTOR_REFRESH_UNVERIFIED (see RC0 doc for the verbatim executor-silence evidence: cells_v14.jsonl last device write 11:22:27Z, before the current service instance started ~11:27Z).
- RD demo pre-stage: V9 lock + rc=7 re-proofs remain valid sandbox-side; NO device-side orders path check possible; demo remains LOCKED regardless (owner word absent).
- RB2 restart drill: PENDING_DEVICE (drill needs exec); RB1 durable bundle committed repo-side for the next device cycle to apply.
