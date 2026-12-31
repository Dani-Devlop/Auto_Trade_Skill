# MA10 HYGIENE SWEEP (v75) — 20261231T105853Z
- perms: /root/.env=600 /root/ats/.env=600 (600 required)
- pattern hits (tracked + device_run/v702_payload/run.sh): 23
- VALUE-based hits (all .env values vs tree, counts only): 100
=== scan JSON (no values) ===
{
 "files_scanned": 3082,
 "pattern_hits": {
   "/root/ats/.env.example",
   "/root/ats/device_run/supervisord.conf.lastknowngood_v75_20261231T105740Z",
   "/root/ats/docs/bridge/v31_checkpoints/3K_IA9_audit_automation.md",
   "/root/ats/docs/bridge/v63_checkpoints/RA1d_conf_dump.md",
   "/root/ats/docs/bridge/v63_checkpoints/RB0a_prestate.md",
   "/root/ats/docs/bridge/v63_checkpoints/RB1_attach.md",
   "/root/ats/docs/bridge/v63_checkpoints/RB1v5_emptyprofile.md",
   "/root/ats/docs/bridge/v63_checkpoints/RB1v7_settings_edit.md",
   "/root/ats/docs/bridge/v65_checkpoints/SA0_SA1_SA2_hygiene.md",
   "/root/ats/execution/mt5_bridge.py",
   "/root/ats/scripts/device_boot/mt5-inject.sh",
   "/root/ats/scripts/device_boot/v65_sa0_pw_hygiene.sh",
   "/root/ats/scripts/v14_vps_bootstrap.sh",
   "/root/ats/scripts/v25_z4_inst3_setup.sh",
   "/root/ats/scripts/v25_z4_probe2.sh",
   "/root/ats/scripts/v52_pa2b_deploy_gz.py",
   "/root/ats/scripts/v52_pa2c_chunked_deploy.py",
   "/root/ats/scripts/v52_pa4_reseed.py",
   "/root/ats/scripts/v52_ssh_run.py",
   "/root/ats/tests/test_reporter.py",
   "/root/ats/tests/test_v313k_audit_automator.py"
  ],
  "slack": [
   "/root/ats/docs/bridge/v31_checkpoints/3K_IA9_audit_automation.md",
   "/root/ats/scripts/v313k_audit_automator.py"
  ]
 },
