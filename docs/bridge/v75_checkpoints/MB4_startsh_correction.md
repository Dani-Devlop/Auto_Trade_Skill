# MB4 wiring CORRECTION — 20261231T110440Z
VERBATIM DISCLOSURE: sed-based insertion failed silently (replacement text contained '|| true' colliding with '|' sed delimiter — busybox sed mangled/no-op; file unchanged after 'updated' echo). Direct file rewrite applied; grep verified.
- final /root/start.sh: bundle pre-step + chroot wineboot + sleep infinity (backup: device_run/start.sh.pre_v75_bundle)
