# PHASE 2M — V0 RECON + CLIENT VALIDATION + FORWARD RESUME (2026-12-16)

Owner directive: v22 (BRIDGE RE-ESTABLISH VIA PUBLIC ZMQ + FORWARD CONTINUATION; no rebuild).
All evidence verbatim; no fabricated connection/chart/EA/metric.

## 1. Network recon (sandbox -> Railway), verbatim

Probe 1 (2026-12-16T09:15:50Z, scripts/phase2m_probe.py):
- 53142 TCP OPEN but recv(banner) returned 0 bytes after close -> Railway proxy front, NO sshd behind (live sshd sends SSH-2.0 banner; v20 evidence).
- 15555/15556/15557/15558 TCP OPEN ~40ms -> proxy fronts only; no conclusion about EA.

Probe 2 (2026-12-16T09:16:33Z, scripts/phase2m_zmtp_probe.py — 64-byte ZMTP 3.1 greeting sent):
- port 15555: ConnectionResetError: [Errno 104] Connection reset by peer
- port 15556: ConnectionResetError: [Errno 104] Connection reset by peer
- port 15557: ConnectionResetError: [Errno 104] Connection reset by peer
- port 15558: ConnectionResetError: [Errno 104] Connection reset by peer

CONCLUSION: no ZMTP peer behind public 15557; EA not attached; sshd dead.
Bridge = DOWN -> V1 human-paste commands required (evidence-driven, matches directive premise).

## 2. B4 instrument validated BEFORE live use (R8 bounded attempts)

Instrument: scripts/bridge/zmtp_ro_client.py (pure-stdlib ZMTP 3.1 NULL REQ; actions ACCOUNT,
BALANCE, LISTSYMBOLS, SYMBOLINFO ONLY — TRADE never sendable from this client).
Validated against a REAL libzmq 4.3.5 REP (pyzmq mock of the v20-extracted protocol,
scripts/phase2m_mock_rep.py) on 2026-12-16: handshake OK (peer props Socket-Type=REP),
all 4 actions round-tripped, JSON parsed, assertions PASS. This closes the v21 gap where
B4 was UNTESTED (commit 2638b0e).

Protocol notes (from v20 extraction, verbatim sources):
- ejtraderMT v3.04 has NO "RATES" action (dispatch: CONFIG/ACCOUNT/SYMBOLINFO/LISTSYMBOLS/
  LISTSYMBOLSDETAILS/BALANCE/HISTORY/TRADE/POSITIONS/ORDERS/CALENDAR). B4 uses the archived
  safe set; the v22 "RATES(EURUSD,H1)" item is satisfied by SYMBOLINFO(EURUSD) quote fields
  instead. HISTORY params live in non-archived includes -> NOT guessed, NOT sent.
- Replies return on the SAME REP socket (InformClientSocket(sysSocket, ...) in archived source).
- leverage/hedging NOT exposed by v3.04 ACCOUNT reply; hedging was server-confirmed in v20
  journal ("hedging mode"); leverage stays GUI-only (honest limitation).

## 3. Forward pipeline RESUMED in sandbox (V5) — execution host remains the sandbox (v21 migration, commit e8d5378)

- 09:20Z: forward_execution.py --cycle-seconds 60 started (pid 1388) — internally runs
  v14_collector.py --once --resume + v14_executor.py --once; V8 rc=7 guard intact
  (BANNED_ENV refusal verified in source; pass-set=0; no order code).
- 09:22Z: v14_pusher.py --every 300 --resume started (pid 1426).
- Cycle-1: collector_rc=0 executor_rc=0; "v14 executor: 35 scenarios (A 3 / B 14 / C 18),
  forward_start=2026-12-12T16:53:54Z, warmup=600".
- Pause-gap backfill (~9.1h gap since last heartbeat 2026-12-16T00:09:05Z) logged VERBATIM
  in data/forward/backfill_log.jsonl, e.g.:
  {"from_ts": 1797379200, "kind": "pause_gap_backfill", "rows": 38, "still_forward": true, "symbol": "XAUUSD", "tf": "m15", "to_ts": 1797412251, ...}
- Counters (09:23:13Z): forward_paper_trades=0, forward_demo_trades=0, research_trades=50
  (was 34 at v21 close; delta is Track-C RESEARCH-ONLY accrual from new forward bars incl.
  the logged backfill; research never counts toward promotion; historical 8,125,655 NEVER summed).
- Pusher commit 4a9bb6d pushed ok=True; author=committer=Dani-Devlop
  <214831379+Dani-Devlop@users.noreply.github.com> (v21 identity typo 214831979 FIXED this
  session in repo-local git config — R4 disclosure).
- Raw bars csv.gz remain gitignored/local (V1); the e8d5378 migration snapshot was ONE-TIME
  and is not repeated; manifest+sha (whitelisted) carry store provenance.
- Repo-root .env created for pusher §2 reports (TELEGRAM_BOT_TOKEN/TELEGRAM_OWNER_CHAT_ID only;
  chmod 600; gitignored). Sandbox creds files chmod 600 (were 755).

## 4. AD-017 (R9)

Broker bars remain calibration/evidence ONLY. data/forward/bars/ = exchange feeds (Binance/Yahoo)
under the ACTIVE pre-registrations (prereg_v13/prereg_v14). Any broker-sourced series stays out of
candidate stores until prereg_v22_broker_source.md is committed AFTER a B4 PASS (V4), and even
then only into its OWN namespace data/forward/broker/ (executor globs bars/+context/ only).
