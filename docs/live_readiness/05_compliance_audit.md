# 05 — Compliance / audit trail (BUILD-ONLY)

## Immutable layers

1. **Git history (GitHub-as-transport, R51).** Every artifact, checkpoint,
   preregistration and code change is committed by the pusher or by the agent
   through the repo identity `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>`;
   history is never rewritten (pusher NEVER overwrites; force-push absent).
   A push IS an apply (GitHub-at-boot refresh in the v44 rebuild image).
2. **Preregistration SHAs.** Each track's constants are pinned at
   pre-registration; the SHAs (e.g. track T2 prereg sha16 7d31c8d9144bb1ea,
   v40 BA1 6f1a1100fe92c601) are recorded in the executor and asserted by
   tests (bisect-prereg + cells-verbatim tests).
3. **Hash-chained journals.** The shadow journal (R52) chains sha256 per line;
   `--verify-journal` recomputes the full chain; the tamper test proves a
   single-field mutation is detected. The gate-actions ledger
   (v44_gate_actions.jsonl) and postmortems are append-only JSONL.
4. **Counters discipline.** Counters are recomputed from the accepted trade
   set each run (never incremented across runs); historical 8,125,655 replays
   carry the explicit never_summed flag in counters.json; forward_demo_trades
   stays 0 until a real demo execution is owner-authorized (R1/R11/R53).

## Traceability contract (R44/R54)

Every number in a report, dossier or dashboard traces to a committed artifact
path; every owner word is quoted verbatim in the checkpoint that acts on it;
every untested component is labeled UNTESTED; every estimate is labeled
ESTIMATE with its computation.

## Secrets hygiene

Secrets live only in /root/.env (chmod 600, gitignored, never staged — the
pusher whitelist cannot stage it). The repo-wide secret scan (tests/test_secrets
+ periodic scan over 1,639+ files, v43 evidence) checks for token-shaped
strings; the reporter scrubs every outbound Telegram message (S8 patterns:
ghp_, bot tokens, AKIA, password/key=value shapes).

## Retention

- Counted evidence (cells, counters, journals, reports): retained forever,
  git history + state volume.
- Raw bars: device-local per v14 convention (manifests with sha256 committed
  so any store can be re-validated).
- Logs: 7-day rotation on device (pipeline logs), GB-level history via the
  §T reports + checkpoint docs.
