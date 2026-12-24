#!/usr/bin/env python3
"""v51.1 YF1 Track AT shared state module (parity by construction).
vol_state(s, ts) -> (state, fresh) — WH1 semantics VERBATIM:
state = vol_pct_rank tercile (realized-vol 20-bar percentile rank, 250 window);
fresh = the h1 state bar closed at/before 2h before entry ts (<=2h = fresh).
None pair = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""
import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers


def vol_state(s, ts):
    if s is None or s.get("n", 0) < 30:
        return None, None
    j = fidx_bisect(s["ts"], ts, DUR["h1"])
    if j < 5:
        return None, None
    v = s["_ind"]["vol_pct_rank"][j]
    if not np.isfinite(v):
        return None, None
    st = "vol_lo" if v < 0.33 else ("vol_mid" if v < 0.66 else "vol_hi")
    fr = "fresh" if (int(s["ts"][j]) >= ts - 2 * 3600) else "stale"
    return st, fr
