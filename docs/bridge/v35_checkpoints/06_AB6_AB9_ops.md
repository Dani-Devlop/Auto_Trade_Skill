# v35.1 (2Z.1) — AB6/AB7/AB8/AB9 OPS CYCLE-1 (results)

- generated_utc: 2026-12-17T21:25Z (device clock ref: counters generated_utc 2026-12-17T21:13:40Z).
- Bounded fetch: tar of /root/forward_state/data/forward whitelist subset, sha256
  1bf61dac4a2267bc25c64672e7b58d70a39053a7ff87f219e0850a1745e6a063 (verified after sftp get),
  flat-extracted to /tmp/v35fetch; whitelist files written into repo data/forward/.

## AB6 — accrual continue + integrity

- Device health: pipeline_loop supervisor + collector + executor + alerts + selfcheck + z8loop
  + tg_daily children alive (executor cycle rc0; process ages consistent with the v34.1
  deploy relaunch ~20:19Z — no unexplained restart since). Executor log verbatim:
  "50 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / C 18), forward_start=2026-12-12T16:53:54Z,
  warmup=600, f_bound=2026-12-17T09:32:37Z, g_bound=2026-12-17T13:13:52Z,
  k_bound=2026-12-17T20:15:24Z, h34_bound=2026-12-17T20:15:24Z".
- Forward n (counted, per cell): A 11 (all 017853), B 34 (022206 6, 022208 16, 022223 8,
  026133 3, 026179 1), E 5 (all 024378), F 2 (research, 003/005 1+1), G 0, K 0, H34 0.
  C research 51 (NEVER counts). demo 0. Historical 8,125,655 CONSTANT (never summed).
- Forward bars per track (accrual evidence): A 457, E 980, F 5910, G 818, K 820, H34 408.
- INTEGRITY v35 (scripts/v35_integrity.py): **26/26 PASS** — never-summed flag, historical
  constant, demo 0, monotonic vs v34.1 last-knowns (fwd/res/E/F/G/K/H34), no double-count
  (cell sums == totals for E/F/G/K/H34), binds F/G/K/H34 verbatim, executor literals,
  accrual bars > 0 for every counted cell, backfill active (pause_gap_backfill rows,
  last 2026-12-17T21:13:45Z, still_forward true), counters fresh, C never-counts.
  NEW checks vs v32_o3: track-membership AUTHORITY (scenarios_meta.track_e ==
  track_e_cells_forward keys == executor literals) — the check that catches the E-set
  correction class of error (see 01_AB1).
- Regenerated: H1/H2 monitor (32 counted cells ALL VARIANCE n<30; C 019296 research
  EARLY-FAIL — never counts; H2 MC informational never summed), P1 SPRT status,
  Z7 n30-readiness (0 ready cells), dashboard (docs/dashboard/index.html, 18.6KB).

## AB7 — sequential monitor (daily)

- P1 SPRT (prereg p1_sequential_v32.md): alpha .025/leg, bounds ln_A +3.466 / ln_B -1.584,
  min-n 30, DD-breach = REJECT. ALL counted tracks: **HOLD** (no CONFIRM, no REJECT).
- Closest to WR-confirm: V10-024378 (E) n=5 dist 2.989 ; TRACKF-005-PEF-USDJPY n=1 dist 3.37 ;
  V10-026133 (B) n=3 dist 3.38. No cell at min-n yet; no DD breach anywhere.
- Track B accrued 19 -> 34 in the inter-session window (m15 cells 022208/022206/022223) —
  per-cell n still < 30 (max 16), all VARIANCE (R24: no verdicts below the floor).

## AB8 — n>=30 auto-fire

- Z7 readiness automation deployed device-side (v34_alerts A6 N30-READY + v34_z7 pack);
  0 cells crossed n>=30 => 0 fires this cycle. When a cell crosses: bounded npz fetch
  whitelist extension -> ruin MC (REAL tail) + D6 stress + C3 PBO pack auto-assembled;
  verdict still needs FULL bar + R25 owner words. AB3 VaR/CVaR now wired as Z7-pack input.

## AB9 — dossier pipeline

- 0 CONFIRM-CANDIDATE => 0 dossiers built this cycle (correct: nothing to promote).
- Pipeline ready-state: Z7 threshold pack + AB1 walk-forward robustness (10 robust cells)
  + AB3 tails + AB4 regimes + AB5 allocation = dossier evidence set; dossier template
  precedent docs/dossiers/V10-024378_dossier.md. PROPOSE promotion only via owner CONNECT MT5.

## Lessons (verbatim)

- LESSON: v32_h1_h2_monitor track_of fell through for TRACKG-*/TRACKK-*/TRACKH34-* cells
  (no V10- prefix -> track_b fallback mislabel); fixed to read counters track_g/k/h34 cell
  dicts + added their binds. P1 status generated_utc was hardcoded 13:05:00Z — patched to
  the regen stamp. Both auditor-side scripts; device code untouched (R16).
- NOTE (R5-adjacent, disclosed): pusher (v14_pusher.py) is NOT scheduled on this container
  (no supervisord program, no pipeline child); device->GitHub sync is auditor-fetch driven
  (v32+ pattern). No action without owner words.
