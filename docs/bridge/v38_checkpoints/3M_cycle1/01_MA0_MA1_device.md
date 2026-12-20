# PHASE 3M (v38) cycle-1 — MA0/MA1 DEVICE ACTIVATION STATUS

- generated_utc: 2026-12-20T10:53:40Z
- owner words this phase: DEPLOY REBUILD (owner dashboard) ; KEEP BAR ; CONTINUE ACCRUAL ; DEVICE SHADOW SUSTAINED ; MASSIVE MINING ; DEEP REGIME/MICROSTRUCTURE/PORTFOLIO/RISK RESEARCH ; PRODUCTION-READY VERIFICATION ; RUBRIC PUSH 80-85 ; FIRST-CONFIRM DELIVERY
- CHECKPOINT-PATH COLLISION DISCLOSED: `docs/bridge/v38_checkpoints/` already contains legacy PHASE 3J artifacts (01_AD1..99_phase_summary_3J_cycle1.md, committed 2026-12-18/19). They are NOT touched or overwritten. This cycle writes ONLY the `3M_cycle1/` subdirectory of that same path (owner-specified path honored, namespace-separated). Same collision pattern was previously disclosed at audit seq 75 (bare 3L name reuse).

## MA0 REBUILD DEPLOY

- Owner word DEPLOY REBUILD received in the PHASE 3M (v38) instruction (owner deploys `deploy/Dockerfile` via Railway dashboard, source: GitHub repo, KEEP /root volume).
- Device verification method (R51): pusher report through GitHub-as-transport only. Sandbox SSH egress is blocked; device access is NEVER faked.
- Verified state at cycle start:
  - last device data: 2026-12-18T10:42:25Z (`git(cells_v14.jsonl)` — same source as 3L IH1 refresh)
  - device silence at MA0 verify: **48.19 h** (3L IH1 measured 47.01 h at 2026-12-20T09:43:08Z)
  - no new pusher report / heartbeat / collector cycle on origin/main since 2026-12-18T10:42Z => **REBUILD NOT YET DEPLOYED-VERIFIED; owner-pending** (dashboard deploy is an owner-side action; nothing sandbox-side can complete it)
- `deploy/REBUILD_RUNBOOK_v44.md` + `deploy/rollback.md` remain committed and current at HEAD ad40526 (no deploy artifacts changed this cycle yet).

## MA1 DEVICE HEALTH POST-REBUILD

- Blocked by the same device darkness. Checklist carried verbatim for the post-rebuild verify (to be run the moment a fresh pusher report lands): supervised sshd/noVNC/pipeline units; GitHub-at-boot applies latest; 53 scenarios; Track V/X binds; gate-actions; shadow child; pusher; port 15557; broker M1; MT5 login; soak committed; bounded fix + report on any mismatch.
- Honest status: **MA1 = WAITING_FOR_DEVICE (owner-pending)** — no health claim is made; no evidence is fabricated.

## Carry-forward invariants (verified at cycle start)

- counters.json: historical_replays_total_all_phases = **8,125,655**; forward_demo_trades = **0**; forward_and_historical_never_summed = true; forward_start 2026-12-12T16:53:54Z — EXACT, untouched.
- HEAD at cycle start: ad40526 (3L_IH1-IH6 FINAL, 2026-12-20T09:47:39Z), local == origin/main.
- rubric 77.0 (canonical v321_rubric_2w); pytest 468/0 baseline; composition 206; pass-set = 0; no orders.

## Next

MA2-MA5 shadow child: device-gated (dark) — see 02_MA2_MA5_shadow.md.
