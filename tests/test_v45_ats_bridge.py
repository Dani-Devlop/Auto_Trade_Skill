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
