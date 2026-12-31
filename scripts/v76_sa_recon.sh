#!/bin/sh
# v76 SA0-SA3 full recon — READ-ONLY. Exact device paths/verbs from repo HEAD.
echo "=== [T] time/uptime ==="
date -u; uptime
echo
echo "=== [S] supervisord programs ==="
supervisorctl status 2>/dev/null || echo "supervisorctl unavailable"
echo
echo "=== [P] pipeline processes (bracket-trick) ==="
ps w | grep -E "[p]ipeline_loop|[v]701_forward_engine|[v]70_watch|[v]70_dispatcher|[v]45_sa3_quote_poller|[v]45_shadow_engine|[v]14_collector|[f]orward_execution|[v]75_watchdog|[v]75_mine_chain|[v]73_" | head -25
echo
echo "=== [H] heartbeat age ==="
if [ -f /root/forward_state/heartbeat ]; then
  echo "heartbeat mtime: $(date -u -r /root/forward_state/heartbeat '+%F %T')Z age=$(( $(date -u +%s) - $(stat -c %Y /root/forward_state/heartbeat) ))s"
  cat /root/forward_state/heartbeat
else
  echo "NO heartbeat file"
fi
echo
echo "=== [STAGE1] 15557 DATA bridge ==="
/usr/bin/python3 - <<'PYEOF'
import zmq, json, time
def zreq(port, obj, tmo=8000):
    ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, tmo); s.setsockopt(zmq.SNDTIMEO, tmo)
    s.connect("tcp://127.0.0.1:%d" % port)
    s.send(json.dumps(obj, separators=(",", ":")).encode())
    r = json.loads(s.recv().decode("utf-8", "replace"))
    s.close(); ctx.term()
    return r
try:
    r = zreq(15557, {"action": "PING"})
    print("15557 PING:", json.dumps(r)[:220])
except Exception as e:
    print("15557 PING FAIL:", type(e).__name__, e)
for sym in ("USDJPY", "XAUUSD"):
    try:
        r = zreq(15557, {"action": "SYMBOLINFO", "symbol": sym})
        d = r.get("data", r)
        print("SYMBOLINFO %s: bid=%s ask=%s spread_med=%s point=%s err=%s" % (
            sym, d.get("bid"), d.get("ask"), d.get("spread_median_price"), d.get("point"), r.get("error")))
        m = zreq(15557, {"action": "M1", "symbol": sym, "count": 3})
        bars = m.get("bars") or []
        if bars:
            last_ts = int(bars[-1][0]) + int(m.get("server_gmt_offset_s") or 0)
            age = time.time() - last_ts
            print("M1 %s: n=%d last_bar_age=%.0fs off=%s" % (sym, len(bars), age, m.get("server_gmt_offset_s")))
        else:
            print("M1 %s: NO BARS err=%s" % (sym, m.get("error")))
    except Exception as e:
        print("%s FAIL: %s %s" % (sym, type(e).__name__, e))
PYEOF
echo
echo "--- wire files (stage1 collector evidence):"
ls -lt /root/forward_state/data/forward/broker/wire/ 2>/dev/null | head -18
for f in /root/forward_state/data/forward/broker/wire/M1_*.csv; do
  [ -f "$f" ] || continue
  L=$(tail -1 "$f" 2>/dev/null); TS=$(echo "$L" | cut -d, -f1)
  AGE=$(( $(date -u +%s) - ${TS:-0} ))
  echo "$(basename $f): last_ts=$TS age=${AGE}s rows=$(wc -l < $f)"
done 2>/dev/null | head -16
echo "--- spread snapshots tail:"
tail -2 /root/forward_state/data/forward/broker/broker_spread_snapshots.jsonl 2>/dev/null || echo "none"
echo
echo "=== [STAGE2] engine ==="
if [ -f /root/forward_state/v70_dispatch/engine_state.json ]; then
  /usr/bin/python3 -c "
import json
st = json.load(open('/root/forward_state/v70_dispatch/engine_state.json'))
print('cycles:', st.get('cycles'), 'last_cycle_utc:', st.get('last_cycle_utc'))
print('last_summary:', json.dumps(st.get('last_summary'))[:400])
ls = st.get('last_sources') or {}
br = {k: v.get('bridge', 0) for k, v in ls.items() if isinstance(v, dict) and v.get('bridge')}
print('last_sources with bridge>0:', json.dumps(br)[:300])
print('last_emitted_ts keys:', len(st.get('last_emitted_ts') or {}))
"
else echo "engine_state.json MISSING"; fi
echo "--- engine_emitted:"
cat /root/forward_state/v70_dispatch/engine_emitted.json 2>/dev/null | head -c 300; echo
echo "--- engine inboxes:"
for f in /root/forward_state/v70_dispatch/engine_inbox.jsonl /root/forward_state/data/forward/shadow/signals_inbox.jsonl; do
  [ -f "$f" ] && echo "$f: $(wc -l < $f) lines, mtime $(date -u -r $f '+%T')Z, tail:" && tail -2 "$f"
