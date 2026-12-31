# MB2+MB3 (fix) — 20261231T110322Z
VERBATIM DISCLOSURE: first attempt wrote heredoc THROUGH /usr/bin/wine SYMLINK (-> wine64) and silently did not take effect (wine64 ELF mtime unchanged; observed wine-4.0.3 after write; cause: symlink write-through no-op on this fs — disclosed verbatim, not reproduced)
- fix: rm symlink; real wrapper file /usr/bin/wine -> busybox chroot /opt/wine-edge /usr/bin/wine; wine64 (4.0.3) untouched; /usr/bin/wine.old -> wine64 symlink backup
- wine --version verbatim: wine-11.21
- wine.old --version verbatim: wine-4.0.3
