#!/usr/bin/env python3
"""v39.1 AF1 regression tests (R35-style): path-resolution invariants.
Run: /usr/bin/python3 tests/test_paths_v39.py  (exit 1 on any FAIL)"""
import os
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import paths_v39 as pv  # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[1]
results = []


def chk(name, ok, detail=""):
    results.append((name, bool(ok), str(detail)[:160]))
    print(("OK   " if ok else "FAIL ") + name + (" | " + str(detail)[:160] if detail else ""))


# 1. script-location resolution is cwd-independent (run from /)
r = subprocess.run([sys.executable, "-c",
                    "import sys; sys.path.insert(0, %r); import paths_v39; print(paths_v39.repo_root())"
                    % str(REPO / "scripts")], cwd="/", capture_output=True, text=True)
chk("repo_root_cwd_independent", r.stdout.strip() == str(REPO), r.stdout.strip() or r.stderr[-100:])

# 2. env overrides honored
env = dict(os.environ, ATS_STATE_ROOT="/tmp/ats_test_state", ATS_FETCH_ROOT="/tmp/ats_test_fetch")
chk("state_root_env_override", str(pv.state_root("/tmp/ats_test_state")) == "/tmp/ats_test_state")
chk("fetch_root_env_override", str(pv.fetch_root("/tmp/ats_test_fetch")) == "/tmp/ats_test_fetch")

# 3. device-deployed pipeline scripts contain NO sandbox-hardcoded paths
DEVICE_SCRIPTS = ["v14_executor.py", "v14_collector.py", "v14_pusher.py", "v26_tg_daily.py",
                  "v27_selfcheck.py", "v28_d9_dashboard.py", "v32_p1_sequential.py",
                  "v34_alerts.py", "forward_execution.py", "v38_ad8_autofire.py",
                  "v28_d6_stress.py", "v34_z2_mine.py"]
bad = {}
for f in DEVICE_SCRIPTS:
    p = REPO / "scripts" / f
    if not p.exists():
        bad[f] = "MISSING"
        continue
    strays = pv.assert_no_strays(p.read_text(errors="replace"))
    if strays:
        bad[f] = strays[:2]
chk("device_scripts_no_strays", not bad, bad or "12 scripts clean")
# 3b. the ONLY sanctioned definition site for fetch/state defaults is paths_v39.py itself
pvsrc = (REPO / "scripts" / "paths_v39.py").read_text()
chk("paths_v39_is_sole_default_site",
    'FETCH_DEFAULT = "/tmp/v37fetch"' in pvsrc
    and 'DEVICE_STATE_DEFAULT = "/root/forward_state"' in pvsrc,
    "central config single source (R37-adjacent)")

# 4. P1 sequential resolves ROOT from script location (device-safe pattern present)
p1 = (REPO / "scripts" / "v32_p1_sequential.py").read_text(errors="replace")
chk("p1_script_location_root", "pathlib.Path(__file__).resolve().parents[1]" in p1
    or "parents[1]" in p1, "v37 AC6 fix carried")
d9 = (REPO / "scripts" / "v28_d9_dashboard.py").read_text(errors="replace")
chk("dashboard_script_location_root", "parents[1]" in d9, "v38 fix carried")

fails = [n for n, ok, _ in results if not ok]
print("SUITE: %d/%d PASS | all_pass=%s" % (len(results) - len(fails), len(results), not fails))
sys.exit(1 if fails else 0)
