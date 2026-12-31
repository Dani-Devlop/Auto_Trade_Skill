# MA4 LAST-KNOWN-GOOD + BOOT SELF-CHECK (v75) — 20261231T105738Z
- LKG backups: device_run/supervisord.conf.lastknowngood_v75_* (pre-swap) + carried start.sh.lastknowngood_* / settings.ini.lastknowngood_*
=== boot self-check evidence (verbatim JSON) ===
{
 "ts": "2026-12-31T10:57:40Z",
 "realize_conf": "PASS"
 "wine_chroot_version": "wine-11.21", "terminal64_sha256": "0dc998aae7bfce9c", "metaeditor64_sha256": "2042f98dcbeeae5a", "env_perm": "600", "ats_env_perm": "600", "allow_real_orders_is_1": false, "paper_only_is_1": true}
- self-check PASS criteria: realize PASS; wine chroot 11.21; binaries sha-pinned (16-hex); perms 600; ATS booleans safe
