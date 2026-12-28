# AG4 — MODEL INVENTORY + VALIDATION + CHANGE-CONTROL + ROTATION + OPS SECURITY
- Status: DONE (carried + this-cycle ops)
- Model inventory/validation/change-control carried (RI/RJ batches; RD0 decision-log sha-chain + tamper pin; RD6 FinAgent reference-only).
- Rotation: RI6 rotation verify carried ("stale heartbeats honest dark" — dark components disclosed, never faked).
- Watchdog/log-rotation/disk-quota: pusher watchdog (v39 pattern) + supervisor autorestart + cells_v14 v52 rotation guard (_v52_rotate_cells: 60MB archive/10MB tail) active on device; disk 22.7G free.
- Secrets: GH + TG tokens + MT5 creds ONLY in 600-perm .env files (device /root/ats/.env, /root/.env) + /root/.sshpw 600; never committed; secret scan CLEAN (2744 tracked files, 0 hits); egress least-privilege: trade-API validator fail-closed (no exchange trade keys present at all); sshd password auth used for rescue (key-only hardening queued with owner consent — disclosure).
