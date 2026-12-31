# LF0 tests evidence (v73)

Live run this cycle: 947 passed, 46 warnings in 421.01s (0:07:01) — sandbox modern-python against origin/main (e740b385) with device-restored data/ (411MB streamed). >=947/0 requirement MET.

Environmental disclosures:
- device py3.8 cannot COLLECT the suite (tests/test_v14_service.py PEP-604 `type` object not subscriptable — syntax newer than the runtime; environmental, not a science regression).
- sandbox stale-clone full-run hit an import-time SystemExit before the origin sync (stale v42 tree + restored data mismatch); resolved by git reset --hard origin/main; collection parity then clean.

Pins carried: config-login (R276 disclose-on-failure, no retry storm), ea-on-ask (R277), fill-capture (R262), wine-upgrade (R272), mt5-repair (R273), deps ladder (R269). Parity: mining runner uses engine-exact v68 helpers (committed scripts/v712_grid_device.py). PERF: no OOM (grid + MT5 + engine co-resident; RSS flat; free 292-859MB across windows).
