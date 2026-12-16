//+------------------------------------------------------------------+
//|                                                 AgentBridge.mq5  |
//|          2I-PERSIST MT5 file-IPC DATA bridge — OrderSend-FREE    |
//|                    (c) Dani-Devlop — Auto_Trade_Skill            |
//+------------------------------------------------------------------+
// IMPLEMENTS the committed FILE-IPC contract of scripts/v14_mt5_bridge.py
// (docs/reports/phase2i_persistence.md; prereg_v14.json mt5_route.v4_on_vps):
//
//   bridge/M1_<BROKERSYM>.csv   header: ts,o,h,l,c,v
//       ts = epoch seconds of bar OPEN (SERVER time base, disclosed — see
//       SERVER-TIME DISCLOSURE below), one line per CLOSED M1 bar,
//       APPEND-ONLY (the EA appends; nothing is ever rewritten)
//   bridge/bridge_alive.json    optional heartbeat:
//       {"utc","utc_epoch","server","demo","account_info":{...},
//        "server_gmt_offset_s":<TimeGMT()-TimeCurrent()>,
//        "symbols":[...], "m1_last_open":{sym:ts}, "ea_version"}
//   bridge/commands/cmd_*.json  command files (written by the operator):
//       {"cmd":"account_info"}
//       {"cmd":"symbol_info","symbol":"XAUUSD"}
//       {"cmd":"ticks","symbol":"XAUUSD","count":100}
//   bridge/results/<base>.result.json   result dump (account_info /
//       symbol_info / ticks) — DATA ONLY
//   bridge/results/<base>.result.sha256 hex sha256 of the result bytes
//   bridge/commands/done/<base>.json    consumed command (audit trail)
//
// FILES LIVE IN THE MT5 COMMON FILES SANDBOX (FILE_COMMON), mapped by
// scripts/v14_vps_bootstrap.sh (ENABLE_BRIDGE=1) to the repo path
// data/forward/mt5/bridge/. The python bridge ingests M1_*.csv with
// byte-offset resume + monotonic-ts guard and stores broker data under
// data/forward/broker/ ISOLATED from executor series (AD-017).
//
// SERVER-TIME DISCLOSURE (honesty): MetaTrader bar time is SERVER time.
// This EA writes the raw server-epoch ts VERBATIM (no silent conversion)
// and reports server_gmt_offset_s = TimeGMT()-TimeCurrent() in every
// heartbeat so the evaluation side can verify/classify transparently.
//
// NO ORDER CODE (V8, unchanged): this file contains NO OrderSend, NO
// OrderClose, NO CTrade, NO position/trade modification of any kind.
// Real-demo orders stay forbidden until pass-set>0 AND owner words
// CONNECT MT5; live orders require CONNECT LIVE. Nothing here trades.
//
// STATUS: authored 2026-12-13 (owner v15 §5.1). UNTESTED — never compiled
// or attached anywhere (sandbox cannot run MT5); compilation happens ON
// the VPS under wine per the bounded V4 playbook (<=3 variants). If
// compile/attach fails after bounded tries, the bridge status stays
// WAITING_FOR_EA and the campaign continues via the V3 collector (M7
// fallback, nothing faked).
//+------------------------------------------------------------------+
#property copyright "Dani-Devlop"
#property link      "https://github.com/Dani-Devlop/Auto_Trade_Skill"
#property version   "1.00"
#property description "2I-PERSIST file-IPC DATA bridge (OrderSend-free): closed-M1 dumps, alive heartbeat, commands->results+sha256. DATA ONLY."

input string InpSymbols          = "";   // broker symbols, comma-separated; empty = chart symbol
input int    InpAliveSec         = 15;   // heartbeat cadence (seconds)
input int    InpMaxBarsPerCycle  = 10;   // max closed M1 bars appended per symbol per cycle (bounded)
input int    InpInitBackfillBars = 0;    // closed-M1 bars to append on first sight (0 = none; never fabricated)
input int    InpMaxCmdPerCycle   = 5;    // max commands processed per cycle

