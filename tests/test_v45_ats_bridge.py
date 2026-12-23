#!/usr/bin/env python3
"""PHASE 3S (v45) SA0 pins for mt5/ATS_Bridge.mq5 (R104).

Pins provenance (repo+phase header), the read-only action surface, ZMQ REP
wire on 15557, closed-M1 wire semantics, SYMBOLINFO median-spread feed, the
spec doc, the R106 round-trip client's read-only action set, and the
untouched file-IPC fallback EA (mt5/AgentBridge.mq5).

Comment stripping is string-aware (a naive "//" regex would eat "tcp://"
inside string literals); identifier scans run on comment+string-stripped
code, while action-literal scans run on comment-stripped (strings intact)
code.
"""
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[1]
EA = REPO / "mt5" / "ATS_Bridge.mq5"
SPEC = REPO / "docs" / "bridge" / "ats_bridge_protocol_v45.md"
RT_CLIENT = REPO / "scripts" / "bridge" / "ats_bridge_rt_test.py"
FILEIPC_EA = REPO / "mt5" / "AgentBridge.mq5"

ALLOWED_ACTIONS = ("PING", "ACCOUNT", "BALANCE", "LISTSYMBOLS", "SYMBOLINFO", "M1")
ORDER_TOKENS = (
    "OrderSend",
    "OrderClose",
    "CTrade",
    "Trade.mqh",
    "PositionsTotal",
    "OrdersTotal",
    "HistorySelect",
)


def _read(p):
    return p.read_text(encoding="utf-8", errors="replace")


