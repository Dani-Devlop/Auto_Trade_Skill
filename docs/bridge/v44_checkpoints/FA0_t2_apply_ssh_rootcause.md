# v44 FA0 — APPLY T2 + SSH ROOT-CAUSE (checkpoint)

## 1. Apply-T2 path (owner word: APPLY T2 (boot_restore))

- T2 code (46->53 scenarios) is committed at repo HEAD `b6e6ca4` (v43 EA1) and
  pushed; the device applies it by pulling from GitHub — via the owner's
  `sh /root/boot_restore.sh` (this message's word) or the v44 rebuild (FA1).
- Agent-side SSH from the sandbox remained BLOCKED this cycle (bounded probe
  R19: 4 connect attempts, banner reset; see §2). Therefore direct device
  verification was not possible — replaced by the SSH-INDEPENDENT loop:
  `scripts/v44_fa0_verify.py` runs ON the device (wired into rebuild
  firstboot, runnable via boot_restore), writes
  `data/forward/reports/v44_fa0_verify.json` into the state tree, and
  `v14_pusher` commits it back to GitHub. Verification of record = the
  committed report, not an interactive shell.
- The report checks: code HEAD == origin/main; composition `53 scenarios`
  with T2 token; T2 7 cells + prereg sha16 `7d31c8d9144bb1ea`; counters
  historical total EXACTLY 8,125,655 + forward monotonic; 15557 LISTEN +
  children ALIVE; gate pre-stage wired with retirements.json ABSENT (R50).
- T/T2 bind-ts commit (lesson-26) still rides the first observed post-patch
  executor cycle — the device-side verify report is the first artifact that
  can surface it without SSH.

## 2. SSH root-cause (banner-reset diagnosis, evidence-verbatim)

Probe evidence (2026-12-19, this cycle):

- paramiko (4 attempts, 6s spacing): TCP connects; `Error reading SSH protocol
  banner [Errno 104] Connection reset by peer` at the banner stage, every
  attempt.
- Raw socket (3 attempts): `TCP-OK banner_recv=b''` in ~0.21s each — the TCP
  three-way handshake SUCCEEDS and the stream is then closed WITHOUT the SSH
  server banner ever arriving.

Interpretation: the failure is between the sandbox and the sshd banner — i.e.
an EGRESS/protocol-layer termination, not sshd config, not credentials, not
Railway DNS. Corroborating facts: owner VNC (HTTP-based noVNC, port 6080)
worked continuously during the same window; the same sandbox reached the
device over SSH in earlier phases; nothing on the device changed except the
owner restore. Server-side sshd configuration CANNOT force a middlebox that
resets the client before the banner exchange — so the server-side deliverable
is resilience, not a "fix" of the egress:

1. `scripts/v44_fa0_ssh_hardening.sh`: drop-in
   `/etc/ssh/sshd_config.d/99-ats-hardening.conf` — MaxStartups 100:30:200
   (absorbs proxied-client bursts), LoginGraceTime 60, ClientAlive keepalives,
   UseDNS no. Idempotent, config-validated (`sshd -t`) before reload.
2. Supervised sshd (FA1 rebuild): autorestart=true, startretries=999 — a
   crashed sshd can no longer strand the box.
3. noVNC stays the always-on fallback (owner-proven, HTTP-based).
4. GitHub-as-transport (push => refresh; state/report artifacts committed
   back by v14_pusher) makes agent-side operation possible with ZERO
   interactive shells — the structural answer to the manual-apply tax.

## 3. Honest disclosure

- No device-side verification ran this cycle (SSH blocked): FA0 verify is
  STAGED, executes at the owner's boot_restore / rebuild. Nothing was assumed
  about post-restore device state beyond the owner-attested restore.
- Bounded probe discipline (R19) held: 4 paramiko attempts + 3 raw-socket
  probes, then stop.