#define BR_M1_PREFIX  "bridge\\M1_"
#define BR_ALIVE      "bridge\\bridge_alive.json"
#define BR_ALIVE_TMP  "bridge\\bridge_alive.json.tmp"
#define BR_CMDS       "bridge\\commands\\"
#define BR_DONE       "bridge\\commands\\done\\"
#define BR_RESULTS    "bridge\\results\\"
#define M1_HEADER     "ts,o,h,l,c,v"

string   g_syms[];
datetime g_lastOpen[];   // last CLOSED bar open written per symbol (server epoch)
int      g_alive_due = 0;
string   g_raw;

//+------------------------------------------------------------------+
string SanitizeSym(const string s)
  {
   string r = s;
   StringReplace(r, ".", "_");
   StringReplace(r, "#", "_");
   StringReplace(r, "-", "_");
   StringReplace(r, " ", "_");
   return r;
  }
//+------------------------------------------------------------------+
bool AppendLine(const string name, const string line)
  {
   int fh = FileOpen(name, FILE_READ|FILE_WRITE|FILE_TXT|FILE_ANSI|
                     FILE_COMMON|FILE_SHARE_READ|FILE_SHARE_WRITE);
   if(fh == INVALID_HANDLE)
     {
      Print("AgentBridge: cannot open ", name, " err=", GetLastError());
      return false;
     }
   bool ok = true;
   if(FileSize(fh) == 0)
      ok = (FileWriteString(fh, M1_HEADER + "\n") > 0);
   if(ok)
     {
      FileSeek(fh, 0, SEEK_END);
      ok = (FileWriteString(fh, line + "\n") > 0);
     }
   FileClose(fh);
   return ok;
  }
