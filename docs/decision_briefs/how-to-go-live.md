# DECISION BRIEF 5/5 — HOW TO GO LIVE (owner: Dani-Devlop)

Question: what is the exact, minimum-risk path from "sandbox + honest zero" to live trading, and
which locks open at each step?

## Step 0 — Device (blocking everything)
- Device UNREACHABLE (VNC down, SSH blocked) since >=2026-12-18. Owner words: REBUILD NOW (when
  VNC restored) + boot_restore.sh. Sandbox-side is PRODUCTION-READY (dossiers 10/10, kill-switch
  MOCK-proven, rehearsal rc=0 PASSED identical deterministic trace) — activation is blocked ONLY
  on device.

## Step 1 — CONNECT MT5 (demo orders; requires pass-set>0)
- Pass-set=0 today: demo activation stays LOCKED (R49) even with the word issued. The unlock
  order is: deploy -> executor cycles -> U2 binds -> accrual -> gates fire (R50 live-cross only).
- Demo pipeline is proven E2E in-sandbox: SIGNAL -> RISK -> ORDER(mock) -> JOURNAL -> HALT +
  flatten -> RECONCILE; rc=7 refusal re-proven (ATS_ALLOW_REAL_ORDERS=1 -> exit 7).

## Step 2 — Demo soak (R52)
- Shadow-demo sustained: >=24h OR >=50 signals, on-device, before production proof is claimed.
- Kill-switch proven at DD>=15% (MOCK trace: fired at 18.9561%, flattened, blocked re-entry).
- Scrubbed daily TG (v26_tg_daily canonical) reports per-track accrual, counters, ETA.

## Step 3 — Fire-drill readiness (R53)
- 8-doc live-readiness LOCKED: runbooks RB1-RB7 + GB8, reconcile, incident paths. Fire-drill must
  pass ON DEVICE before any live word is executed.

## Step 4 — TINY-SIZE-ACK
- Owner acknowledges tiny-size semantics (min-lot rounding, notional caps) before the first live
  rung. No live order exists without this acknowledgment in the record.

## Step 5 — CONNECT LIVE (then AUTONOMOUS LIVE)
- Requires: paper campaign PASS (pass-set>0 — NOT met today, pass-set=0), demo soak evidence,
  fire-drill pass, and the explicit word. AUTONOMOUS LIVE additionally removes per-order
  confirmation but NOT any gate: kill-switch, DD halt, pause-3-loss, max/day caps, R50 live-cross
  gating all stay armed.
- ROTATE NOW is available at ANY point and rotates every credential; recommended after any device
  outage (device has been silent >48h — consider rotating before reconnecting).

## What can NEVER happen (hard rails, enforced in code)
- Live order without pass-set>0 + owner words (R1/R11/R49).
- Promotion without the full ladder (R25) or with a moved bar (R10).
- Historical replays summed with forward counters.
- Pre-applied gate verdicts (R50: fire only on live cross).
- Any secret printed, committed, or sent (scrubbed TG only).

## Trace
docs/live_readiness/* (8-doc LOCKED), docs/dossiers/README.md (activation chain), tests/test_v36k_rehearsal.py,
scripts/v45_kill_switch.py, inbox/state.json, 3K IA0-IA4 checkpoints.
