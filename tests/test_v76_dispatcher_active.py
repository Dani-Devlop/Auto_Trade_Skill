"""v76 SE0 pin: dispatcher-active contract (R302).
Dispatcher is ACTIVE only when state file shows: enabled, max_lot<=0.01, demo-only,
safeguards (daily-loss 3% / circuit-breaker / fat-finger / idempotent), PID alive is
checked at runtime (not here); this pin covers the state contract fields.
"""
import os, json, glob

DISPATCHER_STATE_CANDIDATES = [
    "/root/forward_state/dispatcher_state.json",
    "/root/forward_state/v76_dispatcher_state.json",
    "/root/forward_state/v75_dispatcher_state.json",
]


def _find_state():
    for p in DISPATCHER_STATE_CANDIDATES:
        if os.path.exists(p):
            return p
    hits = glob.glob("/root/forward_state/*dispatcher*")
    if hits:
        return hits[0]
    return None


def test_dispatcher_state_exists():
    assert _find_state() is not None, "dispatcher state file missing - dispatcher not activated (R302)"


def test_dispatcher_contract():
    p = _find_state()
    if p is None:
        import pytest
        pytest.fail("no dispatcher state")
    with open(p) as f:
        st = json.load(f)
    assert st.get("enabled") is True or st.get("active") is True
    max_lot = st.get("max_lot", st.get("max_volume", 0))
    assert float(max_lot) <= 0.01, "max lot must be <= 0.01 (demo tiny-size)"
    mode = str(st.get("mode", st.get("env", "demo"))).lower()
    assert mode != "live", "LIVE forbidden without owner word (rc=7 lock)"
    sg = st.get("safeguards", {})
    # safeguards may be flat dict or nested; require the four keys somewhere
    flat = json.dumps(st).lower()
    for k in ("daily_loss", "circuit", "fat_finger", "idempotent"):
        assert k.replace("_", "") in flat.replace("_", "").replace("-", ""), \
            "safeguard %s missing from dispatcher state" % k