//+------------------------------------------------------------------+
bool WriteWholeFile(const string name, const string body)
  {
   int fh = FileOpen(name, FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(fh == INVALID_HANDLE)
     {
      Print("AgentBridge: cannot write ", name, " err=", GetLastError());
      return false;
     }
   FileWriteString(fh, body);
   FileClose(fh);
   return true;
  }
//+------------------------------------------------------------------+
string ReadWholeFile(const string name, bool &ok)
  {
   ok = false;
   int fh = FileOpen(name, FILE_READ|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(fh == INVALID_HANDLE)
      return "";
   string body = "";
   while(!FileIsEnding(fh))
      body += FileReadString(fh);
   FileClose(fh);
   ok = true;
   return body;
  }
//+------------------------------------------------------------------+
string UtcIso(const datetime t)
  {
   MqlDateTime dt;
   TimeToStruct(t, dt);
   return StringFormat("%04d-%02d-%02dT%02d:%02d:%02dZ",
                       dt.year, dt.mon, dt.day, dt.hour, dt.min, dt.sec);
  }
//+------------------------------------------------------------------+
// minimal JSON field extractors (operator-written command files only)
string JsonStr(const string body, const string key, const string def)
  {
   string pat = "\"" + key + "\"";
   int p = StringFind(body, pat, 0);
   if(p < 0) return def;
   p = StringFind(body, "\"", p + StringLen(pat));
   if(p < 0) return def;
   int q = StringFind(body, "\"", p + 1);
   if(q < 0) return def;
   return StringSubstr(body, p + 1, q - p - 1);
  }
//+------------------------------------------------------------------+
long JsonLong(const string body, const string key, const long def)
  {
   string pat = "\"" + key + "\"";
   int p = StringFind(body, pat, 0);
   if(p < 0) return def;
   p = StringFind(body, ":", p + StringLen(pat));
   if(p < 0) return def;
   string digits = "";
   for(int i = p + 1; i < StringLen(body); i++)
     {
      ushort c = StringGetCharacter(body, i);
      if((c >= '0' && c <= '9') || c == '-')
         digits += ShortToString(c);
      else
         if(StringLen(digits) > 0) break;
     }
   if(StringLen(digits) == 0) return def;
   return StringToInteger(digits);
  }
//+------------------------------------------------------------------+
string AccountInfoJson()
  {
   long mode  = AccountInfoInteger(ACCOUNT_TRADE_MODE);
   long mmode = AccountInfoInteger(ACCOUNT_MARGIN_MODE);
   string mode_name = (mode == ACCOUNT_TRADE_MODE_DEMO ? "demo" :
                       mode == ACCOUNT_TRADE_MODE_CONTEST ? "contest" :
                       "real");
   return StringFormat(
      "{\"login\":%I64d,\"name\":\"%s\",\"server\":\"%s\",\"company\":\"%s\","
      "\"currency\":\"%s\",\"leverage\":%d,\"trade_mode\":%I64d,"
      "\"trade_mode_name\":\"%s\",\"margin_mode\":%I64d,"
      "\"balance\":%.2f,\"equity\":%.2f,\"margin_free\":%.2f,"
      "\"trade_allowed\":%s,\"trade_expert\":%s}",
      AccountInfoInteger(ACCOUNT_LOGIN),
      AccountInfoString(ACCOUNT_NAME),
      AccountInfoString(ACCOUNT_SERVER),
      AccountInfoString(ACCOUNT_COMPANY),
      AccountInfoString(ACCOUNT_CURRENCY),
      (int)AccountInfoInteger(ACCOUNT_LEVERAGE),
      mode, mode_name, mmode,
      AccountInfoDouble(ACCOUNT_BALANCE),
      AccountInfoDouble(ACCOUNT_EQUITY),
      AccountInfoDouble(ACCOUNT_MARGIN_FREE),
      (AccountInfoInteger(ACCOUNT_TRADE_ALLOWED) ? "true" : "false"),
      (AccountInfoInteger(ACCOUNT_TRADE_EXPERT) ? "true" : "false"));
  }
//+------------------------------------------------------------------+
string SymbolInfoJson(const string sym)
  {
   return StringFormat(
      "{\"broker_symbol\":\"%s\",\"path\":\"%s\",\"description\":\"%s\","
      "\"digits\":%d,\"point\":%.8f,\"spread\":%d,\"trade_mode\":%I64d,"
      "\"volume_min\":%.2f,\"volume_max\":%.2f,\"volume_step\":%.2f,"
      "\"swap_long\":%.2f,\"swap_short\":%.2f,"
      "\"tick_value\":%.8f,\"tick_size\":%.8f}",
      sym,
      SymbolInfoString(sym, SYMBOL_PATH),
      SymbolInfoString(sym, SYMBOL_DESCRIPTION),
      (int)SymbolInfoInteger(sym, SYMBOL_DIGITS),
      SymbolInfoDouble(sym, SYMBOL_POINT),
      (int)SymbolInfoInteger(sym, SYMBOL_SPREAD),
      SymbolInfoInteger(sym, SYMBOL_TRADE_MODE),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP),
      SymbolInfoDouble(sym, SYMBOL_SWAP_LONG),
      SymbolInfoDouble(sym, SYMBOL_SWAP_SHORT),
      SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE),
      SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE));
  }
//+------------------------------------------------------------------+
string TicksJson(const string sym, const int count)
  {
   MqlTick ticks[];
   int n = CopyTicks(sym, ticks, COPY_TICKS_ALL, 0, MathMax(1, count));
   string body = "{\"broker_symbol\":\"" + sym + "\",\"n\":" +
                 IntegerToString(MathMax(n, 0)) + ",\"ticks\":[";
   int lim = MathMin(MathMax(n, 0), 1000);
   for(int i = 0; i < lim; i++)
     {
      if(i > 0) body += ",";
      body += StringFormat("[%.0f,%.8f,%.8f,%.8f,%.2f]",
                           (double)ticks[i].time_msc,
                           ticks[i].bid, ticks[i].ask,
                           ticks[i].last, (double)ticks[i].volume);
     }
   body += "]}";
   return body;
  }
//+------------------------------------------------------------------+
string Sha256HexOfFile(const string name, bool &ok)
  {
   ok = false;
   int fh = FileOpen(name, FILE_READ|FILE_BIN|FILE_COMMON);
   if(fh == INVALID_HANDLE) return "";
   int n = (int)FileSize(fh);
   uchar bytes[];
   ArrayResize(bytes, n);
   if(n > 0 && FileReadArray(fh, bytes, 0, n) != n)
     {
      FileClose(fh);
      return "";
     }
   FileClose(fh);
   uchar sha[], key[];
   if(CryptEncode(CRYPT_HASH_SHA256, bytes, key, sha) != 32) return "";
   string hex = "";
   for(int i = 0; i < 32; i++)
      hex += StringFormat("%02x", sha[i]);
   ok = true;
   return hex;
  }
