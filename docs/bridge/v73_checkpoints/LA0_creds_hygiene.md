===LA0 CREDS HYGIENE===
Thu Dec 31 09:15:02 UTC 2026
--- /root/.env fresh-cred verify (no values) ---
perms=600  MT5_keys=4  lines=4
MT5_LOGIN
MT5_PASSWORD
MT5_SERVER
MT5_INVESTOR
--- purge stale MT5_ keys from /root/ats/.env (keep GH/TG/ATS_ keys) ---
ats/.env MT5_ keys after purge: 0
ats/.env remaining keys: GH_TOKEN= TELEGRAM_BOT_TOKEN= TELEGRAM_OWNER_CHAT_ID= ATS_PAPER_ONLY= ATS_ALLOW_REAL_ORDERS= 
--- shred stale-cred artifacts ---
removed /root/Metatrader/mt5_login.ini (stale password)
removed device_run/config_backup_g15 (stale creds)
removed device_run/mt5_login.ini.lastknowngood_20261231T064428Z (stale creds)
mt5_login.ini
--- sha-proof (names+counts only, no values) ---
fresh .env sha16: 04cbd1e6629b33c3
purged ats/.env sha16: 877ffb464468e768
===LA0 DONE===
