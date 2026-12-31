# v71.2 QF — MAINTAIN (2026-12-31T00:3xZ)

## QF0 tests + pins + parity
- canonical pytest: **947 passed, 46 warnings, 420.78s** (v712_pytest.log; suite unchanged, R250 verify-only for science)
- pins verified device-side: deps-ladder (R269 split transactions, pyzmq 26.4.0 musllinux pin), lfs-repair (pointer-oid device-side fetch sha-verified), watcher-rearm (R271 24h bounded pid5527), fill-capture (R262 verbatim signal-pending ruling; no fills)
- parity miner==executor: candidate row schema engine-exact (v68_grid scen_of path unchanged; eval ran 960+ cells schema-clean, 0 invalid)

## QF1 audit + push-gate + secrets + perms
- audit seq164 appended via canonical v36k_audit.record; **canonical verify ok=True 165 lines chain verified** (prev-link + sha formula)
- push-gate: origin/main freshness <=10min per mission (QA0-QA2 f42fc72, QA3-QA4, QD2 prereg d1d0e4d4, QB+QC) — all pushed
- secret-scan CLEAN (no token/password strings in committed checkpoints/evidence/logs; device .env 600 device-local only)
- perms: /root/ats/.env 600, mt5_login.ini 600 device-side; .sshpw/.env_secret 600 sandbox-side

## QF2 infra + dossier + rubric
- infra durable: supervisord bounded patches disclosed (DISPLAY=:0, /config MTDIR-local ini); terminal investor-session RUNNING pid5746; engine/watcher/dispatcher nohup+bounded
- dossier v14 delta: v13 carried + v71.2 self-fix layer (DEPS_OK, pointer repair, LiveUpdate 4885->6410->6416, login-config fix, EA-impossible-on-host verdict, counters restore)
- rubric canonical: **77.0 UNCHANGED** (R89/R54: no rubric-crediting evidence class crossed; device credit honest-0 this cycle; no inflation)
- hygiene fork (owner): ROTATE chat-exposed secrets (GH token, TG token, MT5 trade pw) recommended, NOT auto-executed