//+------------------------------------------------------------------+
void ProcessCommand(const string cmdfile)
  {
   string base = StringSubstr(cmdfile, 0, StringLen(cmdfile) - 5); // strip .json
   bool ok = false;
   string body = ReadWholeFile(BR_CMDS + cmdfile, ok);
   if(!ok)
     {
      Print("AgentBridge: cannot read command ", cmdfile);
      return;
     }
   string cmd    = JsonStr(body, "cmd", "");
   string symbol = JsonStr(body, "symbol", "");
   long   count  = JsonLong(body, "count", 100);
   string result = "", err = "";
   if(cmd == "account_info")
      result = "{\"cmd\":\"account_info\",\"utc\":\"" + UtcIso(TimeGMT()) +
               "\",\"account_info\":" + AccountInfoJson() + "}";
   else if(cmd == "symbol_info")
     {
      if(symbol == "" || SymbolSelect(symbol, true) == false)
         err = "missing_or_unknown_symbol";
      else
         result = "{\"cmd\":\"symbol_info\",\"utc\":\"" + UtcIso(TimeGMT()) +
                  "\",\"symbol_info\":" + SymbolInfoJson(symbol) + "}";
     }
   else if(cmd == "ticks")
     {
      if(symbol == "" || SymbolSelect(symbol, true) == false)
         err = "missing_or_unknown_symbol";
      else
         result = "{\"cmd\":\"ticks\",\"utc\":\"" + UtcIso(TimeGMT()) +
                  "\",\"ticks_data\":" + TicksJson(symbol, (int)count) + "}";
     }
   else
      err = "unknown_cmd";
   if(err != "")
      result = "{\"cmd\":\"" + cmd + "\",\"error\":\"" + err +
               "\",\"utc\":\"" + UtcIso(TimeGMT()) + "\"}";
   string rf = BR_RESULTS + base + ".result.json";
   WriteWholeFile(rf, result + "\n");
   bool shok = false;
   string hex = Sha256HexOfFile(rf, shok);
   if(shok)
      WriteWholeFile(BR_RESULTS + base + ".result.sha256", hex + "\n");
   // audit trail: move the consumed command into done/
   if(!FileMove(BR_CMDS + cmdfile, FILE_COMMON, BR_DONE + cmdfile, FILE_COMMON))
      Print("AgentBridge: FileMove to done failed for ", cmdfile,
            " err=", GetLastError());
   Print("AgentBridge: command ", cmdfile, " -> ",
         (err == "" ? "result+sha256" : "error=" + err));
  }
//+------------------------------------------------------------------+
void PollCommands()
  {
   string name;
   int done = 0;
   long h = FileFindFirst(BR_CMDS + "cmd_*.json", name, FILE_COMMON);
   if(h == INVALID_HANDLE) return;
   do
     {
      ProcessCommand(name);
      done++;
     }
   while(done < InpMaxCmdPerCycle && FileFindNext(h, name));
   FileFindClose(h);
  }
//+------------------------------------------------------------------+
void WriteAlive()
  {
   string m1map = "";
   for(int i = 0; i < ArraySize(g_syms); i++)
     {
      if(i > 0) m1map += ",";
      m1map += "\"" + g_syms[i] + "\":" +
               IntegerToString((long)g_lastOpen[i]);
     }
   long demo_mode = AccountInfoInteger(ACCOUNT_TRADE_MODE);
   string body = StringFormat(
      "{\"utc\":\"%s\",\"utc_epoch\":%I64d,\"server\":\"%s\",\"demo\":%s,"
      "\"server_gmt_offset_s\":%d,\"ea_version\":\"1.00\","
      "\"mode\":\"DATA-ONLY (no order code)\",\"symbols\":[\"%s\"],"
      "\"m1_last_open\":{%s},\"account_info\":%s}",
      UtcIso(TimeGMT()), (long)TimeGMT(),
      AccountInfoString(ACCOUNT_SERVER),
      (demo_mode == ACCOUNT_TRADE_MODE_DEMO ? "true" : "false"),
      (int)(TimeGMT() - TimeCurrent()),
      g_raw, m1map, AccountInfoJson());
   WriteWholeFile(BR_ALIVE_TMP, body + "\n");
   if(!FileMove(BR_ALIVE_TMP, FILE_COMMON, BR_ALIVE, FILE_COMMON))
      Print("AgentBridge: alive move failed err=", GetLastError());
  }
