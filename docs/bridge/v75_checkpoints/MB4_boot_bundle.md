# MB4 BOOT BUNDLE — 20261231T110357Z
- scripts/v75_wine11_boot_bundle.sh committed: idempotent chroot presence + mounts + wrapper(symlink-guarded) + version pin fail-closed
- bundle self-run verbatim: BUNDLE_OK wine-11.21
- wired into /root/start.sh (envstart pre-step) with backup device_run/start.sh.pre_v75_bundle
- Redeploy persistence: bundle + rebuild path committed in-repo (MB0); start.sh device-side documented
