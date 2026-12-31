# v76 CYCLE-2 CLOSE (v60 re-delivery cycle; honest; device still dark)

Date: 2026-12-31 ~18:25Z. Executor: autonomous agent (paper/demo only).
Parent receipt: NB_v60_redelivery_receipt.md (commit d527e367).

## CYCLE-2 EXECUTION VERDICT (verbatim)

- Bounded SSH banner watch ran 17:40:18Z -> 18:14:37Z, 40/40 tries (45s cadence), BOTH planes:
  reseau.proxy.rlwy.net:36034 = TCP-accept + immediate reset (b'') every try, NO banner;
  yamabiko.proxy.rlwy.net:57900 = TCP-accept + recv-timeout/b'' every try, NO banner.
  VNC turntable:28066 = RFB 003.008 alive (container up; only sshd dead, unsupervised).
- Device cycle-2 attempt window CLOSED DARK. SA0-SA5, SB0-SB3, SC0-SC3, SD0-SD3 device
  evidence remains **PENDING-DEVICE**. Resume path unchanged and single-command:
  scripts/v76_deploy_run.py (dual-plane) -> scripts/v76_execute.sh (SA recon -> SA5
  relaunch -> engine-once -> harness scan -> dispatcher-once -> SC0 30min monitor ->
  conditional R304 force -> SD0 trade log) -> artifact pull -> audit append -> SE0 device
  suite -> dossier finalize -> scorecard -> TG. FIRST ACTION after any exec restore:
  apply scripts/v561_rescue_device.sh (supervised sshd, R219) to end the recurring mode.

## WHAT CYCLE-2 DELIVERED (all committed, evidence-grade, no device needed)

| item | result | proof |
|---|---|---|
| v60 re-delivery adjudication | stale-tag ruling, standing set reaffirmed, no rollback/no re-runs | NB receipt (d527e367) |
| SE0 pins head-reproducibility | 7F/5P as committed -> FIXED: 10 passed + 2 explicit PENDING-DEVICE skips (suite truth 12 tests; cycle-1 "10/10" reconciled as miscount, disclosed) | tests/test_v76_force_first_order.py CAND scripts/ path; tests/test_v76_dispatcher_active.py honest skips |
| full canonical suite restored from HEAD | 19F+945P+2S+5E (data-absence) -> **969 passed / 0 failed / 2 skipped (PENDING-DEVICE) in 419.14s** after data-store population | v76_cycle2_pytest2/3.log; 971 total = 959 canonical + 12 v76 pins |
| data-store population (infrastructure, NOT research re-run) | 301 FX histdata csv.gz + 66 crypto singles copied from sandbox mirror repo-work into fresh clone; gitignored (data/universe/**/*.csv.gz, data/historical/*.csv.gz) verified untracked | git status clean of csv.gz |
| stale test assertion fixed | test_head_sha_reads_git pinned len==7; git core.abbrev auto-scaled to 8 (d527e367) -> contract corrected to 7<=len<=40 hex (no bar lowering: sha contract is git's, not a constant) | tests/test_v313k_audit_automator.py |
| v76_deploy_run.py hardened | dual-plane connect (reseau then yamabiko) every round | scripts/v76_deploy_run.py |

## CARRIER STATE (unchanged, carried verbatim)

- counters fwd_demo=0 exact; 8,125,655 historical replays NEVER summed; pass-set=0;
  LIVE rc=7 LOCKED; binding bar 55/1.5/15/n30 UNCHANGED; entry-quality DEMO 0.45 UNCHANGED.
- rubric 77.0 canonical (message-state "92.9" NOT credited, R54/R89, disclosed in NB receipt).
- audit device-side v36k_ledger.jsonl seq chain UNTOUCHED this cycle (no fake seq; appends
  only when device reachable).
- no orders, no fills, no fabricated signals; ladder n=0 honest; no scheduled tasks (R97);
  secrets never printed or committed (.sshpw referenced by path only).

## SECRET SCAN (push gate, WI4 carried)

- Scope: all files changed this cycle (2 test patches, deploy runner, NB receipt, this close).
- Patterns: the v52 push-gate scan set (GitHub token prefixes, gateway token shapes,
  PEM key headers, local cred-file contents).
- Result: CLEAN (credentials exist only in local 600-mode dotfiles; repo-side artifacts carry
  paths and hostnames only, which are already public in the message CONFIG).

## OWNER RESTORE OPTIONS (re-sent; any one restores exec in ~10 seconds)

(a) VNC terminal on turntable:28066 (RFB alive): run `/usr/sbin/sshd`
(b) Railway shell: `/usr/sbin/sshd`
(c) Railway SSH-service RESTART ONLY - NEVER Redeploy (redeploy wipes /root/ats +
    /root/forward_state; R91/R92)
Then (agent-side, automatic on next connect): apply v561_rescue_device.sh supervised sshd.

## FORK TABLE (no auto-decide; awaiting owner word)

| fork | trigger word | effect |
|---|---|---|
| KEEP-PAPER-ARMED | KEEP-PAPER-ARMED | resume path above; SA-SF device execution |
| SCALE_UP_ACK | SCALE_UP_ACK | actionable only after gate (ladder n) |
| ROTATE | ROTATE NOW | rotate ALL credentials |
| RE-LOCK | RE-LOCK | re-assert LIVE rc=7 (already locked) |
| ACCEPT_HONEST_ZERO | ACCEPT_HONEST_ZERO | zero pass-set formally accepted |
| STOP | STOP_CAMPAIGN | stop all device processes |
| SSH-RESTORE | owner action (a)/(b)/(c) | restores exec -> full v76 execution |
