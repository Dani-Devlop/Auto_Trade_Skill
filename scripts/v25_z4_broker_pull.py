#!/usr/bin/env python3
"""v25 Z4 — SFTP pull of broker file-IPC artifacts (isolated AD-017 namespace).

Pulls on-device wine FILE_COMMON bridge files:
  bridge/M1_<SYM>.csv            -> data/forward/broker/bars/M1_<SYM>_live.csv
  bridge/bridge_alive.json       -> data/forward/broker/bridge_alive_evidence.json (PII-masked)
Never prints secrets. Merges M1 rows into per-symbol append stores keyed by UTC ts
(server ts converted with server_gmt_offset_s from the heartbeat), dedup on ts,
sorted, NO fabrication (no interpolation, no gap fill).
"""
import json, pathlib, stat, sys
import paramiko

HOST, PORT, USER = "tramway.proxy.rlwy.net", 53142, "root"
PW_FILE = "/home/z/my-project/.sshpw"
REPO = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
DEST = REPO / "data" / "forward" / "broker"
REMOTE_BASE = "/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge"
SYMS = ["EURUSD", "XAUUSD", "XAGUSD", "CHFJPY"]


def main():
    pw = open(PW_FILE).read().strip()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username=USER, password=pw,
                look_for_keys=False, allow_agent=False, timeout=30)
    sftp = cli.open_sftp()
    base = REMOTE_BASE.replace("drive_c/", "drive_c/")  # literal path used directly

    # heartbeat: take the FRESHER of bridge_alive.json / .tmp (PII-masked) + offset
    hb = {}
    for cand in ("/bridge_alive.json.tmp", "/bridge_alive.json"):
        try:
            raw = sftp.open(REMOTE_BASE + cand).read().decode()
            j = json.loads(raw)
            if j.get("utc_epoch", 0) > hb.get("utc_epoch", 0):
                hb = j
        except IOError:
            pass
    if not hb:
        print("no heartbeat available")
        hb = {}
    off = int(hb.get("server_gmt_offset_s", 0))
    for k in ("login", "name"):
        hb.get("account_info", {}).pop(k, None)
    hb["pii_note"] = "login/name stripped before commit (demo metadata only)"
    hb["ts_conversion_note"] = ("server-shifted epoch: ts_utc = ts_server + server_gmt_offset_s "
                                "(offset -7199 => server = UTC+2; verified: m1_last_open 1797429780 "
                                "- 7199 = 12:03:01Z, 1min before heartbeat 12:04:27Z)")
    (DEST / "bridge_alive_evidence.json").write_text(json.dumps(hb, indent=1) + "\n")
    print("heartbeat utc=%s offset=%ds symbols=%s" % (hb.get("utc"), off, hb.get("symbols")))

    bars_dir = DEST / "bars"
    bars_dir.mkdir(parents=True, exist_ok=True)
    total_new = 0
    for sym in SYMS:
        rp = REMOTE_BASE + "/M1_%s.csv" % sym
        try:
            data = sftp.open(rp).read().decode()
        except IOError:
            print("M1_%s.csv missing (skip)" % sym)
            continue
        store = bars_dir / ("M1_%s_live.csv" % sym)
        existing = {}
        if store.exists():
            for i, line in enumerate(store.read_text().splitlines()):
                if i and line.strip():
                    a = line.split(",")
                    existing[int(a[0])] = line
        added = 0
        for i, line in enumerate(data.splitlines()):
            if i == 0 or not line.strip():
                continue
            a = line.split(",")
            try:
                ts_srv = int(a[0])
            except Exception:
                continue
            ts_utc = ts_srv + off  # offset is NEGATIVE (server = UTC+2 => UTC = server - 7199)
            new_line = "%d,%s,%s,%s,%s,%s" % (ts_utc, a[1], a[2], a[3], a[4], a[5])
            if ts_utc not in existing:
                existing[ts_utc] = new_line
                added += 1
        rows = sorted(existing.items())
        with open(store, "w") as fh:
            fh.write("ts,o,h,l,c,v\n")
            for ts, line in rows:
                fh.write(line + "\n")
        total_new += added
        print("M1_%s_live.csv rows=%d (+%d new, span %s..%s)"
              % (sym, len(rows), added,
                 __import__("time").strftime("%m-%d %H:%M", __import__("time").gmtime(rows[0][0])) if rows else "-",
                 __import__("time").strftime("%m-%d %H:%M", __import__("time").gmtime(rows[-1][0])) if rows else "-"))
    # spread snapshots (append-only pull; source of truth on device /root/src/)
    try:
        sn = sftp.open("/root/src/broker_spread_snapshots.jsonl").read().decode()
        (DEST / "broker_spread_snapshots.jsonl").write_text(sn)
        print("snapshots lines=%d" % len(sn.splitlines()))
    except Exception as e:  # noqa: BLE001
        print("snapshots pull failed: %s" % e)
    sftp.close(); cli.close()
    print("total_new_bars=%d" % total_new)


if __name__ == "__main__":
    main()
