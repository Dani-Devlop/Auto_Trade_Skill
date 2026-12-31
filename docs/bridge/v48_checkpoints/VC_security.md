# VC SECRET SCRUB/ROTATION + SECURITY/DR MAINTAIN — v48 cycle-1 (owner word: SCRUB SECRETS)

## VC1 SCRUB (R122) — DONE
- The 42 legacy credential-adjacent strings (v47.1 UI6 manifest
  data/battery/v471_ui6_secret_scan.json) are ALL occurrences of TWO
  identifiers: MT5 login `10013976002` (40 hits / 10 files) and TG owner chat
  id `REDACTED_OWNER_CHAT_ID` (2 hits / 2 files). Zero token/password-shaped strings were
  present in tracked files.
- Replaced verbatim with redaction markers
  `[MT5-LOGIN-SCRUBBED-v48-R122]` / `[TG-CHAT-ID-SCRUBBED-v48-R122]`
  across 10 files (list + per-file sha256-12 before/after in
  data/forward/reports/v48_vc1_scrub_manifest.json — NO secret values in the
  manifest).
- AUDIT CHAIN: data/forward/audit/v36k_ledger.jsonl contains NEITHER
  identifier (verified pre-scrub) — chain byte-untouched, verified AFTER scrub
  ("chain verified"). R122 satisfied.
- DISCLOSURES: (a) JSON transcripts re-validated post-scrub (parse ok);
  (b) git HISTORY retains pre-scrub blobs — scrub is working-tree forward-fix;
  history purge would require force-push rewrite = FORBIDDEN without owner
  word (R92); (c) evidence docs (journal excerpts, prompts-verbatim) now carry
  redaction markers — their evidentiary content is unaffected (identifiers
  only); the tamper-evident layer is the audit chain, which is verbatim.

## VC2 ROTATION — OWNER-SIDE (ROTATE not requested this phase)
- Health verified: TG send 200 (3 mission messages today), push OK (6 pushes
  today, origin == device HEAD each time). Token rotation PENDING_OWNER
  (R122/R87: owner rotates via own channels; device .env 600 updated only on
  owner word ROTATE NOW).

## VC3 SECRET SCAN — CLEAN
- Fresh scan VERBATIM: "secret scan: clean (2294 tracked files)", rc=0, 0 hits
  (patterns: GH token shapes, TG bot token, AWS, Slack, assignment-secret,
  env-deref-secret). Post-scrub state = CLEAN. tests/test_secrets.py binding
  intact.

## VC4 DR MAINTAIN (R120) — DONE, NO ROTATE, NO PROD REDEPLOY (R92)
- Fresh backup: /root/forward_state/mirror/fwd_state_backup_20261223T153616Z.tar.gz
  (91 files, 281,658 bytes, sha256 manifest backup_20261223T153616Z.sha256,
  sha256-12 72dfe54db882) + refreshed ats git bundle (75,006,197 bytes).
- Canary drill (production untouched): extract->sha(counters,kill-switch)->
  wipe->restore->sha verify => DR_CANARY_VERIFIED 20261223T153616Z
  (counters sha256-12 4bec09c91a39 identical pre/post).
- dr_boot_reseed.py boot-hook present (supervisor autostart, EXITED after
  last boot — normal); last boot log 2026-12-22T23:20:57Z (skip-existing-newer
  semantics verbatim).

## VC5 SSH KEY MAINTAIN (R115) — DONE
- Key-auth identity verified BEFORE hardening (device authorized_keys ==
  local ats_ed25519.pub, KEY_AUTH_CONFIRMED as root).
- Hardening applied (sshd_config validated with sshd -t BEFORE restart;
  pre-change config backed up to /root/forward_state/heal_backup_v48/
  sshd_config.pre_v48):
  PasswordAuthentication no | PermitRootLogin prohibit-password |
  PubkeyAuthentication yes. Master reloaded (SIGHUP).
- Post-change verification VERBATIM: key connect => KEY_OK;
  password connect => PASSWORD_REJECTED_OK (AuthenticationException).
- Least-privilege disclosure: the single authorized key is root-equivalent
  (orchestration requires full shell; command-restriction would break the
  pipeline — documented, restriction available on owner word).
- .sshpw file retained (600) as owner emergency artifact; it is INERT while
  password auth is disabled.
