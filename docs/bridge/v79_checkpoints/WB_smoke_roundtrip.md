# v79.2 WB — SMOKE-TEST ROUND-TRIP (R291): GATED PENDING (market closed, verbatim)

Date: 2027-01-01 06:58:25Z.

## WB0 gate evidence (verbatim from device)

- 15558 PONG: PASS (compact JSON; version 9.10; orders_enabled=true; max_lots 0.01).
- Market open: FAIL — EURUSD M1 age = 25,165s (last bar 2026-12-31T23:59:00Z; FX holiday;
  reopen ~2027-01-03T22:00Z per WC3 holiday-aware ETA).
- Idempotency: not consumed by a gate-fail (marker unset; max 1 smoke per campaign-cycle).
- EXECUTOR VERDICT (verbatim): **"market closed, smoke pending"** — NO order attempted
  (R291 requires verbatim pending + retry at reopen; order attempts into a closed market
  are forbidden).

## WB1/WB2 disposition

- WB1 (one 0.01 EURUSD BUY -> immediate close): NOT EXECUTED — pending market open.
- WB2 verdict: **MARKET-CLOSED-PENDING** (retry at reopen ~2027-01-03T22:00Z).
- Executor STAGED on device: /root/ats/scripts/v79_smoke_exec.sh (gated, idempotent,
  self-contained; evidence -> /root/forward_state/v79_smoke_evidence.json; counter
  -> v79_smoke_state.json `smoke_tests`, SEPARATE namespace, never summed with
  fwd_demo/ladder — carried law).
- Implementation disclosure (verbatim honesty): the attached canonical-9.10-family EA
  exposes NO close verb (HandleOrder = open-only; committed sources confirm) and
  InpMaxOpen=1 blocks opposite-side hedging closes => "immediate CLOSE" is implemented
  as SERVER-SIDE TP fill (tp_pips=1, sl_pips=50 rails; close deal captured via
  POSITIONS poll + ACCOUNT equity; slippage/latency captured at both legs; P&L ~= 1 pip
  - spread, disclosed). If TP does not fill within the 10-min bounded poll, the verdict
  records OPEN_PROVEN_CLOSE_PENDING with rails armed (honest partial).
- Trigger path (R97-safe): single-command at reopen — `sh /root/ats/scripts/v79_smoke_exec.sh`
  (no scheduler; next owner prompt or agent cycle runs it).
