#!/usr/bin/env python3
"""v46 mirror v2 (device): mtime-guard + append-sync + trades whitelist + shadow restore.
Fixes two v46-mirror-v1 defects disclosed verbatim:
  D1: stale state-tree shadow files (Dec 22 18:07) overwrote fresher repo-tree
      shadow evidence (1277-line journal) in pushed commit 279f8ab -> restore
      from git history (2e19eef) + guard future mirrors by mtime.
  D2: counters.json/cells_v14.jsonl not mirrored in cycle 1 -> investigate +
      mtime guard ensures copy when state is newer; append-sync avoids 52MB
      copies per cycle for append-only jsonl ledgers."""
import pathlib, py_compile, subprocess, sys

ATS = pathlib.Path("/root/ats")

# ---------- 1. restore repo-tree shadow evidence from pre-mirror commit ----------
shadow_files = ["shadow_journal.jsonl", "shadow_pnl_curve.csv", "shadow_summary.json",
                "shadow_track_record.json", "signals_inbox.jsonl", "emitted.json"]
for f in shadow_files:
    p = ATS / "data/forward/shadow" / f
    r = subprocess.run(["git", "-C", str(ATS), "show",
                        "2e19eef:data/forward/shadow/" + f],
                       capture_output=True)
    if r.returncode != 0:
        print("RESTORE-SKIP %s (%s)" % (f, r.stderr.decode()[:60]))
        continue
    p.write_bytes(r.stdout)
    print("RESTORED %s (%d bytes)" % (f, len(r.stdout)))

# ---------- 2. pusher mirror v2 ----------
psh = ATS / "scripts/v14_pusher.py"
src = psh.read_text()
if "def mirror_state_v2()" not in src:
    # whitelist += trades ledgers (owner word TE1: per-trade ledgers via GitHub;
    # V1 contract amendment disclosed: 100KB npz ledgers, NOT raw bars)
    a_wl = '    "data/forward/audit/",\n]'
    assert src.count(a_wl) == 1, "wl anchor"
    src = src.replace(a_wl, '''    "data/forward/audit/",
    # v46 TE1 (owner words PHASE 3T 2026-12-23): FULL per-trade ledgers via
    # GitHub; V1 amendment DISCLOSED: trades npz ledgers are ~100KB total
    # (per-cell R-series, NOT raw bars - bars stay VPS-local per V1).
    "data/forward/trades/",
]''')
    # replace mirror_state with v2 (mtime guard + append-sync)
    a_fn = src.index("def mirror_state()")
    a_end = src.index("\n\n\ndef stage_and_commit")
    old_fn = src[a_fn:a_end]
    new_fn = '''def _append_sync(src_f: pathlib.Path, dst_f: pathlib.Path) -> str:
    """Append-only sync for jsonl ledgers: if dst is a byte-prefix of src,
    append only the tail (52MB cells_v14.jsonl => ~150KB per cycle)."""
    import hashlib
    dsize = dst_f.stat().st_size
    ssize = src_f.stat().st_size
    if dsize > ssize:
        return "stale-src"
    h = hashlib.sha256()
    with open(src_f, "rb") as fh:
        left = dsize
        while left:
            chunk = fh.read(min(1 << 16, left))
            if not chunk:
                return "stale-src"
            h.update(chunk)
            left -= len(chunk)
    hd = hashlib.sha256(dst_f.read_bytes()).hexdigest()
    if h.hexdigest() != hd:
        return "diverged"
    with open(src_f, "rb") as fh:
        fh.seek(dsize)
        with open(dst_f, "ab") as out:
            while True:
                chunk = fh.read(1 << 20)
                if not chunk:
                    break
                out.write(chunk)
    return "appended %d bytes" % (ssize - dsize)


def mirror_state() -> int:
    """v46 R107/R51 mirror v2 (mtime-guarded): copy whitelisted forward
    artifacts from the device state tree (/root/forward_state/data/forward)
    into the repo tree before staging. v2 DISCLOSED fixes: (D1) copy ONLY when
    the state-tree source is STRICTLY NEWER than the repo-tree destination -
    commit 279f8ab let the stale state-tree shadow journal (853 lines,
    2026-12-22T18:07Z) overwrite the fresher repo-tree journal (1277 lines,
    actively written by the shadow engine at /root/ats); evidence restored
    from git history (2e19eef) and guarded. (D2) append-only jsonl ledgers
    (cells_v14.jsonl 52MB) sync by tail-append, not full rewrite."""
    n = 0
    skipped = 0
    for w in WHITELIST:
        src_f = STATE_ROOT / w
        dst_f = ROOT / w
        if src_f.is_dir():
            for sf in sorted(src_f.rglob("*")):
                if not sf.is_file():
                    continue
                df = dst_f / sf.relative_to(src_f)
                df.parent.mkdir(parents=True, exist_ok=True)
                try:
                    if df.exists() and sf.stat().st_mtime <= df.stat().st_mtime:
                        skipped += 1
                        continue
                    if df.exists() and df.read_bytes() == sf.read_bytes():
                        skipped += 1
                        continue
                    df.write_bytes(sf.read_bytes())
                    n += 1
                except OSError as exc:
                    log("mirror error %s: %s" % (sf.name, exc))
        elif src_f.is_file():
            dst_f.parent.mkdir(parents=True, exist_ok=True)
            try:
                smt = src_f.stat().st_mtime
                if dst_f.exists():
                    dmt = dst_f.stat().st_mtime
                    if smt <= dmt:
                        skipped += 1
                        continue
                    if (dst_f.suffix == ".jsonl" and dst_f.stat().st_size > 0
                            and src_f.stat().st_size >= dst_f.stat().st_size):
                        res = _append_sync(src_f, dst_f)
                        if res.startswith("appended"):
                            n += 1
                            log("v46 mirror append-sync %s: %s" % (w, res))
                        else:
                            skipped += 1
                        continue
                if dst_f.exists() and dst_f.read_bytes() == src_f.read_bytes():
                    skipped += 1
                    continue
                dst_f.write_bytes(src_f.read_bytes())
                n += 1
            except OSError as exc:
                log("mirror error %s: %s" % (src_f.name, exc))
    if n:
        log("v46 R107 mirror v2: %d artifact(s) synced (%d skipped as stale/"
            "identical) from %s" % (n, skipped, STATE_ROOT / "data" / "forward"))
    return n
'''
    src = src[:a_fn] + new_fn + src[a_end:]
    psh.write_text(src)
    print("pusher: mirror v2 installed")
else:
    print("pusher: mirror v2 already present")
py_compile.compile(str(psh), doraise=True)
print("pusher py_compile OK")

# ---------- 3. gitignore amendment (trades ledgers only) ----------
gi = ATS / ".gitignore"
gsrc = gi.read_text()
if "data/forward/trades/" in gsrc:
    out = []
    for ln in gsrc.splitlines():
        if ln.strip() == "data/forward/trades/":
            out.append("# v46 TE1 (owner word 2026-12-23): trades LEDGERS now mirrored "
                       "(~100KB npz R-series); raw bars stay VPS-local per V1")
        else:
            out.append(ln)
    gi.write_text("\n".join(out) + "\n")
    print("gitignore: trades ignore removed (bars untouched)")
print("PATCH_V2_OK")
