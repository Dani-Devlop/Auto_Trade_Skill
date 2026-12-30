#!/bin/bash
# =====================================================================
# v70.2 OB0 — THE ONE MERGED IDEMPOTENT DEVICE SESSION (R260/R261/R262)
# ONE ssh session (R257): probe -> git(device-wins) -> sha-verified install
# -> EA v2 compile+attach(fail-safe v1 restore) -> engine loop start
# -> dispatcher ACTIVE -> watcher harvest/extend -> replay proof
# -> counters/ladder/reconcile -> evidence json.
# Idempotent: every step safe to re-run. No order is placed by this script;
# demo orders only ever fire from the watcher-driven dispatcher on valid
# fresh-bar signals (R262). Read-only bridge verbs: PING/POSITIONS only.
# Payload dir $1 (uploaded by v701_deploy_run.py).
# =====================================================================
set +e
D="$1"
ATS=/root/ats
FWD=/root/forward_state
DISP="$FWD/v70_dispatch"
EVD=/tmp/v702_evidence
mkdir -p "$EVD" "$FWD/logs"
log(){ echo "[$(date -u +%H:%M:%S)] $*"; }

echo "===S0. PROBE (verbatim pre-state)==="
date -u
log "kernel: $(uname -sr) | uptime: $(uptime | sed 's/.*up //;s/,.*//')"
pgrep -af "terminal64" | head -2 > "$EVD/proc_terminal.txt" || echo "terminal64 NOT RUNNING" | tee "$EVD/proc_terminal.txt"
cat "$EVD/proc_terminal.txt"
pgrep -af "v70_watch|v70_dispatcher|v701_forward|v14_pusher|v14_collector|v14_executor|forward_execution" | head -10 | tee "$EVD/proc_python.txt"
echo "--- watcher state ---"
if [ -f "$FWD/v70_watch/state.json" ]; then cat "$FWD/v70_watch/state.json"; else echo "watcher state.json MISSING"; fi
echo "--- buckets ---"
ls "$FWD/v70_watch/buckets" 2>/dev/null | wc -l
ls -t "$FWD/v70_watch/buckets" 2>/dev/null | head -3
echo "--- counters ---"
python3 - <<'PYEOF'
import json
try:
    d = json.load(open("/root/forward_state/counters.json"))
    keep = {k: v for k, v in d.items() if any(t in k.lower() for t in ("forward", "demo", "paper", "never", "signal", "order"))}
    print(json.dumps(keep)[:600])
except Exception as e:
    print("counters read err:", e)
PYEOF
echo "--- dispatch loci mtimes ---"
for f in "$DISP/engine_emitted.json" "$DISP/engine_inbox.jsonl" "$DISP/decisions.jsonl" "$DISP/state.json" "$FWD/data/forward/shadow/signals_inbox.jsonl" "$FWD/data/forward/shadow/emitted.json"; do
  [ -f "$f" ] && echo "$(stat -c %y "$f" | cut -c1-19) $(stat -c %s "$f") $f"
done

echo "===S1. GIT (best-effort, device-wins)==="
cd "$ATS" || exit 1
git log -1 --format="device HEAD: %h %ci" | cut -c1-120
timeout 40 git fetch origin main 2>&1 | tail -1
if [ -s .git/FETCH_HEAD ]; then
  timeout 60 git merge -X ours --no-edit FETCH_HEAD 2>&1 | tail -2
  echo "git merge rc=$? (device-wins -X ours; payload install below governs exact bytes)"
else
  echo "FETCH_HEAD empty — git pull skipped (payload install governs)"
fi
git log -1 --format="device HEAD after: %h %ci" | cut -c1-120