def _strip_comments(src: str) -> str:
    """String-aware comment stripper: never cuts inside "..." literals."""
    out = []
    i, n = 0, len(src)
    in_str = False
    while i < n:
        c = src[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(src[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            out.append(c)
            i += 1
            continue
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            i += 2
            while i + 1 < n and not (src[i] == "*" and src[i + 1] == "/"):
                i += 1
            i += 2
            continue
        out.append(c)
        i += 1
    return "".join(out)


def _strip_strings(src: str) -> str:
    return re.sub(r'"(?:[^"\\]|\\.)*"', '""', src)


def _ea_comment_stripped() -> str:
    return _strip_comments(_read(EA))


def _ea_code_only() -> str:
    return _strip_strings(_ea_comment_stripped())


def test_files_exist():
    for p in (EA, SPEC, RT_CLIENT, FILEIPC_EA):
        assert p.exists(), f"missing {p}"


def test_header_provenance_repo_and_phase():
    head = _read(EA)[:2500]
    assert "Auto_Trade_Skill" in head, "EA header must name the repo (R104)"
    assert "PHASE 3S" in head, "EA header must name the phase (R104)"
    assert "Dani-Devlop" in head


def test_no_order_code_paths():
    code = _ea_code_only()  # comments AND string literals stripped
    for tok in ORDER_TOKENS:
        assert tok not in code, f"forbidden order token in EA code: {tok}"
    # no TRADE/order action handler anywhere (string literals intact scan)
    code_str = _ea_comment_stripped()
    assert '"TRADE"' not in code_str
    assert "unknown_or_forbidden_action" in code_str


def test_zmq_rep_wire_15557():
    code = _ea_code_only()
    assert "#include <Zmq/Zmq.mqh>" in code
    assert "ZMQ_REP" in code
    assert "tcp://%s:%d" in _ea_comment_stripped()  # string-literal check
    assert "SysPort" in code and "15557" in code
    assert "bind(uri)" in code
    assert "ZmqMsg request;" in code
    assert "g_sock.recv(request, true)" in code
    assert "g_sock.send(reply, true)" in code


def test_readonly_action_surface():
    code = _ea_comment_stripped()
    for action in ALLOWED_ACTIONS:
        assert f'"{action}"' in code, f"missing action {action}"
    handlers = set(re.findall(r'action == "([A-Z0-9_]+)"', code))
    assert handlers == set(ALLOWED_ACTIONS), f"unexpected handler set: {handlers}"


def test_m1_wire_closed_bars_only():
    code = _ea_comment_stripped()  # keep format-string literals intact
    m = re.search(r"int got = CopyRates\(([^;]*?)\);", code, flags=re.S)
    assert m, "CopyRates call missing"
    call = re.sub(r"\s+", " ", m.group(1))
    assert "PERIOD_M1" in call
    assert re.search(r"PERIOD_M1,\s*1,", call), "M1 must start at shift 1 (closed bars)"
    assert "no_history" in code  # honest empty reply when history unavailable


def test_symbolinfo_median_spread_feed():
    code = _ea_comment_stripped()  # spread fields live inside format strings
    assert "CopyTicks(" in code
    assert "ArraySort(" in code
    assert "spread_median_points" in code
    assert "spread_median_price" in code
    assert "median_fallback" in code
    assert "SYMBOL_SPREAD" in code  # disclosed fallback path


def test_spec_doc_content():
    spec = _read(SPEC)
    for tok in (
        "15557",
        "ZMQ_REP",
        "libzmq.dll",
        "libsodium.dll",
        "spread_median_points",
        "ATS_Bridge.mq5",
        "Auto_Trade_Skill",
        "PHASE 3S",
        "R104",
        "R105",
        "R106",
        "WAITING_FOR_EA",
        "AgentBridge.mq5",
    ):
        assert tok in spec, f"spec doc missing token: {tok}"
    assert "no `OrderSend`" in spec  # explicit no-order-code statement


def test_rt_client_sends_only_allowed_actions():
    src = _read(RT_CLIENT)
    sent = set(re.findall(r'"action"\s*:\s*"([A-Z0-9_]+)"', src))
    assert sent == set(ALLOWED_ACTIONS), f"rt client action set wrong: {sent}"
    for tok in ("TRADE", "ORDER"):
        assert tok not in sent
    assert "ALLOWED_ACTIONS" in src
    assert "15557" in src  # defaults match the protocol


def test_file_ipc_fallback_ea_untouched():
    src = _read(FILEIPC_EA)
    assert "AgentBridge" in src
    assert "file-ipc" in src.lower()
    assert "Zmq.mqh" not in src  # it stays the separate file-IPC fallback


# ---- SA1 vendor provenance (mt5/vendor/) ----
VENDOR = REPO / "mt5" / "vendor"
VENDOR_ORIG = VENDOR / "Zmq_original_may2025"
VENDOR_PATCHED = VENDOR / "Zmq_patched_v45"
VENDOR_NAMES = (
    "AtomicCounter.mqh", "Context.mqh", "Errno.mqh", "Socket.mqh",
    "SocketOptions.mqh", "Z85.mqh", "Zmq.mqh", "ZmqMsg.mqh",
)
# pinned original sha256s (image Include/Zmq snapshot 2026-12-23 00:10Z)
ORIGINAL_SHAS = {
    "AtomicCounter.mqh": "4700603a1e026ad9ab5d8641519778f253c642683e3aa1cc4c6d4a0cdfbfa38d",
    "Context.mqh": "ea13630a0612c8f66ef2ba3490008415652ffdcf195ddf67538f97e44f38d65d",
    "Errno.mqh": "01d5921b4d01b504c9656398afb5fa9f8be9e7bf96d0c9ed0e85143d0952d737",
    "Socket.mqh": "e96abefc6c94c6f5e396374da1bd057012604ddf693f9c8f73afe279f7944b46",
    "SocketOptions.mqh": "3a6a0ab3b5f3f1cbc8db3bf7a42b1b006a8df68176389b92e9e4ee1c6a84d55e",
    "Z85.mqh": "c77e943561028afd3ba28255f55c7bcbeee5f903252faac54e99b00e92839886",
    "Zmq.mqh": "f50da9ab0b829636c5b39da73c39b9458c66c6a5dedb4b26eda90d035a317e5d",
    "ZmqMsg.mqh": "5cbd0f4b932bf3ce8f1a5b8bdc86f9d1634e155bb2e05b818fad57973e82fade",
}


def test_vendor_trees_exist_with_pinned_originals():
    import hashlib
    assert (VENDOR / "README.md").exists()
    for name in VENDOR_NAMES:
        orig = VENDOR_ORIG / name
        assert orig.exists(), f"missing original {name}"
        h = hashlib.sha256(orig.read_bytes()).hexdigest()
        assert h == ORIGINAL_SHAS[name], f"original {name} sha drift: {h}"
        assert (VENDOR_PATCHED / name).exists(), f"missing patched {name}"


def test_vendor_patch_is_char_to_uchar_only():
    import re as _re
    import hashlib as _h
    # every patched file differs from the original ONLY by the documented
    # char->uchar replacements (byte-level check on a char/uchar-erased copy)
    def erase(b):
        b = b.replace(b"const uchar &", b"const X &").replace(b"const char &", b"const X &")
        b = _re.sub(rb"(?<![u])char (arr|buf|str)\[\];", b"X Y[];", b)
        b = _re.sub(rb"uchar (arr|buf|str)\[\];", b"X Y[];", b)
        b = _re.sub(rb"(?<![u])char &", b"X &", b)
        b = _re.sub(rb"uchar &", b"X &", b)
        return b
    for name in ("Socket.mqh", "ZmqMsg.mqh", "SocketOptions.mqh", "Zmq.mqh", "Z85.mqh"):
        o = (VENDOR_ORIG / name).read_bytes()
        p_raw = (VENDOR_PATCHED / name).read_bytes()
        if name == "Zmq.mqh":
            # original + patched are both UTF-16LE with BOM (encoding preserved)
            assert p_raw[:2] == b"\xff\xfe", "patched Zmq.mqh must stay UTF-16LE BOM"
            o = o.decode("utf-16").encode("utf-8")
            p = p_raw.decode("utf-16").encode("utf-8")
        else:
            p = p_raw
        assert erase(o) == erase(p), f"{name}: non-char/uchar content drift!"
        assert o != p, f"{name}: patched file identical to original"
    # patched headers carry zero remnants
    for name in ("Socket.mqh", "ZmqMsg.mqh", "SocketOptions.mqh", "Zmq.mqh", "Z85.mqh"):
        raw = (VENDOR_PATCHED / name).read_bytes()
        if name == "Zmq.mqh":
            raw = raw.decode("utf-16").encode("utf-8")
        assert not _re.search(rb"const char &", raw), name
        assert not _re.search(rb"(?<![u])char (arr|buf|str)\[\];", raw), name
