#!/bin/sh
# v32.1 P7 — WEEKLY AUDITOR (unattended closed-loop, sandbox side).
# Runs the O3 fetch+integrity+dashboard+P1+H1H2 chain and commits+pushes ONE weekly
# checkpoint. Designed for any scheduler (cron/systemd timer) that can run this script;
# single SSH transport discipline (R19) is enforced by reusing scripts/v32_ssh_mux.py
# (ONE daemon transport, multiplexed channels).
# Deployment: sandbox-side scheduler or manual weekly; NEVER touches the device pipeline.
set -e
cd /home/z/my-project
python3 scripts/v32_ssh_mux.py status || python3 scripts/v32_ssh_mux.py start
python3 scripts/v32_ssh_mux.py run 'tar -czf /tmp/p7_fetch.tgz -C /root/forward_state data/forward/counters.json data/forward/cells_v14.jsonl data/forward/checkpoints.json data/forward/manifest.json data/forward/backfill_log.jsonl data/forward/forward_service_heartbeat.json data/forward/v14_universe.json data/forward/trades data/forward/reports data/forward/context; sha256sum /tmp/p7_fetch.tgz' 180
python3 scripts/v32_ssh_mux.py get /tmp/p7_fetch.tgz download/p7_weekly.tgz
SHA_DEV=$(python3 scripts/v32_ssh_mux.py run 'sha256sum /tmp/p7_fetch.tgz' 30 | head -1 | cut -d" " -f1)
SHA_LOC=$(sha256sum download/p7_weekly.tgz | cut -d" " -f1)
[ "$SHA_DEV" = "$SHA_LOC" ] || { echo "SHA MISMATCH $SHA_DEV != $SHA_LOC — ABORT (no commit)"; exit 1; }
rm -rf /tmp/p7fetch && mkdir -p /tmp/p7fetch && tar -xzf download/p7_weekly.tgz -C /tmp/p7fetch
cd repo-work/Auto_Trade_Skill
rsync -a /tmp/p7fetch/data/forward/ data/forward/
python3 scripts/v32_o3_integrity.py
python3 scripts/v32_p1_sequential.py
python3 scripts/v32_h1_h2_monitor.py
python3 scripts/v28_d9_dashboard.py
WEEK=$(date -u +%G-W%V)
git add -A data/forward docs/dashboard
git -c user.name="Dani-Devlop" -c user.email="214831379+Dani-Devlop@users.noreply.github.com" \
  commit -q -m "v32.1 P7 weekly auditor $WEEK: fetch sha $SHA_LOC; integrity+P1+H1H2+dashboard regenerated (automation per owner word UNATTENDED CLOSED-LOOP)" || true
git push origin main 2>/dev/null || echo "push deferred (retry next week)"
echo "P7 weekly auditor done $WEEK"
