# v45.1 GB5 — DOSSIER PREBUILD (all plausible candidates) — checkpoint

Owner word (verbatim, message 2026-12-19): "DEMO READINESS" (GB5 serves the
instant-delivery requirement on confirm).
Status: DELIVERED — 6 prebuild dossiers committed; generation is deterministic
(`scripts/v45_dossier_build.py`, re-runnable; auto-fill happens at fire time).

## Delivered

`docs/bridge/v45_checkpoints/GB5_dossiers/`:
- `DOSSIER_track_h34_v45.md` — H34 (TRACKH34-001-REGDIV-XAGUSD; closest confirm
  window ~2026-12-30; v44 prebuilt bundle referenced).
- `DOSSIER_track_t_v45.md` — T (5 cells, verbatim hist-OOS table from the
  executor cell constants).
- `DOSSIER_track_t2_v45.md` — T2 (7 cells, verbatim hist-OOS table).
- `DOSSIER_track_e_v45.md` — E (5 cells).
- `DOSSIER_track_k_v45.md` — K (2 cells).
- `DOSSIER_track_f_v45.md` — F (5 cells).

Each dossier carries:
- STATUS PREBUILD — NOT A PASS. PASS SET=0 (verbatim header).
- Identity + prereg refs (file paths + prereg SHA16s where pinned).
- Gate bundle VERBATIM: P1 SPRT (P0 .50/P1 .55/alpha .025/beta .20, bounds
  +3.4657/-1.5844, min-n 30, DD-breach=REJECT), DD<=15% rung, PF>1.2, ruin<1%
  real tail, v37 AC4 stress injections, FULL B6 bar, n>=30/cell.
- Current forward status from the committed counters.json snapshot ONLY
  (as-of 2026-12-18T10:29:30Z device report; fields absent — T/T2 unbound —
  are labeled NOT_IN_SNAPSHOT, never guessed).
- Confirm path (auto-fire hourly -> dossier auto-fill -> PROPOSE; R50 fires
  only on live cross; R25 proposal only) and the pre-declared retirement
  trigger (v39.1 P1 DD-breach=reject -> state-side retirements.json switch,
  counters frozen).
- Sizing + portfolio refs (GB2 rungs, GB4 heat/ruin).

## On confirm (instant delivery, as authorized)

The moment any counted cell crosses its pre-declared CONFIRM bundle live:
1. v38 auto-fire writes dossiers_autofire/ + v38_autofire_latest.json.
2. v44 gate-actions (R50) fires the pre-staged CONFIRM action: full live
   dossier + Telegram PROPOSE.
3. GB5 prebuild provides the stable skeleton so the live fill is a data
   substitution, not a rewrite — delivery is instant and invention-free.

## Honesty boundaries

- All forward metrics are as-of-snapshot or placeholders; nothing invented.
- No promotion anywhere (R25); no orders (R1); registry table untouched until
  a promotion event with owner words.
- T/T2 NOT_IN_SNAPSHOT status is disclosed verbatim in their dossiers.
