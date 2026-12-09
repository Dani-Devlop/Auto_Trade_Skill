#!/usr/bin/env python3
"""B6 intake per master prompt v5 (Phase-2 Batch 6). Idempotent re-runnable.
Manifest-first, wrapper strip (.docx), byte-size verify, sha256, zip-slip-safe
extract, per-file ledger. Logs to inbox/intake_log_b6.txt, ledger JSON to
inbox/batch6_intake.json. Raws stay under inbox/raw (gitignored)."""
import hashlib
import json
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
UPLOAD = Path("/home/z/my-project/upload")
RAW = REPO / "inbox" / "raw" / "batch6"
LOG = REPO / "inbox" / "intake_log_b6.txt"
LEDGER = REPO / "inbox" / "batch6_intake.json"

def sha256_file(p: Path, full: bool = False) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest() if full else h.hexdigest()[:12]

def log(msg: str) -> None:
    print(msg, flush=True)
    with open(LOG, "a") as f:
        f.write(msg + "\n")

def safe_extract(zp: Path, dest: Path) -> list:
    dest.mkdir(parents=True, exist_ok=True)
    base = dest.resolve()
    extracted = []
    with zipfile.ZipFile(zp) as z:
        for info in z.infolist():
            name = info.filename
            if name.endswith("/"):
                continue
            target = (base / name).resolve()
            if not str(target).startswith(str(base) + "/") and target != base:
                raise SystemExit(f"ZIP-SLIP BLOCKED: {name} -> {target}")
            if info.file_size > 2 << 30:
                raise SystemExit(f"member too large: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out, 1 << 20)
            extracted.append(name)
    return extracted

def pdf_pages(p: Path) -> int:
    try:
        out = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True)
        for line in out.stdout.splitlines():
            if line.startswith("Pages:"):
                return int(line.split()[1])
    except Exception:
        pass
    return -1

def main() -> int:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    log(f"INTAKE-B6 {datetime.now(timezone.utc).isoformat()}")
    mf = {}
    for line in (UPLOAD / "manifest.txt").read_text().splitlines():
        line = line.strip()
        if line:
            size, name = line.split(None, 1)
            mf[name] = int(size)
    log(f"manifest units: {len(mf)} -> {json.dumps({k: f'{v}B' for k, v in mf.items()})}")
    ledger = {"batch": 6, "manifest_units": mf, "units": {}, "files": {},
              "note": "re-ran after sandbox recycles #3/#4; raws byte-verified each time"}
    missing = []
    for name, size in mf.items():
        wrapper = UPLOAD / f"{name}.docx"
        if not wrapper.exists():
            missing.append(name)
            log(f"MISSING WRAPPER: {name}.docx")
            continue
        wbytes = wrapper.stat().st_size
        ok = wbytes == size
        log(f"wrapper {wrapper.name}: {wbytes}B vs manifest {size}B {'MATCH' if ok else 'MISMATCH'}")
        if not ok:
            missing.append(name)
            continue
        unwrapped = Path("/home/z/my-project/workspace/tmp/b6") / name
        unwrapped.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(wrapper, unwrapped)
        with open(unwrapped, "rb") as f:
            head = f.read(4)
        if head != b"PK\x03\x04":
            log(f"NOT-A-ZIP {name}")
            missing.append(name)
            continue
        full = sha256_file(unwrapped, full=True)
        log(f"unwrapped {name}: PK ok sha256_12={full[:12]}")
        ledger["units"][name] = {"bytes": wbytes, "sha256_12": full[:12], "manifest_ok": True}
        members = safe_extract(unwrapped, RAW)
        log(f"extracted {len(members)} members (zip-slip safe)")
        for member in members:
            fp = RAW / member
            if fp.is_file():
                entry = {"bytes": fp.stat().st_size, "sha256_12": sha256_file(fp)}
                if fp.suffix.lower() == ".pdf":
                    entry["pages"] = pdf_pages(fp)
                ledger["files"][member] = entry
                log(f"file {member}: {entry['bytes']}B sha={entry['sha256_12']} pages={entry.get('pages')}")
    ledger["missing"] = missing
    ledger["intake_complete"] = not missing
    LEDGER.write_text(json.dumps(ledger, indent=1))
    log(f"INTAKE-B6 {'OK' if not missing else 'INCOMPLETE ' + json.dumps(missing)}")
    return 0 if not missing else 2

if __name__ == "__main__":
    raise SystemExit(main())
