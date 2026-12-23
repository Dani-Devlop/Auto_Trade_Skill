#!/usr/bin/env python3
"""v46 patch applier (device-side): executor retirement post-filter + pusher state mirror.
Idempotent: skips if anchor already present. Verifies with py_compile after each edit."""
import pathlib, py_compile, sys

ATS = pathlib.Path("/root/ats/scripts")
OWNER_WORDS = ('KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections '
               'verbatim; KEEP BAR)')

# ---------- 1. executor: R107 retirement post-filter ----------
exe = ATS / "v14_executor.py"
src = exe.read_text()
if "v46 R107: cell %s RETIRED" in src:
    print("executor: R107 filter already present (skip)")
else:
    anchor = "    return scens, meta"
    assert src.count(anchor) == 1, "anchor not unique: %d" % src.count(anchor)
    block = '''    # v46 R107 (owner words PHASE 3T 2026-12-23, verbatim: "KILL-SWITCH CLEAR
    # PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"):
    # retirements.json applies to EVERY track - any list-valued key excludes
    # those cells from selection (counters frozen, never rewritten;
    # never_summed intact; no bar movement; no other cell touched). C cells
    # are skipped inline above (v44 R99); A cells via retired_a; this
    # post-filter covers every other track loop so the clear STICKS across
    # restarts (R107). Order-preserving; meta lists kept in sync.
    if retired_all:
        _retired_selected = sorted({s["id"] for s in scens
                                    if s["id"] in retired_all})
        if _retired_selected:
            scens = [s for s in scens if s["id"] not in retired_all]
            for _tk in meta:
                if isinstance(meta.get(_tk), list):
                    meta[_tk] = [x for x in meta[_tk]
                                 if x not in retired_all]
            for _sid in _retired_selected:
                log("v46 R107: cell %s RETIRED per owner-worded DD-breach "
                    "rejection (retirements.json; counters frozen, not "
                    "rewritten) - NOT selected" % _sid)
    return scens, meta'''
    src = src.replace(anchor, block)
    exe.write_text(src)
    print("executor: R107 filter inserted")
py_compile.compile(str(exe), doraise=True)
print("executor: py_compile OK")

# ---------- 2. pusher: state mirror + whitelist ----------
psh = ATS / "v14_pusher.py"
src = psh.read_text()
if "def mirror_state()" in src:
    print("pusher: mirror_state already present (skip)")
else:
    a1 = 'FWD = ROOT / "data" / "forward"'
    assert src.count(a1) == 1
    src = src.replace(a1, a1 + '\nSTATE_ROOT = pathlib.Path("/root/forward_state")'
                      '  # v46 R107: device state tree (source of truth for mirrors)')
    a2 = '''    "data/forward/shadow/emitted.json",
    "data/forward/shadow/validation/",
]'''
    assert src.count(a2) == 1, "whitelist anchor not found"
    src = src.replace(a2, '''    "data/forward/shadow/emitted.json",
    "data/forward/shadow/validation/",
    # v46 R107 (owner words PHASE 3T 2026-12-23): retirements.json MUST persist
    # device-side AND be mirrored to GitHub (owner diagnosis: "RA3 clear didn't
    # stick because retirements.json never persisted device-side"); kill-switch
    # state + audit ledger mirrored for verbatim transparency (R51).
    "data/forward/retirements.json",
    "data/forward/kill_switch_state.json",
    "data/forward/audit/",
]''')
    a3 = "def stage_and_commit() -> tuple[bool, str]:"
    assert src.count(a3) == 1
    mirror_fn = '''def mirror_state() -> int:
    """v46 R107/R51 mirror: copy whitelisted forward artifacts from the device
    state tree (/root/forward_state/data/forward) into the repo tree before
    staging. DISCLOSED verbatim: the repo-tree mirror for counters.json,
    cells_v14.jsonl, manifest.json, checkpoints.json, backfill_log.jsonl,
    reports/ and audit/ went stale at 2026-12-18T10:37Z (last fresh commit
    36fc278) when the deployment moved state to /root/forward_state while the
    pusher staged only the repo tree; shadow/broker writers updated the repo
    tree directly, so only those reached GitHub. This step restores the
    intended state mirror (copy-only; never rewrites device state; byte-
    identical files skipped)."""
    n = 0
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
                    if df.exists() and df.read_bytes() == sf.read_bytes():
                        continue
                    df.write_bytes(sf.read_bytes())
                    n += 1
                except OSError as exc:
                    log("mirror error %s: %s" % (sf.name, exc))
        elif src_f.is_file():
            dst_f.parent.mkdir(parents=True, exist_ok=True)
            try:
                if dst_f.exists() and dst_f.read_bytes() == src_f.read_bytes():
                    continue
                dst_f.write_bytes(src_f.read_bytes())
                n += 1
            except OSError as exc:
                log("mirror error %s: %s" % (src_f.name, exc))
    if n:
        log("v46 R107 mirror: %d state artifact(s) synced from %s"
            % (n, STATE_ROOT / "data" / "forward"))
    return n


'''
    src = src.replace(a3, mirror_fn + a3)
    a4 = "            else:\n                did, out = stage_and_commit()"
    assert src.count(a4) == 1, "main-loop anchor not found"
    src = src.replace(a4, "            else:\n"
                          "                mirror_state()  # v46 R107: state->repo mirror before staging\n"
                          "                did, out = stage_and_commit()")
    psh.write_text(src)
    print("pusher: mirror_state + whitelist + main-loop call inserted")
py_compile.compile(str(psh), doraise=True)
print("pusher: py_compile OK")
print("PATCH_OK")