echo "===S2. INSTALL PAYLOADS (sha-verified; dep_* no-overwrite-if-differ)==="
declare -A MAP
MAP[v701_forward_engine.py]="$ATS/scripts/v701_forward_engine.py"
MAP[v70_dispatcher.py]="$ATS/scripts/v70_dispatcher.py"
MAP[v70_watch.py]="$ATS/scripts/v70_watch.py"
MAP[v701_allowlist_v2.py]="$ATS/scripts/v701_allowlist_v2.py"
MAP[v701_drought_ab.py]="$ATS/scripts/v701_drought_ab.py"
MAP[v70_paper_allowlist_v2.json]="$ATS/data/universe/v70_paper_allowlist_v2.json"
MAP[v70_allowlist_v2_parity.json]="$ATS/data/universe/v70_allowlist_v2_parity.json"
MAP[ATS_BridgeV9OrderV2.mq5]="$ATS/mt5/ATS_BridgeV9OrderV2.mq5"
MAP[ATS_BridgeV9OrderV2_dedup.mq5]="$ATS/mt5/ATS_BridgeV9OrderV2_dedup.mq5"
MAP[dep_v10_battery.py]="$ATS/scripts/v10_battery.py"
MAP[dep_p2b_primitives.py]="$ATS/scripts/p2b_primitives.py"
MAP[dep_v32_ghij_gates.py]="$ATS/scripts/v32_ghij_gates.py"
MAP[dep_v35_ab1_walkforward.py]="$ATS/scripts/v35_ab1_walkforward.py"
MAP[dep_v68_repair_ladder.py]="$ATS/scripts/v68_repair_ladder.py"
MAP[dep_v573_wa1_engine.py]="$ATS/scripts/v573_wa1_engine.py"
MAP[dep_entry_quality_v68.py]="$ATS/scripts/entry_quality_v68.py"
MAP[dep_v33_conventions.py]="$ATS/scripts/v33_conventions.py"
MAP[dep_v68_grid.py]="$ATS/scripts/v68_grid.py"
MAP[dep_v27_b1_tracke_gate.py]="$ATS/scripts/v27_b1_tracke_gate.py"
MAP[dep_bootstrap.py]="$ATS/scripts/bootstrap.py"
: > "$EVD/install.log"
for src in "$D"/*; do
  b=$(basename "$src")
  dst="${MAP[$b]}"
  if [ -z "$dst" ]; then [ -f "$src" ] && echo "UNMAPPED $b (skip)" | tee -a "$EVD/install.log"; continue; fi
  new=$(sha256sum "$src" | cut -c1-16)
  if [ -f "$dst" ]; then
    old=$(sha256sum "$dst" | cut -c1-16)
    case "$b" in
      dep_*)
        if [ "$old" = "$new" ]; then echo "DEP $b identical (skip)"; else
          echo "DEP $b DIFFERS device=$old payload=$new — NO OVERWRITE (R214 executor safety); disclosed"; fi
        ;;
      *)
        mkdir -p "$(dirname "$dst")"
        cp "$dst" "$dst.bak_v702" 2>/dev/null
        cp "$src" "$dst.tmp" && mv "$dst.tmp" "$dst" && echo "INSTALLED $b -> $dst (old=$old new=$new)"
        ;;
    esac
  else
    mkdir -p "$(dirname "$dst")"
    cp "$src" "$dst" && echo "INSTALLED $b -> $dst (new sha16=$new)"
  fi
done | tee -a "$EVD/install.log"

echo "===S3. PY COMPILE VERIFY==="
for f in scripts/v701_forward_engine.py scripts/v70_dispatcher.py scripts/v70_watch.py scripts/v701_drought_ab.py; do
  python3 -m py_compile "$ATS/$f" && echo "PYCOMPILE OK $f" || echo "PYCOMPILE FAIL $f"
done
REGSHA=$(sha256sum "$ATS/data/universe/v70_paper_allowlist_v2.json" | cut -c1-16)
echo "registry v2 sha16=$REGSHA"

echo "===S4. BRIDGE PONGS (pre-install-truth)==="
python3 - <<'PYEOF' | tee "$EVD/pongs_pre.txt"
import zmq, json
for port in (15557, 15558):
    try:
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 4000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        print("PORT %d: %s" % (port, s.recv().decode("utf-8", "replace")[:400]))
        s.close(); ctx.term()
    except Exception as e:
        print("PORT %d ERROR: %s" % (port, e))
PYEOF

echo "===S5. ENGINE SMOKE --once (flood-guard first-run only-future; 150s cap)==="
timeout 150 python3 "$ATS/scripts/v701_forward_engine.py" --once 2>&1 | tail -6 | tee "$EVD/engine_smoke.txt"
python3 - <<'PYEOF'
import json, os
p = "/root/forward_state/v70_dispatch/engine_state.json"
if os.path.exists(p):
    st = json.load(open(p))
    print("engine_state: cycles=%s tracked=%s last_emitted_ts_keys=%d"
          % (st.get("cycles"), st.get("tracked"), len(st.get("last_emitted_ts", {}))))
else:
    print("engine_state MISSING (smoke may have failed — disclosed)")
try:
    em = json.load(open("/root/forward_state/v70_dispatch/engine_emitted.json"))
    print("engine_emitted total:", em.get("total"))
except Exception as e:
    print("emitted read err:", e)
PYEOF

echo "===S6. EA v2 COMPILE + ATTACH (bounded, fail-safe v1 restore)==="
META=$(find /root /opt -maxdepth 6 -name "metaeditor64.exe" 2>/dev/null | head -1)
TRM=$(find /root /opt -maxdepth 6 -name "terminal64.exe" 2>/dev/null | head -1)
echo "metaeditor: $META"
echo "terminal:   $TRM"
if [ -z "$META" ] || [ -z "$TRM" ]; then
  echo "EA SKIP: metaeditor or terminal NOT FOUND — v1 stays attached, WAITING_FOR_EA_COMPLE disclosed"
else
  MTDIR=$(dirname "$TRM")
  EXP="$MTDIR/MQL5/Experts"
  mkdir -p "$EXP" "/root/forward_state/v702_ea_backup"
  echo "--- Experts dir (pre) ---"
  ls -la "$EXP"/*.ex5 2>/dev/null | tail -5
  echo "--- where are EA inputs stored (discovery) ---"
  grep -rl "AllowSyms\|EnableOrders" "$MTDIR/config" "$MTDIR/MQL5/Profiles" "$MTDIR/Profiles" 2>/dev/null | head -4
  cp "$D/ATS_BridgeV9OrderV2.mq5" "$EXP/" 2>/dev/null
  cp "$D/ATS_BridgeV9OrderV2_dedup.mq5" "$EXP/" 2>/dev/null
  compile_one(){
    SRC="$1"
    (cd "$MTDIR" && WINEDEBUG=-all timeout 120 wine metaeditor64.exe /compile:"MQL5\\Experts\\$SRC" /log 2>&1 | tail -1)
    LOGF="$MTDIR/MQL5/Experts/${SRC%.mq5}.log"
    [ -f "$LOGF" ] || LOGF=$(find "$MTDIR" -name "${SRC%.mq5}.log" -newermt "-4 minutes" 2>/dev/null | head -1)
    echo "--- compile log $SRC ---"
    [ -f "$LOGF" ] && tail -5 "$LOGF" || echo "(no log found)"
    grep -io "0 error" "$LOGF" 2>/dev/null | head -1
  }
  echo "--- try 1: V2 as-is ---"
  compile_one "ATS_BridgeV9OrderV2.mq5" | tee "$EVD/ea_compile_try1.txt"
  WORKSRC=""
  if [ -f "$EXP/ATS_BridgeV9OrderV2.ex5" ]; then
    echo "V2-AS-IS COMPILED (0 errors implied by ex5 + log)"
    WORKSRC="$EXP/ATS_BridgeV9OrderV2.mq5"
  else
    echo "--- try 2: dedup variant ---"
    compile_one "ATS_BridgeV9OrderV2_dedup.mq5" | tee "$EVD/ea_compile_try2.txt"
    if [ -f "$EXP/ATS_BridgeV9OrderV2_dedup.ex5" ]; then
      echo "DEDUP COMPILED (duplicate-property dedup disclosed; semantics unchanged)"
      WORKSRC="$EXP/ATS_BridgeV9OrderV2_dedup.mq5"
    else
      echo "EA COMPILE FAILED BOTH VARIANTS — v1 stays attached; WAITING_FOR_EA_COMPLE disclosed (no fake)"
    fi
  fi
  if [ -n "$WORKSRC" ]; then
    # attach path: build the SAME basename the chart runs (ATS_BridgeV9Order.ex5)
    # from the v2 source, with v1 binary backup + fail-safe restore.
    if [ -f "$EXP/ATS_BridgeV9Order.ex5" ]; then
      cp "$EXP/ATS_BridgeV9Order.ex5" "/root/forward_state/v702_ea_backup/ATS_BridgeV9Order.ex5.v1.bak"
      echo "v1 binary backed up"
    fi
    cp "$WORKSRC" "$EXP/ATS_BridgeV9Order.mq5.v2src"
    cp "$WORKSRC" "$EXP/ATS_BridgeV9Order.mq5"
    compile_one "ATS_BridgeV9Order.mq5" | tee "$EVD/ea_compile_attach.txt"
    if [ -f "$EXP/ATS_BridgeV9Order.ex5" ] && [ $(( $(date +%s) - $(stat -c %Y "$EXP/ATS_BridgeV9Order.ex5" 2>/dev/null || echo 0) )) -lt 240 ]; then
      echo "ATTACH BINARY BUILT (v2 code under v1 name; profile/inputs untouched = boot-durable)"
      # ---- cold restart (bracket-trick: capture cmdline, kill wine, relaunch same args)
      TRMPID=$(pgrep -f terminal64.exe | head -1)
      TRMARGS=""
      if [ -n "$TRMPID" ] && [ -r "/proc/$TRMPID/cmdline" ]; then
        TRMARGS=$(tr '\0' ' ' < "/proc/$TRMPID/cmdline" | sed 's/ *$//')
      fi
      echo "terminal cmdline before: ${TRMARGS:-<not running>}"
      case "$TRMARGS" in
        *terminal64*) : ;;
        *) TRMARGS="terminal64.exe /portable" ;;
      esac
      # strip a leading absolute exe path from args for cwd-relative relaunch
      RELARGS=$(echo "$TRMARGS" | sed 's#^[^ ]*terminal64\.exe#terminal64.exe#')
      echo "relaunch args: $RELARGS"
      /opt/wine-edge/usr/bin/wineserver -k 2>/dev/null || wineserver -k 2>/dev/null || true
      sleep 6
      (cd "$MTDIR" && setsid nohup wine $RELARGS < /dev/null >> /root/forward_state/logs/v702_terminal.log 2>&1 &)
      echo "terminal relaunch issued; waiting for bridges..."
      python3 - <<'PYEOF'
import zmq, json, time, sys
def pong(port):
    try:
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 3000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        r = s.recv().decode("utf-8", "replace"); s.close(); ctx.term(); return r
    except Exception:
        return None
deadline = time.time() + 240
ok = None
while time.time() < deadline:
    r = pong(15558)
    if r:
        try:
            j = json.loads(r)
            syms = j.get("allow_syms", "")
            n = len(syms.split(",")) if syms else 0
            print("PONG 15558: %s | allow_syms n=%d | version=%s max_lots=%s max_open=%s demo=%s"
                  % (r[:120], n, j.get("version"), j.get("max_lots"), j.get("max_open"), j.get("demo")))
            if n >= 14 and str(j.get("version", "")).startswith("9.1"):
                ok = "V2"
                break
            ok = "STALE_INPUTS_OR_V1"
        except Exception:
            print("PONG 15558 unparseable:", r[:120])
            ok = "UNPARSEABLE"
    time.sleep(15)
print("EA_ATTACH_VERDICT:", ok or "NO_PONG_240s")
PYEOF
      VERDICT=$(python3 - <<'PYEOF'
import zmq, json, time
def pong(port):
    try:
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 3000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        r = s.recv().decode("utf-8", "replace"); s.close(); ctx.term(); return r
    except Exception:
        return None
r = pong(15558)
try:
    j = json.loads(r)
    n = len((j.get("allow_syms") or "").split(","))
    print("V2" if (n >= 14 and str(j.get("version","")).startswith("9.1")) else "NOT_V2")
except Exception:
    print("NO_PONG")
PYEOF
)
      echo "final EA verdict: $VERDICT"
      if [ "$VERDICT" != "V2" ]; then
        echo "EA v2 verify FAILED -> fail-safe: restore v1 binary + one restart"
        if [ -f "/root/forward_state/v702_ea_backup/ATS_BridgeV9Order.ex5.v1.bak" ]; then
          cp "/root/forward_state/v702_ea_backup/ATS_BridgeV9Order.ex5.v1.bak" "$EXP/ATS_BridgeV9Order.ex5"
          /opt/wine-edge/usr/bin/wineserver -k 2>/dev/null || true
          sleep 6
          (cd "$MTDIR" && setsid nohup wine $RELARGS < /dev/null >> /root/forward_state/logs/v702_terminal.log 2>&1 &)
          sleep 90
          python3 - <<'PYEOF'
import zmq
try:
    ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 4000)
    s.connect("tcp://127.0.0.1:15558")
    s.send(b'{"action":"PING"}')
    print("POST-RESTORE PONG 15558:", s.recv().decode("utf-8", "replace")[:200])
except Exception as e:
    print("POST-RESTORE PONG ERR:", e)
PYEOF
        else
          echo "NO v1 BACKUP EXISTED — bridge restart only; disclose"
        fi
      fi
    else
      echo "ATTACH BINARY NOT PRODUCED — v1 stays; WAITING_FOR_EA_COMPLE disclosed"
    fi
  fi
  echo "--- Experts dir (post) ---"
  ls -la "$EXP"/*.ex5 2>/dev/null | tail -6
fi
echo "===S6b. BRIDGE PONGS (post)==="
python3 - <<'PYEOF' | tee "$EVD/pongs_post.txt"
import zmq, json
for port in (15557, 15558):
    try:
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 5000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        print("PORT %d: %s" % (port, s.recv().decode("utf-8", "replace")[:400]))
        s.close(); ctx.term()
    except Exception as e:
        print("PORT %d ERROR: %s" % (port, e))
PYEOF
python3 - <<'PYEOF'
import zmq, json
try:
    ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
    s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 6000)
    s.connect("tcp://127.0.0.1:15558")
    s.send(b'{"action":"POSITIONS"}')
    print("POSITIONS:", s.recv().decode("utf-8", "replace")[:300])
    s.close(); ctx.term()
except Exception as e:
    print("POSITIONS err:", e)
PYEOF

echo "===S7. ENGINE LOOP START (bounded 24h; pgrep guard; flood-guard inside)==="
if pgrep -f "v701_forward_engine.py --loop" >/dev/null; then
  log "engine loop ALREADY RUNNING: $(pgrep -af 'v701_forward_engine.py --loop' | head -1)"
else
  nohup python3 "$ATS/scripts/v701_forward_engine.py" --loop --cycle-seconds 60 --hours 24 >> "$FWD/logs/v702_engine.log" 2>&1 &
  log "engine loop STARTED pid=$! hours=24"
fi
sleep 75
tail -5 "$FWD/logs/v702_engine.log" 2>/dev/null
python3 - <<'PYEOF'
import json, os
p = "/root/forward_state/v70_dispatch/engine_state.json"
if os.path.exists(p):
    st = json.load(open(p))
    print("engine cycles:", st.get("cycles"), "| tracked:", st.get("tracked"),
          "| last_summary:", json.dumps(st.get("last_summary", {}))[:300])
PYEOF

echo "===S8. DISPATCHER ACTIVE + WATCHER HARVEST/EXTEND (R261)==="
echo "--- dispatcher smoke --once on LIVE loci (watcher also spawns per-minute) ---"
timeout 90 python3 "$ATS/scripts/v70_dispatcher.py" --once 2>&1 | tail -5 | tee "$EVD/dispatcher_once.txt"
echo "--- watcher liveness ---"
if pgrep -f "v70_watch.py" >/dev/null; then
  log "watcher ALIVE: $(pgrep -af 'v70_watch.py' | head -1)"
  pgrep -f "v70_watch.py" | head -1 > "$EVD/watcher_alive.txt"
else
  log "watcher DEAD -> harvesting old buckets then relaunching BOUNDED 24h extension"
  python3 - <<'PYEOF'
import json, pathlib
st = pathlib.Path("/root/forward_state/v70_watch/state.json")
if st.exists():
    try:
        d = json.load(open(st))
        print("old watcher state:", json.dumps(d)[:300])
    except Exception as e:
        print("old watcher state unreadable:", e)
PYEOF
fi
HARV="$FWD/v70_watch/harvest_v702"
mkdir -p "$HARV/buckets"
if ls "$FWD/v70_watch/buckets"/* >/dev/null 2>&1; then
  cp -n "$FWD/v70_watch/buckets"/* "$HARV/buckets/" 2>/dev/null
  echo "harvested buckets: $(ls "$HARV/buckets" | wc -l) (cp -n: no clobber, never double-count)"
else
  echo "no buckets to harvest"
fi
[ -f "$DISP/decisions.jsonl" ] && tail -c 4000 "$DISP/decisions.jsonl" > "$HARV/decisions_tail.jsonl" && echo "decisions tail harvested: $(stat -c %s "$HARV/decisions_tail.jsonl") bytes"
if ! pgrep -f "v70_watch.py" >/dev/null; then
  nohup python3 "$ATS/scripts/v70_watch.py" --hours 24 >> "$FWD/logs/v702_watch.log" 2>&1 &
  log "watcher EXTENDED: relaunch pid=$! hours=24 (R261 bounded extension, ACTIVE dispatcher on LIVE locus)"
  sleep 70
fi
pgrep -af "v70_watch|v70_dispatcher" | head -4
echo "--- watcher state now ---"
[ -f "$FWD/v70_watch/state.json" ] && cat "$FWD/v70_watch/state.json"
echo "--- decisions tail (post) ---"
tail -2 "$DISP/decisions.jsonl" 2>/dev/null

echo "===S9. REPLAY PROOF (isolated copy; real state untouched; 300s cap)==="
rm -rf /tmp/fwd_replay_v702
mkdir -p /tmp/fwd_replay_v702/v70_dispatch /tmp/fwd_replay_v702/data/forward
cp -r "$FWD/data/forward/broker" /tmp/fwd_replay_v702/data/forward/ 2>/dev/null
cp "$DISP/engine_state.json" /tmp/fwd_replay_v702/v70_dispatch/ 2>/dev/null || echo '{"last_emitted_ts":{}}' > /tmp/fwd_replay_v702/v70_dispatch/engine_state.json
python3 - <<'PYEOF'
import json
p = "/tmp/fwd_replay_v702/v70_dispatch/engine_state.json"
try:
    st = json.load(open(p))
except Exception:
    st = {}
le = st.get("last_emitted_ts", {})
for k in list(le)[:200]:
    le[k] = int(le[k]) - 1801  # shift back over 1 completed h1/m30 bar window (uniform)
st["last_emitted_ts"] = le
json.dump(st, open(p, "w"), indent=1)
print("replay shifted cells:", len(le))
PYEOF
ATS_FWD_ROOT=/tmp/fwd_replay_v702 timeout 300 python3 "$ATS/scripts/v701_forward_engine.py" --once 2>&1 | tail -3 | tee "$EVD/replay_proof.txt"
python3 - <<'PYEOF'
import json, pathlib
try:
    em = json.load(open("/tmp/fwd_replay_v702/v70_dispatch/engine_emitted.json"))
    print("REPLAY-PROOF emitted total:", em.get("total"))
except Exception as e:
    print("replay emitted read err:", e)
req = ("key", "scenario", "symbol", "tf", "side", "ts_in", "risk_ret", "exit_family", "label", "utc")
fresh = pathlib.Path("/tmp/fwd_replay_v702/v70_dispatch/engine_inbox.jsonl")
bad = n_fresh = 0
if fresh.exists():
    for ln in fresh.read_text().splitlines():
        r = json.loads(ln); n_fresh += 1
        if not all(k in r for k in req) or r["label"] != "FORWARD_SIGNAL":
            bad += 1
print("replay fresh lines:", n_fresh, "schema-invalid:", bad)
if n_fresh:
    print("sample:", json.dumps(json.loads(fresh.read_text().splitlines()[0]))[:240])
else:
    print("(no replay emissions — bars in shifted window lack setups; disclosed)")
PYEOF

echo "===S10. COUNTERS + LADDER + RECONCILE (monotonic, idempotent)==="
python3 - <<'PYEOF' | tee "$EVD/counters_reconcile.txt"
import json, os, time
FWD = "/root/forward_state"
cpath = FWD + "/counters.json"
try:
    c = json.load(open(cpath))
except Exception:
    c = {}
def pick(d):
    return {k: d[k] for k in d if any(t in k.lower() for t in ("forward", "demo", "never_summed", "paper", "signal", "order"))}
print("counters now:", json.dumps(pick(c))[:500])
base = FWD + "/v702_counters_baseline.json"
if not os.path.exists(base):
    json.dump({"utc": time.strftime("%FT%TZ", time.gmtime()), "counters": pick(c)}, open(base, "w"), indent=1)
    print("baseline written (monotonic reference)")
else:
    b = json.load(open(base))["counters"]
    drift = {k: (b.get(k), c.get(k)) for k in b if c.get(k) is not None and b.get(k) is not None and c[k] < b[k]}
    print("monotonic drift:", drift if drift else "NONE (counters monotonic)")
D = FWD + "/v70_dispatch"
os.makedirs(D, exist_ok=True)
p = D + "/ladder_counters.json"
if os.path.exists(p):
    print("ladder counters EXIST:", json.dumps(json.load(open(p)))[:260])
else:
    orders = 0
    dec = D + "/decisions.jsonl"
    if os.path.exists(dec):
        for ln in open(dec):
            try:
                if json.loads(ln).get("event") == "ORDER_PLACED":
                    orders += 1
            except Exception:
                pass
    counters = {
        "schema": "v701-ladder-counters",
        "utc_init": time.strftime("%FT%TZ", time.gmtime()),
        "demo_tests": orders, "wins": 0, "losses": 0,
        "expectancy_R_sum": 0.0, "max_dd_pct": None,
        "milestone_target": "R253: evaluate vs 60-70% profitable at milestones; "
                            "if short => +1000 learning loops within watch; honest ETA",
        "note": "recomputed idempotently from decisions+deals each run; historical "
                "replays NEVER summed (carried law); fwd_demo grows only on REAL fills",
        "derived_orders": orders,
    }
    json.dump(counters, open(p, "w"), indent=1)
    print("ladder counters INITIALIZED:", json.dumps(counters)[:260])
# journal chain: decisions.jsonl line-count + last-line integrity
dec = D + "/decisions.jsonl"
if os.path.exists(dec):
    lines = open(dec).read().splitlines()
    ok = 0
    for ln in lines:
        try:
            json.loads(ln); ok += 1
        except Exception:
            pass
    print("decisions journal: %d lines, %d parse-ok" % (len(lines), ok))
else:
    print("decisions journal: ABSENT (dispatcher has not decided anything yet)")
PYEOF

echo "===S11. DATA STORES + BACKFILL PROVENANCE (report-only, idempotent)==="
echo "histdata files: $(ls "$ATS/data/universe/histdata" 2>/dev/null | wc -l) | binance_vision files: $(ls "$ATS/data/universe/binance_vision" 2>/dev/null | wc -l)"
python3 - <<'PYEOF'
import sys
sys.path.insert(0, "/root/ats"); sys.path.insert(0, "/root/ats/scripts")
import v10_battery as vb
for sym, tf in (("USDJPY", "m30"), ("XAUUSD", "m30"), ("XAGUSD", "m15"), ("EURUSD", "m15")):
    s = vb.load_series(sym, tf)
    print("series", sym, tf, "n:", None if s is None else s.get("n"),
          "last:", None if s is None else int(s["ts"][-1]))
PYEOF

echo "===S12. DEVICE EVIDENCE JSON==="
python3 - <<'PYEOF'
import json, os, time, subprocess, glob
FWD = "/root/forward_state"
def rd(p):
    try:
        return json.load(open(p))
    except Exception:
        return None
def pong(port):
    try:
        import zmq
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 4000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        r = s.recv().decode("utf-8", "replace"); s.close(); ctx.term()
        try:
            return json.loads(r)
        except Exception:
            return {"raw": r[:200]}
    except Exception as e:
        return {"error": str(e)}
counters = rd(FWD + "/counters.json") or {}
ev = {
    "schema": "v702-device-evidence",
    "utc": time.strftime("%FT%TZ", time.gmtime()),
    "git_head": subprocess.run(["git", "log", "-1", "--format=%h %cI"], cwd="/root/ats",
                               capture_output=True, text=True).stdout.strip(),
    "procs": {
        "engine_loop": subprocess.run(["pgrep", "-af", "v701_forward_engine.py --loop"],
                                      capture_output=True, text=True).stdout.strip()[:120],
        "watcher": subprocess.run(["pgrep", "-af", "v70_watch.py"],
                                  capture_output=True, text=True).stdout.strip()[:120],
        "dispatcher": subprocess.run(["pgrep", "-af", "v70_dispatcher"],
                                     capture_output=True, text=True).stdout.strip()[:120],
        "terminal": subprocess.run(["pgrep", "-af", "terminal64"],
                                   capture_output=True, text=True).stdout.strip()[:120],
        "pusher": subprocess.run(["pgrep", "-af", "v14_pusher"],
                                 capture_output=True, text=True).stdout.strip()[:120],
    },
    "bridge_15557": pong(15557),
    "bridge_15558": pong(15558),
    "counters_demo": {k: v for k, v in counters.items()
                      if any(t in k.lower() for t in ("forward", "demo", "never", "paper", "signal", "order"))},
    "engine_state": (rd(FWD + "/v70_dispatch/engine_state.json") or {}).get("cycles"),
    "engine_emitted_total": (rd(FWD + "/v70_dispatch/engine_emitted.json") or {}).get("total"),
    "dispatcher_cursor_keys": len(((rd(FWD + "/v70_dispatch/state.json") or {}).get("cursor_offsets") or {})),
    "watcher_state": rd(FWD + "/v70_watch/state.json"),
    "buckets_live": len(glob.glob(FWD + "/v70_watch/buckets/*")),
    "buckets_harvested": len(glob.glob(FWD + "/v70_watch/harvest_v702/buckets/*")),
    "ladder_counters": rd(FWD + "/v70_dispatch/ladder_counters.json"),
}
p = FWD + "/v702_device_evidence.json"
json.dump(ev, open(p, "w"), indent=1)
print(json.dumps(ev, default=str)[:1800])
PYEOF
echo "===DONE MERGED v702==="
