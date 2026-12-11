# PHASE 2H M-TRACK — MT5 SELF-INSTALL EVIDENCE STATUS (BLOCKED-M7)

> **DOCUMENT STATUS (2026-12-12): EVIDENCE-STATUS RECONSTRUCTION — NOT THE ORIGINAL VERBATIM LOG.**
> task.md 2H.M and data/preregistration/prereg_v13.json (mt5_route.verbatim_log)
> reference "docs/reports/phase2h_mt5_install.md" as the verbatim M-track log.
> That verbatim session log was **NEVER COMMITTED** and is **LOST** (the prior
> session ended mid-bookkeeping; its sandbox working files — installer logs,
> screenshots, tracer sources — were destroyed with the session). This file is
> the committed evidence-status record of the M-track outcome. The original
> verbatim content is **NOT reproduced anywhere** (never fabricated). Every
> statement below cites its surviving committed source; where the only
> surviving source is the prior session's own task.md summary, that downgrade
> is stated explicitly.

## 1. Committed verdict (of record)

| field | value | source |
| --- | --- | --- |
| mt5_route.status | **BLOCKED-M7** | data/preregistration/prereg_v13.json (commit b96eca3) |
| consequence | A/B/C continue on REPLAY-PAPER; forward counters stay 0; >=10,000 forward demo trades start only after a real demo connection; NEVER faked | data/preregistration/prereg_v13.json (commit b96eca3) |
| owner request | Windows VPS per M7 | task.md 2H.M / d757a9f commit message |

## 2. Route outcomes as recorded by the prior session (surviving source: task.md 2H.M — SECONDARY evidence, primary session logs LOST)

| # | route | recorded outcome | primary artifact |
| --- | --- | --- | --- |
| 1 | Kron4ek Wine 11.23 classic | seccomp SIGSYS on i386-unix preloader; root-caused as sandbox filter killing non-x86_64 syscall ARCH | **LOST** (tracer sources + stderr logs never committed) |
| 2 | Wine 11.23 wow64 | prefix boots; MT5 installer anti-debug false positive "A debugger has been found" | **LOST** (installer log/screenshots never committed) |
| 3 | Wine 10.20 wow64 | same anti-debug abort | **LOST** |
| 4 | Wine 10.20-staging | installer UI RAN, then died mid-download | **LOST** |
| 5 | Wine 9.22-staging | reached ~80% download, second-stage dialog, abort on OK | **LOST** |
| 6 | Xvfb :99 user-space | OK (user-space display server ran) | **LOST** (process log never committed) |
| 7 | xdotool user-space | OK (input automation ran) | **LOST** |
| 8 | WebInstall payload protocol | "partially reverse-engineered (fake-png ZIP staging; metatester64.exe piece 24,151,560 B)"; terminal payload unreachable before protector kill | **LOST** (the byte count survives only as this task.md note — treat as UNVERIFIABLE-SECONDARY) |

Net result (committed, cross-confirmed by three commit messages b96eca3 /
b02bb3a / d757a9f): **NO terminal64.exe, NO login, NO bridge EA (nothing to
attach), NO cost_model_broker.json** — broker costs remain v10 ASSUMED-TYPICAL.

## 3. Claim downgrades (honesty audit, 2026-12-12)

1. **"committed ptrace tracers scripts/syseetrace.c + scripts/wineguard.c"**
   (task.md 2H.M; b96eca3 commit message): the tracer source files are
   **ABSENT from the committed tree and from all git history** (verified
   2026-12-12 via `git log --all` on both paths). The claim is DOWNGRADED to
   **UNAVAILABLE-LOST**: the seccomp arch-kill root cause stands only as the
   prior session's summary statement; its primary in-repo evidence does not
   exist. No tracer source has been re-created or fabricated.
2. **"screenshots captured"** (task.md 2H.M): screenshot files were never
   committed — **UNAVAILABLE-LOST**.
3. **"verbatim log"** (task.md 2H.M; prereg_v13.json mt5_route.verbatim_log):
   the referenced verbatim file never existed in the repo; this document now
   occupies the path as an explicitly-labeled **reconstruction**, so the
   reference resolves to honest content. The JSON `mt5_route` block itself
   (status + consequence) is byte-stable committed evidence and needs no
   correction.

## 4. Surviving committed evidence (complete list)

- `data/preregistration/prereg_v13.json` — mt5_route.status=BLOCKED-M7 + consequence (b96eca3)
- `data/preregistration/trackb_registry.json` — forward_demo_trades=0, live gate (b96eca3)
- `task.md` — 2H.M route summary, 2H.R0 recovery + pings, 2H.X errata (d757a9f + this repair)
- commit messages b96eca3 / b02bb3a / d757a9f (public, immutable)
- `inbox/tg_delivery_log_2H.txt` — SS2 final report delivery (id 1249)
- `data/battery/v13_replay_paper_report.json` — the committed M7-mode consequence: REPLAY-PAPER execution, forward_demo_trades=0, label_rules

## 5. Standing consequences (unchanged by this document)

- Tracks A/B/C run in **REPLAY-PAPER mode** (v13 2H.F batch 1 complete: Track A
  reproduces the v11 artifact exactly, semantics_match=true; 18,626
  replay-paper trades never counted as forward).
- **forward_demo_trades = 0** until a real demo connection exists.
- **cost_model_broker.json does not exist**; all cost legs keep the committed
  v10 ASSUMED-TYPICAL model with the 2x-cost sensitivity leg.
- Owner path to unblock the M-track: supply a **Windows VPS** (per M7) — the
  MT5 demo credentials in .env stay unused, never committed, rotated at the
  end of the campaign per the rotation advice.
- NOTHING was faked: no connection, no metric, no forward trade.