//+------------------------------------------------------------------+
void PollM1()
  {
   for(int i = 0; i < ArraySize(g_syms); i++)
     {
      string sym  = g_syms[i];
      datetime closedOpen = iTime(sym, PERIOD_M1, 1); // newest CLOSED bar
      if(closedOpen <= 0)
         continue;                                     // history loading
      if(g_lastOpen[i] == 0)
         g_lastOpen[i] = (datetime)((long)closedOpen -
                        60L * (long)MathMax(0, InpInitBackfillBars));
      long missing = ((long)closedOpen - (long)g_lastOpen[i]) / 60;
      if(missing <= 0) continue;
      int want = (int)MathMin(missing, InpMaxBarsPerCycle);
      MqlRates rates[];
      int got = CopyRates(sym, PERIOD_M1, 1, want, rates);
      if(got <= 0) continue;
      int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      string fname = BR_M1_PREFIX + SanitizeSym(sym) + ".csv";
      for(int k = 0; k < got; k++)          // rates[0] = OLDEST of window
        {
         long open = (long)rates[k].time;
         if(open <= (long)g_lastOpen[i]) continue;
         string line = StringFormat("%I64d,%s,%s,%s,%s,%I64d",
            open,
            DoubleToString(rates[k].open,  digits),
            DoubleToString(rates[k].high,  digits),
            DoubleToString(rates[k].low,   digits),
            DoubleToString(rates[k].close, digits),
            (long)rates[k].tick_volume);
         if(AppendLine(fname, line))
            g_lastOpen[i] = (datetime)open;
         else
            break;                          // retry next cycle; no data loss
        }
     }
  }
//+------------------------------------------------------------------+
int OnInit()
  {
   g_raw = (InpSymbols == "" ? _Symbol : InpSymbols);
   string parts[];
   int n = StringSplit(g_raw, ',', parts);
   ArrayResize(g_syms, 0);
   ArrayResize(g_lastOpen, 0);
   for(int i = 0; i < n; i++)
     {
      string s = parts[i];
      StringTrimLeft(s);
      StringTrimRight(s);
      if(s == "") continue;
      int k = ArraySize(g_syms);
      ArrayResize(g_syms, k + 1);
      ArrayResize(g_lastOpen, k + 1);
      g_syms[k]     = s;
      g_lastOpen[k] = 0;
     }
   if(ArraySize(g_syms) == 0)
     {
      Print("AgentBridge: no symbols configured — refusing to run (nothing fabricated)");
      return INIT_PARAMETERS_INCORRECT;
     }
   FolderCreate("bridge", FILE_COMMON);
   FolderCreate("bridge\\commands", FILE_COMMON);
   FolderCreate("bridge\\commands\\done", FILE_COMMON);
   FolderCreate("bridge\\results", FILE_COMMON);
   EventSetTimer(1);            // 1s poll cadence; alive every InpAliveSec
   Print("AgentBridge: INIT DATA-ONLY file-IPC bridge; symbols=", g_raw,
         "; contract=M1_<BROKERSYM>.csv(ts,o,h,l,c,v)+alive+commands->results+sha256;",
         " NO order code (V8); UNTESTED until VPS compile (M7 fallback stands)");
   return INIT_SUCCEEDED;
  }
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
   WriteAlive();
   Print("AgentBridge: deinit reason=", reason, " (files preserved)");
  }
//+------------------------------------------------------------------+
void OnTimer()
  {
   PollM1();
   PollCommands();
   if(TimeGMT() >= g_alive_due)
     {
      WriteAlive();
      g_alive_due = TimeGMT() + InpAliveSec;
     }
  }
//+------------------------------------------------------------------+
