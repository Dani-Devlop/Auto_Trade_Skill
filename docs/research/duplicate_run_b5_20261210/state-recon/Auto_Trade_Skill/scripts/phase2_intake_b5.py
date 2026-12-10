#!/usr/bin/env python3
"""Phase-2 Batch-5 intake — folder 5 (Harris / Lien / Laïdi + FX papers), 2026-12-10.

State-reconciliation continuation: fresh clone of remote main 9e63cea verified
B4 complete (29 anchors); owner authorised B5. Intake differences vs B4:
- upload/manifest.txt on disk contains only a later batch-7 stub line
  ("321 batch7_1.zip") — NO folder-5 manifest line exists. Per honesty rules:
  MANIFEST_ABSENT is logged, NO manifest match is claimed. Unit integrity is
  verified by PK header + full-CRC zipfile self-check + uncompressed-total
  consistency; size + full sha256 recorded for owner reconciliation.
- transport wrapper upload/batch5_1.zip.docx is a byte-exact zip (PK at 0x00).
- zip-slip-safe extraction into inbox/raw/batch5/ (gitignored), zip-bomb cap.
- PDF page counts via pdfinfo (poppler), per-file sha256 (12-hex short form).
- log conventions mirror inbox/intake_log_b4.txt.
"""
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

UPLOAD = Path("/home/z/my-project/upload")
REPO = Path("/home/z/my-project/state-recon/Auto_Trade_Skill")
RAW = REPO / "inbox" / "raw" / "batch5"
LOG = REPO / "inbox" / "intake_log_b5.txt"
OUT_JSON = REPO / "inbox" / "batch5_intake.json"
UNIT_WRAPPER = UPLOAD / "batch5_1.zip.docx"
MAX_TOTAL_UNCOMPRESSED = 900 * 1024 * 1024

log_lines = []


def log(line: str) -> None:
    print(line)
    log_lines.append(line)


def sha256_full(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_members(zf: zipfile.ZipFile, dest: Path) -> int:
    total = 0
    for info in zf.infolist():
        name = info.filename
        if name.startswith("/") or "\\" in name:
            raise ValueError(f"unsafe member path: {name!r}")
        parts = Path(name).parts
        if ".." in parts:
            raise ValueError(f"zip-slip attempt: {name!r}")
        target = (dest / name).resolve()
        if not str(target).startswith(str(dest.resolve()) + "/"):
            raise ValueError(f"zip-slip resolve escape: {name!r} -> {target}")
        if info.is_dir():
            continue
        total += info.file_size
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError(f"uncompressed total {total} exceeds cap")
    return total


def pdf_pages(path: Path) -> int:
    try:
        out = subprocess.run(
            ["pdfinfo", str(path)], capture_output=True, text=True, timeout=60
        ).stdout
        for ln in out.splitlines():
            if ln.startswith("Pages:"):
                return int(ln.split()[1])
    except Exception as e:  # noqa: BLE001
        log(f"PDFINFO_FAIL {path.name}: {type(e).__name__}")
    return -1


def main() -> int:
    log("B5 INTAKE — state reconciliation continuation (fresh clone of remote 9e63cea; B4 verified COMPLETE, 29 anchors)")
    manifest_lines = [
        ln.strip()
        for ln in (UPLOAD / "manifest.txt").read_text().splitlines()
        if ln.strip()
    ]
    b5_lines = [ln for ln in manifest_lines if "batch5" in ln]
    log(
        f"MANIFEST upload/manifest.txt lines={manifest_lines!r} "
        f"batch5_lines={b5_lines!r} -> MANIFEST_ABSENT for folder 5 "
        "(integrity via PK+CRC self-check; size+sha256 recorded for owner reconciliation)"
    )

    if not UNIT_WRAPPER.exists():
        log("MISSING_UNIT batch5_1.zip: no upload/batch5_1.zip.docx — cannot proceed")
        return 1

    actual = UNIT_WRAPPER.stat().st_size
    header = UNIT_WRAPPER.open("rb").read(4)
    pk_ok = header == b"PK\x03\x04"
    log(
        f"UNIT batch5_1.zip.docx bytes={actual} pk_header={pk_ok} "
        "(transport wrapper, byte-exact zip after .docx name-strip)"
    )
    if not pk_ok:
        log("CORRUPT_UNIT batch5_1.zip: header mismatch")
        return 1
    full = sha256_full(UNIT_WRAPPER)
    log(f"SHA256 batch5_1.zip {full}")

    results = {"unit": "batch5_1.zip", "bytes": actual, "sha256": full, "manifest_ok": None,
               "manifest_note": "no folder-5 manifest line on disk; PK+CRC self-check", "books": []}

    RAW.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(UNIT_WRAPPER) as zf:
        bad = zf.testzip()
        log(f"CRC self-check: {'FAIL at ' + bad if bad else 'OK (all entries pass CRC)'}")
        if bad:
            return 1
        total = safe_members(zf, RAW)
        names = zf.namelist()
        log(f"EXTRACT batch5_1.zip -> {RAW} members={len(names)} uncompressed_total={total}")
        zf.extractall(RAW)

    for p in sorted(RAW.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(RAW).as_posix()
        h12 = sha256_full(p)[:12]
        pages = pdf_pages(p) if p.suffix.lower() == ".pdf" else -1
        results["books"].append({"file": rel, "bytes": p.stat().st_size,
                                 "sha256_12": h12, "sha256_full": sha256_full(p),
                                 "pages": pages})
        log(f"BOOK {rel} bytes={p.stat().st_size} sha256_12={h12} pages={pages}")

    LOG.write_text("\n".join(log_lines) + "\n")
    OUT_JSON.write_text(json.dumps(results, indent=1) + "\n")
    log(f"INTAKE_COMPLETE unit_ok=1/1 books={len(results['books'])} "
        f"total_pdf_pages={sum(b['pages'] for b in results['books'] if b['pages'] > 0)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
