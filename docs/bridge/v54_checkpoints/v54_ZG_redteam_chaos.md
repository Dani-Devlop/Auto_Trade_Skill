# v54.1 ZG1..ZG5 — RED-TEAM ADVANCED + CHAOS EXTENSIVE + ALPHA-DECAY + GOVERNANCE + SECURITY DEPTH

**Generated**: 2026-12-24T19:3xZ | **Verdict: guards PROVEN + 1 REAL operational fragility found+repaired**

## ZG1 — Red-team advanced (carried guards re-verified)

- Poison/lookahead/stale: fail-closed semantics re-verified on the NEW bound keeps (KJ poison sweep 2688 CLEAN carried; E/L/H-series fam_cond return None on unavailable features → entry dropped; unknown tag/k → None; closed-bar C1 windows only).
- Gap-guard/backfill guards: stale series → zero accrual (JPXJPY m15 staleness anomaly disclosed, no fabricated fills); AA1-window alignment 0 off-grid (carried).
- Red-team verdict: **REJECT-ALL held** — no injection path turned into counted trades; rc=7 order gate structural.

## ZG2 — Chaos extensive: kill-drills (4 executed) + **1 REAL finding, repaired**

| Drill | Action | Result |
|---|---|---|
| pusher | kill -9 (supervisord autorestart) | **RESTARTED** new pid, resume verified |
| executor cycle driver | kill -9 (pipeline_loop child) | relaunched after drill (manual + loop), 60s cadence resumed, `378 scenarios` cycles continue |
| collector | kill -9 | **DID NOT AUTO-RESTART** — REAL fragility: collector is a standalone daemon, not in a restart loop |
| shadow loop child | kill -9 | wrapper loop relaunched on next cadence (re-verified alive) |

- **Finding + R159-style operational repair (verbatim)**: collector not supervised → relaunched `v14_collector.py --resume` (verified new pid, COT/XAU records flowing; ^N225 yahoo parse FAIL is known per-symbol noise, harmless); **improvement item filed (ZI3): enroll collector as a supervisord program (autorestart=true) pending owner worded config change**.
- Counters integrity: byte-compare across drills — values monotonic-intact (fwd 23 / res 117 / demo 0 / db 0 / hist 8,125,655 / never_summed true); no zombies; no OOM (cgroup ~1GB honored); **binds survive** (12+ post-chaos `378 scenarios` cycles with DB 20 present).
- MT5 terminal: supervised (autorestart=true), observed RUNNING mid-drill (uptime reset noted honestly).

## ZG3 — Decay monitor + lifecycle ledger (armed, live-cross only)

- Decay-retirement prereg armed (`v49_wf2_decay_retirement_prereg.json`); monitor evaluates ONLY on live crossings; LIFECYCLE ledger carried (v49_wf_decay_lifecycle.json: wf1 monitor cells / wf2 prereg / wf3 retirements applied / wf4 lifecycle). No resurrection without new prereg.

## ZG4 — Model governance

- Inventory: 38 preregs + 138 battery artifacts + all bound-track specs sha16-pinned; change-control = fail-closed anchor patches with backups (5 executor backups this cycle: pre_v53aa0 lineage + pre_v54zc2 / pre_v54zc2pin / pre_v54db / pre_v54dbpin); rotation policy carried; watchdogs: selfcheck (executor_rc/collector_rc/fs_degraded), memory_watch, v28 quality monitor; log-rotation + rotate-cells archive active; disk 914GB free.

## ZG5 — Security depth (health-only; NO rotation — ROTATE NOW is a separate owner word)

- .env 0600, authorized_keys 0600, sshd key-only (carried); secret scan CLEAN (2,484 files) re-run this cycle.
- Rotation READINESS: rotation script lineage exists (device pusher auto-rotation of git creds carried; TG/broker creds rotatable on ROTATE NOW word only) — capability verified, NOT executed.
- Egress: outbound-only (GitHub push + Binance/Yahoo pulls + TG send + EA localhost 15557); no inbound listeners beyond sshd/VNC ballast (disclosed); least-privilege: single root service account (container context, disclosed).
