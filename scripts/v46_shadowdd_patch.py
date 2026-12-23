#!/usr/bin/env python3
"""v46 SHADOW_DD live-record patch (device): kill-switch reads BOTH the state-tree
shadow record AND the LIVE repo-tree record the shadow engine actively writes; fires
on the WORSE. DISCLOSED: pre-v46 only the state-tree copy was read - a 2026-12-22
leftover (stale; the live journal location is /root/ats/data/forward/shadow/), which
understated shadow DD. R52/R96 evidence lives in the live record."""
import pathlib, py_compile

p = pathlib.Path("/root/ats/scripts/v45_kill_switch.py")
src = p.read_text()
if "LIVE repo-tree record" in src:
    print("already patched (skip)")
else:
    old = '''    # SHADOW_DD
    shadow_rec = fwd / "shadow" / "shadow_track_record.json"
    if shadow_rec.exists():
        try:
            rec = json.loads(shadow_rec.read_text())
            dd = rec.get("max_dd_pct")
            if isinstance(dd, (int, float)) and dd >= SHADOW_DD_TRIGGER:
                fired.append({"trigger": "SHADOW_DD",
                              "reason": "shadow max_dd_pct %.4f >= %.1f"
                                        % (dd, SHADOW_DD_TRIGGER)})
        except ValueError:
            pass  # corrupt shadow record -> skip trigger (honest; logged by caller)'''
    assert src.count(old) == 1, "SHADOW_DD block not found verbatim"
    new = '''    # SHADOW_DD (v46: evaluate BOTH the state-tree record AND the LIVE repo-tree
    # record the shadow engine actively writes (/root/ats/data/forward/shadow/);
    # fire on the WORSE. DISCLOSED verbatim: pre-v46 only the state-tree copy was
    # read - a 2026-12-22 leftover (stale since the live journal location is the
    # repo tree, see v46 MIRROR_INTEGRITY doc D1), which understated shadow DD.
    # R52/R96 evidence lives in the live record; no bar movement (15.0 UNCHANGED).)
    for _shadow_sp in (fwd / "shadow" / "shadow_track_record.json",
                       pathlib.Path("/root/ats/data/forward/shadow/"
                                    "shadow_track_record.json")):
        if _shadow_sp.exists():
            try:
                rec = json.loads(_shadow_sp.read_text())
                dd = rec.get("max_dd_pct")
                if isinstance(dd, (int, float)) and dd >= SHADOW_DD_TRIGGER:
                    fired.append({"trigger": "SHADOW_DD",
                                  "reason": "shadow max_dd_pct %.4f >= %.1f (%s)"
                                            % (dd, SHADOW_DD_TRIGGER, _sp)})
            except ValueError:
                pass  # corrupt shadow record -> skip trigger (honest; logged)'''
    src = src.replace(old, new)
    p.write_text(src)
    print("SHADOW_DD live-record patch applied")
py_compile.compile(str(p), doraise=True)
print("py_compile OK")
print("PATCH_OK")