done
echo "--- engine log tail:"
tail -6 /root/forward_state/logs/v702_engine.log 2>/dev/null || echo "no v702_engine.log"
echo
echo "=== [STAGE3] dispatcher ==="
if [ -f /root/forward_state/v70_dispatch/state.json ]; then
  /usr/bin/python3 -c "
import json
st = json.load(open('/root/forward_state/v70_dispatch/state.json'))
print('cursor_offsets:', json.dumps(st.get('cursor_offsets'))[:200])
print('dispatched:', len(st.get('dispatched') or []))
print('orders_today:', st.get('orders_today'))
print('open_positions:', len(st.get('open_positions') or []))
"
else echo "dispatcher state.json MISSING"; fi
echo "--- decisions.jsonl: $(wc -l < /root/forward_state/v70_dispatch/decisions.jsonl 2>/dev/null || echo 0) lines, tail 8:"
tail -8 /root/forward_state/v70_dispatch/decisions.jsonl 2>/dev/null
echo "--- today event counts:"
/usr/bin/python3 -c "
import json, collections
c = collections.Counter(); sk = collections.Counter()
try:
    for ln in open('/root/forward_state/v70_dispatch/decisions.jsonl'):
        try: o = json.loads(ln)
        except Exception: continue
        if str(o.get('utc','')).startswith('2026-12-31'):
            ev = o.get('event','?'); c[ev] += 1
            if ev == 'SKIP': sk[str(o.get('reason','?')).split('(')[0]] += 1
    print('today events:', dict(c)); print('today skip reasons:', dict(sk))
except FileNotFoundError: print('no decisions file')
"
echo "--- tg_queue: $(wc -l < /root/forward_state/v70_dispatch/tg_queue.jsonl 2>/dev/null || echo 0) lines"
tail -3 /root/forward_state/v70_dispatch/tg_queue.jsonl 2>/dev/null
echo
echo "=== [STAGE4] 15558 ORDER bridge ==="
/usr/bin/python3 - <<'PYEOF'
import zmq, json
def zreq(port, obj, tmo=8000):
    ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, tmo); s.setsockopt(zmq.SNDTIMEO, tmo)
    s.connect("tcp://127.0.0.1:%d" % port)
    s.send(json.dumps(obj, separators=(",", ":")).encode())
    r = json.loads(s.recv().decode("utf-8", "replace"))
    s.close(); ctx.term()
    return r
try:
    r = zreq(15558, {"action": "PING"})
    print("15558 PING:", json.dumps(r)[:300])
except Exception as e:
    print("15558 PING FAIL:", type(e).__name__, e)
try:
    r = zreq(15558, {"action": "ACCOUNT"})
    print("15558 ACCOUNT:", json.dumps(r)[:300])
except Exception as e:
    print("15558 ACCOUNT FAIL:", type(e).__name__, e)
try:
    r = zreq(15558, {"action": "POSITIONS"})
    print("15558 POSITIONS:", json.dumps(r)[:300])
except Exception as e:
    print("15558 POSITIONS FAIL:", type(e).__name__, e)
PYEOF
echo
echo "=== [STAGE5] fills/deals ==="
echo "--- ladder_counters.json:"; cat /root/forward_state/ladder_counters.json 2>/dev/null || echo missing
echo "--- counters.json forward_demo_trades + track_b lines:"
/usr/bin/python3 -c "
import json
c = json.load(open('/root/forward_state/counters.json'))
for k in ('forward_demo_trades','forward_start_utc','version','track_b_status'):
    print(k, '=', c.get(k))
" 2>/dev/null || echo "counters.json unreadable"
echo "--- decisions ORDER_PLACED all-time:"
grep -c '"event": "ORDER_PLACED"' /root/forward_state/v70_dispatch/decisions.jsonl 2>/dev/null || echo 0
grep -c '"event": "PAPER_EXIT"' /root/forward_state/v70_dispatch/decisions.jsonl 2>/dev/null || echo 0
echo "--- v73 paper fills:"; tail -2 /root/forward_state/v73_paper_fills.jsonl 2>/dev/null || echo missing
echo
echo "=== [L] logs inventory (newest 15) ==="
ls -lt /root/forward_state/logs/ 2>/dev/null | head -16
echo
echo "=== [M] mt5 tier ==="
cat /root/forward_state/v75_mt5_tier.json 2>/dev/null || echo "tier file missing"
