# v28.1 C1 — DEVICE REFRESH + TRACK E ACTIVATION + PRE-REG INTEGRITY FIX (2026-12-16)

## C1 Device refresh (owner word: AUTHORIZE DEVICE REFRESH)

- Procedure: codeload tarball refresh + bounded pipeline restart. supervisord / wine / MT5
  instances / resub loop NOT stopped (R2 honored). boot_restore.sh re-run after swap.
- Tarball: 21,597,064 bytes, sha256 `b913bad400793b5cb3db552e98bb60d03e9229b955dcb640a66c01220b289440`,
  source `https://codeload.github.com/Dani-Devlop/Auto_Trade_Skill/tar.gz/refs/heads/main`
  (initial URL used a malformed ref form and 404'd — fixed, disclosed).
- Pre-swap verification (10 checks, all OK): TRACK_E_IDS in executor, track_e counter ns,
  A/B/E/C=3/14/5/18 selection, v27_selfcheck.py, v26_tg_daily.py, forward_execution.py,
  pipeline_loop.sh, preregistration_2H_v13.md, v27_checkpoints present.
- Executor log verbatim: pre-refresh `35 scenarios (A 3 / B 14 / C 18)` ->
  post-refresh `40 scenarios (A 3 / B 14 / E 5 / C 18)` at 2026-12-16T21:29:11Z.
  `signal 15 -> graceful stop after current cycle` observed on old executor (clean handover).
- V8 guard intact: `forward_demo_trades locked at 0 (pass-set=0, no CONNECT MT5 word)`.
- Refreshed tree preserved at `/root/ats_prev_v27`.

## Pre-reg integrity finding (A3-class, surfaced VERBATIM — no silent fix)

trackE_v27.md (commit 9646180, 2026-12-16T20:50:08Z) registers Track E forward_start as
"first executor cycle after the next device tarball refresh; **nothing before that counts**".
The executor mechanics reused the GLOBAL v14 forward_start (2026-12-16T16:53:54Z
forward_start_epoch = 2026-12-12T16:53:54Z) for Track E trades. Result: the first ~2 cycles
counted `track_e_trades_forward=4` with entry timestamps in the 2026-12-12..12-16 window —
i.e., trades that PREDATE the Track E pre-registration commit. cells_v14.jsonl had ZERO
track_e rows at discovery (no append-only contamination); counters.json is recomputed from
the accepted set each run by design (snapshot, not append-only).

## Bounded fix (counting integrity ONLY — no pre-reg edit (R10), no strategy change (R15))

- Patch `TRACK_E_FORWARD_START_UTC = "2026-12-16T21:29:11Z"` (first executor cycle after
  refresh) + bound Track E trades to it; per-cell rows gain `track_e_forward_start_utc` and
  `trades_forward_since_refresh`; counters note gains the fix disclosure verbatim.
- Rules/params/costs/exits UNCHANGED. Counters self-correct on restart (recompute semantics).
- Applied identically to device `/root/ats` and repo; pipeline restarted bounded
  (loop + children only; one pkill self-match killed the auditor's own SSH shell — disclosed;
  device processes unaffected beyond the intended children).
- Track E forward counters now accrue ONLY from 2026-12-16T21:29:11Z onward, per the
  registered terms. The ~4 pre-reg-window trades are excluded and reported here verbatim.

## Post-refresh SSH outage (R5)

At 2026-12-16T21:36Z the device SSH endpoint stopped returning banners (TCP accept ->
instant close, no banner; 6+ consecutive failures). R5 advisory sent to owner
(Telegram message_id 1292) with last-known state + one-liner `sh /root/boot_restore.sh`.
Pipeline runs ON DEVICE independent of auditor SSH; state on persistent /root/forward_state.
C7 fetch + C6 device-side checks deferred until recovery; retry loop continued all cycle
(never recovered as of cycle close ~22:45Z).

**Timeline correlation (disclosed for honesty, causation NOT established)**: the outage
began ~1 minute after the auditor's bounded relaunch (boot_restore 21:35:31Z, which
restarted wine instances — MT5 load causes a memory spike; accept-then-instant-close fits
a fork-failure/OOM-pressure signature). Alternative causes (Railway proxy layer, sshd
MaxStartups churn from frequent short auditor connections) cannot be ruled out without
device access. The device selfcheck daemon (independent) monitors sshd and will alert on
its own schedule; owner has the one-liner. No redeploy requested (R2).

Status: C1 COMPLETE (with disclosed integrity fix + open SSH outage). PASS SET=0. No orders.
