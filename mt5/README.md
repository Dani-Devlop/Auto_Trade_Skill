# mt5/AgentBridge.mq5 — file-IPC DATA bridge (OrderSend-free)

Implements the committed FILE-IPC contract of `scripts/v14_mt5_bridge.py`
(see that file's header for the full contract). DATA ONLY:

- `bridge/M1_<BROKERSYM>.csv` — header `ts,o,h,l,c,v`; one line per CLOSED
  M1 bar; append-only; `ts` = bar-open epoch in SERVER time (raw, never
  silently converted; `bridge_alive.json` reports `server_gmt_offset_s`
  verbatim so the evaluation side can classify transparently)
- `bridge/bridge_alive.json` — heartbeat with account_info echo, demo flag
- `bridge/commands/cmd_*.json` -> `bridge/results/<base>.result.json`
  + `.sha256` — OrderSend-free dumps: `account_info`, `symbol_info`, `ticks`
- consumed commands archived under `bridge/commands/done/`

**No order code (V8, unchanged):** the EA contains no `OrderSend`,
no `CTrade`, no position/trade functions. Real-demo orders stay forbidden
until pass-set>0 AND owner words `CONNECT MT5`; live requires
`CONNECT LIVE`. The V4 attempt uses the commands channel only for
assertions (demo mode, server MetaQuotes-Demo, leverage, hedging).

## Compile (VPS, under wine — bounded <=3 variants, M7 fallback)

```bash
# after INSTALL_MT5_DEPS=1 bootstrap + v14_mt5_attempt.py staged terminal:
cp mt5/AgentBridge.mq5 "$WINEPREFIX/drive_c/Program Files/MetaTrader 5/MQL5/Experts/"
cd "$WINEPREFIX/drive_c/Program Files/MetaTrader 5"
WINEPREFIX="$WINEPREFIX" wine MetaEditor64.exe /compile:"MQL5\\Experts\\AgentBridge.mq5" /log
```

## Attach

1. Open XAUUSD (or any symbol) M1 chart with Algo Trading enabled
   (no DLL imports needed — pure file IPC through the common sandbox).
2. Inputs: `InpSymbols` = broker symbol list (e.g. `XAUUSD,XAGUSD,CHFJPY`;
   broker suffixes like `XAUUSD.a` are fine — the python bridge maps them
   explicitly via `--map BROKER=ENGINE`; unmapped symbols are logged and
   skipped, never guessed).
3. Files appear in the MT5 COMMON Files folder:
   `<prefix>/drive_c/ProgramData/MetaQuotes/Terminal/Common/Files/bridge/`
   — the bootstrap (`ENABLE_BRIDGE=1`) maps that folder to the repo path
   `data/forward/mt5/bridge/` where the bridge service ingests it.

## Honest status

Authored 2026-12-13 per owner v15 §5.1. **UNTESTED** — never compiled or
attached anywhere (sandbox cannot run MT5). If compile/attach fails after
bounded tries, `mt5_bridge_status.json` stays `WAITING_FOR_EA` (verbatim)
and the campaign continues via the V3 collector — M7 fallback, nothing
faked. Broker M1 rows land ONLY under `data/forward/broker/` (isolated
namespace per AD-017; cost-calibration/evidence until any source change is
pre-registered).
