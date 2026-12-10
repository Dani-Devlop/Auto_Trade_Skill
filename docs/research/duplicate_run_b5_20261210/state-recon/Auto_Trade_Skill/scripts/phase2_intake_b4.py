#!/usr/bin/env python3
"""Phase-2 Batch-4 intake (Mode D) — F4.1/F4.3 per owner PROMPT. (Rebuilt 2026-12-09 post-recycle; v2)
- manifest.txt FIRST (upload/manifest.txt): "<size> <unit.zip>" per line
- transport wrapper <unit>.zip.docx: PK header check, size must equal manifest
- sha256 logged (12-hex short form); zip-slip-safe extraction into inbox/raw/batch4/
- zip-bomb guard: total uncompressed capped
- log lines mirror inbox/intake_log_b3.txt conventions
"""
import hashlib
import json
import os
import sys
import zipfile
from pathlib import Path

UPLOAD = Path("/home/z/my-project/upload")
REPO = Path("/home/z/my-project/Auto_Trade_Skill")
RAW = REPO / "inbox" / "raw" / "batch4"
LOG = REPO / "inbox" / "intake_log_b4.txt"
MAX_TOTAL_UNCOMPRESSED = 900 * 1024 * 1024

log_lines = []


def log(line: str) -> None:
    print(line)
    log_lines.append(line)


def sha256_12(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def safe_members(zf: zipfile.ZipFile, dest: Path):
    total = 0
    for info in zf.infolist():
        name = info.filename
        if name.startswith("/") or "\\" in name:
            raise ValueError(f"unsafe member path: {name!r}")
        parts = Path(name).parts
        if ".." in parts:
            raise ValueError(f"zip-slip attempt: {name!r}")
        target = (dest / name).resolve()
        if not str(target).startswith(str(dest.resolve()) + os.sep):
            raise ValueError(f"zip-slip resolve escape: {name!r} -> {target}")
        if info.is_dir():
            continue
        total += info.file_size
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError(f"uncompressed total {total} exceeds cap")
    return total


def main() -> int:
    manifest_lines = [
        ln.strip()
        for ln in (UPLOAD / "manifest.txt").read_text().splitlines()
        if ln.strip()
    ]
    log(f"MANIFEST units={len(manifest_lines)}: {manifest_lines}")
    RAW.mkdir(parents=True, exist_ok=True)
    results = []
    for line in manifest_lines:
        size_s, unit = line.split()
        expected = int(size_s)
        wrapper = UPLOAD / f"{unit}.docx"
        if not wrapper.exists():
            log(f"MISSING_UNIT {unit}: no upload/{unit}.docx — request ONLY this unit (F4.4)")
            results.append({"unit": unit, "ok": False, "reason": "missing"})
            continue
        actual = wrapper.stat().st_size
        header = wrapper.open("rb").read(4)
        log(
            f"UNIT {unit}.docx bytes={actual} expected={expected} "
            f"match={actual == expected} pk_header={header == bytes([0x50, 0x4B, 0x03, 0x04])}"
        )
        if actual != expected or header != b"PK\x03\x04":
            log(f"CORRUPT_UNIT {unit}: size/header mismatch — request ONLY this unit (F4.4)")
            results.append({"unit": unit, "ok": False, "reason": "size_or_header"})
            continue
        sha = sha256_12(wrapper)
        log(f"SHA256 {unit} {sha} (transport wrapper, byte-exact zip after .docx name-strip)")
        with zipfile.ZipFile(wrapper) as zf:
            total = safe_members(zf, RAW)
            names = zf.namelist()
            log(f"EXTRACT {unit} -> {RAW} members={names} uncompressed_total={total}")
            zf.extractall(RAW)
        results.append({"unit": unit, "ok": True, "sha256_12": sha, "members": names})

    books = []
    for p in sorted(RAW.rglob("*")):
        if p.is_file():
            rel = p.relative_to(RAW).as_posix()
            books.append({"file": rel, "bytes": p.stat().st_size, "sha256_12": sha256_12(p)})
            log(f"BOOK {rel} bytes={books[-1]['bytes']} sha256_12={books[-1]['sha256_12']}")
    LOG.write_text("\n".join(log_lines) + "\n")
    (REPO / "inbox" / "batch4_intake.json").write_text(
        json.dumps({"units": results, "books": books}, indent=1) + "\n"
    )
    log(f"INTAKE_COMPLETE units_ok={sum(1 for r in results if r['ok'])}/{len(results)} books={len(books)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
