# v47.1 UH + UI — ENGINEERING QUALITY + SECURITY/OPS (UH1..UH6, UI1..UI6)

## UH1 TEST EXPANSION (R117) — 535 -> **609 passed / 0 failed** (sandbox, 2 standalone scripts
excluded per canonical scoping; target >=600 MET). New tests assert REAL behavior (no inflation):
- tests/test_v471_anomaly.py (10): A4.1 real-quote outlier fires / mock-label not alerted /
  below-threshold no-fire; A4.2 drift fire/no-fire; A4.3 spike/no-spike; A4.4 drought/no-drought;
  committed-artifact structure pins.
- tests/test_v471_order_hardening.py (12): idempotency replay/conflict; retry backoff transient
  paths + fatal never-retried + give-up + delay cap + fast path; partial fill complete/clamp/
  refuse; reject policy fatal/requote-budget/transient/unknown-drop.
- tests/test_v471_sizing.py (11): risk frac bounds (R10); lots bounds/floor/cap; heat cap
  refuse/release/boundary; vol-target clamps; DD-controller transitions + hysteresis + constants.
- tests/test_v471_trust_ladder.py (9): rung0 both legs + missing data; first-confirm; rung1/2/3
  full gate matrices incl. wrong-rung/word refusals; owner word sets exact.
- tests/test_v471_science.py (13): daily aggregation; align; corr (perfect + insufficient-days +
  finite-only); clusters; weights (inverse-vol, quarter-Kelly none-if-no-edge, MV); boot
  determinism + breach firing; unlock legs (all-pass / leg2 fail / leg3 untestable / leg1 fail);
  committed-artifact consistency (decision vs legs; weights sum; retired excluded).
- tests/test_v471_extra.py (11): reconcile NameError regression (subprocess + source pin);
  ladder names; multi-id idempotency; heat-cap boundary; DD full path; align zero-fill;
  singleton clusters; unlock leg1-fail.
- tests/test_v471_trackaj.py (7): AJ spec mechanical order; tags within frozen module; spec
  sha16 pin; survivors had ALL frozen gates; mining honesty flags; zero tag collision incl.
  v33 P/Q code-level dispatch; executor UNBOUND pin.

## UH2 DETERMINISM/PARITY — pins for every new module: AJ keep-rule delegates to the SAME
v471_families.fam_cond the miner ran (parity by construction + spec sha16 pin + survivor-gate
re-assert test); science lib functions are the canonical implementations tested directly;
boot seeded (default_rng(7) parity test); shuffle seed 1234 frozen in prereg+runner.

## UH3 PERF BENCHMARKS — collector: 60 wire rows / 1.52-1.75s per 12-symbol sweep (~34-39
bars/sec, device, real); shadow engine: 300s cadence, journal verify O(n) each cycle (1283
lines) — fresh log every cycle; mining: 1024 variants + shuffle/cost2x legs in 8s (sandbox);
test suite 236s for 609. Numbers trace to logs/artifacts.

## UH4 MEMORY/CPU BUDGETS (R116) — device children RSS bounded (cgroup ~1GB); load guard
warn>4 defer>8 observed WORKING (GUARD_DEFER tg_daily/z8loop at load1 30+; executor/collector/
shadow unaffected); no OOM (no oom_kill delta in logs); heavy compute strictly sandbox-side.

## UH5 EDGE-CASE COVERAGE — empty/None feature series => fail-closed drops (fam_cond None);
malformed journal lines skipped with counts; duplicate/conflicting outcomes refused; zero-var
corr => excluded; negative fills refused; overfill clamped. (Covered by the new test files.)

## UH6 REFACTOR SAFETY — no behavior change to live executor path: AJ machinery is INERT
(UNBOUND + no scenarios_meta patch + no restart); canonical suite 609/0 green; py_compile OK
device-side; parity pins green.

# SECURITY/OPS (UI1..UI6)

## UI1 SSH KEY AUTH (R115) — DONE with owner-gate on the final step
ed25519 keypair generated sandbox-side (chmod 600; secrets dir; never printed); pubkey
installed to /root/.ssh/authorized_keys (line count 1); key-ONLY login VERIFIED (KEY_AUTH_OK);
**password auth KEPT** — disabling it is owner-gated (lockout risk; the sandbox also holds the
password as DR fallback; R92 no-redeploy / R87 owner-credential words). Fingerprint recorded
(SHA256:qAhA9Bb8AM/Gfjcu8DjatQ53ygi/pl25GOAer2ruU+M).

## UI2 SECRET ROTATION — PENDING_OWNER (R87/R94)
Rotation of TG/GH tokens requires owner action (ROTATE NOW word; credentials are owner-held
via VNC). Manifest of what WOULD rotate: GH_TOKEN, TELEGRAM_BOT_TOKEN, MT5 demo password.
Nothing rotated without the word; .sshpw/.env perms 600 verified.

## UI3 LEAST PRIVILEGE — children run as root today (single-tenant Alpine container); the
real least-privilege step is a non-root service user + drop-perms supervisor change — logged
as PENDING (structural change mid-cycle risks the live pipeline; honest disclosure, not claimed).

## UI4 BACKUP — DONE: tarball 2,362,330 bytes / 143 files (excludes heavy bars + validation
stores) + sha256 manifest + ats git bundle (74.8MB) in /root/forward_state/mirror/; restore
path = untar to NEW root with refuse-overwrite-newer + dr_boot reseed (canary-proven v46).

## UI5 DR DRILL (R120) — DONE (canary): write->sha->mirror->wipe->restore->sha verify =>
DR_CANARY_VERIFIED (sha 96660a55748f9f016ae58d0233effc80f845e76067d5a9a898ead9c38b7f6a12);
production data untouched; budget seconds (vs allowed minutes); no Redeploy (R92).

## UI6 SECRET SCAN — RUN, FINDINGS DISCLOSED (honest nonzero)
- Sandbox tracked files (2,262): 42 hits — 40x MT5 demo LOGIN number (10013976002) in
  historical evidence artifacts (bridge notes/journal excerpts/SA2 transcripts/checkpoints),
  2x owner TG chat id (REDACTED_OWNER_CHAT_ID) in journal excerpts. 0 hits for GH token shape, TG bot
  token shape, MT5 password assignment.
- Device /root/ats: regex hits are FALSE POSITIVES (.env.example template line with EMPTY
  value; reporter.py + secret_scan.py contain the scanner patterns themselves).
- Disposition: NO scrub of historical evidence (audit-trail preservation; scrubbing would
  tamper with verbatim artifacts); the finding is disclosed here + playbook v22 finding F9;
  scanner now permanently covers both patterns; owner decision requested (scrub commit vs
  accept-as-demo-account-metadata) — NOT decided unilaterally.
