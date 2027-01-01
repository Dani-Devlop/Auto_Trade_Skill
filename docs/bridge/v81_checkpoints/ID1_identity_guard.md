# v81 ID1 — R300 IDENTITY-GUARD (PERMANENT FAIL-CLOSED ROOT-CAUSE FIX)

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission ID1
- Executed (UTC): 2027-01-01 ~15:40Z; pushed as `73459904` (rebased over device commit `a69b94ba`)

## Root cause (verbatim, two independent contributors)

1. **Sandbox side (primary):** fresh sandbox clones inherited container-default global git identity `Z User <z@container>` — 16 commits authored/committed as foreign (owner API report + local inventory). Sandbox global config NOW pinned to TRUE; R300 guard makes this fail-closed so it can never recur.
2. **Device side:** device pushes were already TRUE (hardcoded `GIT_NAME`/`GIT_EMAIL` constants + `-c` at commit), but the push PATH was broken differently (empty credential store + revoked old token) — repaired in ID0, disclosed.

## What shipped (commit `73459904`)

1. `scripts/ats_identity_guard.py` — fail-closed guard:
   - `--verify`: strict; exit 1 on unset/mismatch (never commit foreign).
   - `--fix`: repair repo-locally to TRUE then re-verify; abort on failure.
   - `--show`: print effective identity.
   - Foreign blocklist verbatim: `Z User <z@container>`, typo-id lookalike `214831979+...`, `Dani <daniel841384@gmail.com>`, `GitHub <noreply@github.com>`.
   - TRUE constants = API-verified owner identity (`GET /user` id 214831379, IA0).
2. `scripts/clone_bootstrap.sh` — session-start bootstrap: sets + verifies TRUE identity in every fresh clone (root-cause eradication for the sandbox pattern).
3. `scripts/v14_pusher.py` — `main()` invokes `ensure_identity(fix=True)` BEFORE the commit loop; on failure logs `R300 identity-guard FATAL` and exits 7 (never commits as container default). Existing explicit `-c user.name/email` TRUE at commit retained.
4. `tests/test_v81_identity_guard.py` — 9 regression pins:
   - guard REJECTS Z-User container default (strict);
   - guard REJECTS typo-id 214831979 lookalike (strict);
   - guard FIXES unset identity to TRUE; FIXES foreign identity to TRUE;
   - bootstrap sets TRUE in a fresh clone;
   - pusher invokes guard before commit loop (static pin + exit-7 fail-closed);
   - foreign blocklist verbatim; TRUE constants match owner id.
   Suite result: **14 passed** (9 guard + 5 README-banner pin) in 0.47s.

## Device deployment

- Old pusher (PID 413, pre-guard code) killed; `git fetch` + `reset --hard` to `73459904`.
- `python3 scripts/ats_identity_guard.py --verify` on device: `identity OK: Dani-Devlop <214831379+...>`.
- Pusher relaunched (PID 1701): log `R300 identity-guard: identity OK: Dani-Devlop <...>`; `PUSH-GATE FRESH: origin==device 73459904`.
- Post-rewrite device-era commits API-verified TRUE server-side: `a69b94ba`, `73459904` (author.login + committer.login = Dani-Devlop).

## Commit-path coverage (R300)

- Device pusher: guard + explicit `-c` constants. DONE.
- Fresh clones (sandbox sessions + any operator): `scripts/clone_bootstrap.sh`. DONE.
- Sandbox global git config: pinned to TRUE this phase. DONE.
- This session's own workspace: repo-local identity set before ANY commit. DONE (all v81 checkpoint commits authored TRUE).
