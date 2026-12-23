//+------------------------------------------------------------------+
//|                                                 ATS_Bridge.mq5   |
//|        Auto_Trade_Skill — PHASE 3S (v45) SA0 — ZMQ DATA bridge   |
//|   (c) Dani-Devlop — https://github.com/Dani-Devlop/Auto_Trade_Skill |
//+------------------------------------------------------------------+
// R104 PROVENANCE: authored in-repo 2026-12-23 from the committed v45
// bridge protocol spec (docs/bridge/ats_bridge_protocol_v45.md) BEFORE any
// device action; source + spec + tests shipped in the SAME commit.
// Third-party/image-native EAs (ejtraderMT etc.) are NEVER attached; this
// file is the only EA built for the ZMQ bridge role.
//
// WIRE (v45 spec): ZMTP 3.1 NULL security, ZMQ_REP bound on
// tcp://*:<SysPort default 15557>; clients are REQ (lockstep); requests and
// replies are SINGLE JSON text frames: {"action":"...", ...}.
//
// ACTIONS (READ-ONLY, demo data only):
//   PING        -> health/status pong (R87 health probe)
//   ACCOUNT     -> flat account echo (client-compatible with
//                  scripts/bridge/zmtp_ro_client.py keys)
//   BALANCE     -> balance/equity/margin/margin_free
//   LISTSYMBOLS -> {"status":"CONNECTED","data":[names...]}
//   SYMBOLINFO  -> symbol metadata + MEDIAN SPREAD over CopyTicks samples
//                  (spread_median_points / spread_median_price;
//                  fallback SYMBOL_SPREAD with median_fallback:true)
//   M1          -> last N CLOSED M1 bars, oldest->newest:
//                  [[open_ts_server_epoch,o,h,l,c,tick_volume],...]
//   anything else (incl. any order-like action) ->
//                  {"error":true,"error_code":"unknown_or_forbidden_action"}
//
// NO ORDER CODE (V8): NO OrderSend, NO OrderClose, NO CTrade, NO trade/
// position functions, NO TRADE action handler. Real-demo orders stay
// forbidden until pass-set>0 AND owner words CONNECT MT5; live orders
// require CONNECT LIVE. Nothing here trades — DATA ONLY (read-only).
//
// SERVER-TIME DISCLOSURE: bar/tick times are SERVER time (raw, never
// silently converted); ACCOUNT/PING replies carry server_gmt_offset_s =
// TimeGMT()-TimeCurrent() so consumers can classify transparently.
//
// DLL PROVENANCE: requires image-native Libraries/libzmq.dll +
// libsodium.dll and Include/Zmq/Zmq.mqh (present in the deployment image;
// sha256 recorded in the SA1 deploy manifest; never downloaded at runtime).
//
// STATUS: AUTHORED-UNTESTED until SA1 compile on device (metaeditor64
// /compile per R105) and SA2 owner attach; if compile/attach fails after
// bounded tries the bridge stays WAITING_FOR_EA and the file-IPC fallback
// (mt5/AgentBridge.mq5, v24 Y3 artifact) stands. Nothing faked.
//+------------------------------------------------------------------+
#property copyright "Dani-Devlop"
#property link      "https://github.com/Dani-Devlop/Auto_Trade_Skill"
#property version   "1.00"
#property description "ATS ZMQ DATA bridge (OrderSend-free): PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO(median spread)/M1 on tcp://*:15557. DATA ONLY."

#include <Zmq/Zmq.mqh>

input string Host           = "*";     // bind host ("*" = bind; otherwise connect)
input int    SysPort        = 15557;   // REP port (protocol: 15557)
input int    SpreadSamples  = 50;      // ticks sampled per SYMBOLINFO median spread
input int    MaxM1Bars      = 512;     // hard cap on bars per M1 request (bounded)
input bool   DebugLog       = false;   // verbose Experts journal

Context g_ctx("ATS_BRIDGE_V45");
Socket  g_sock(g_ctx, ZMQ_REP);
bool    g_bound = false;

//+------------------------------------------------------------------+
// minimal JSON helpers (operator-written request frames only; same style
// as mt5/AgentBridge.mq5 — kept dependency-free of Json.mqh on purpose)
//+------------------------------------------------------------------+
string Esc(const string s)
  {
   string r = s;
   StringReplace(r, "\\", "\\\\");
   StringReplace(r, "\"", "\\\"");
   StringReplace(r, "\n", " ");
   StringReplace(r, "\r", " ");
   return r;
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
bool BindSocket()
  {
   g_sock.setLinger(1000);
   string uri = StringFormat("tcp://%s:%d", Host, SysPort);
   bool ok = false;
   if(Host == "*")
      ok = g_sock.bind(uri);
   else
      ok = g_sock.connect(uri);
   if(ok)
      Print("ATS_Bridge: bound 'System' socket on port ", SysPort, " (", uri, ")");
   else
      Print("ATS_Bridge: bind FAILED err=", GetLastError());
   return ok;
  }
//+------------------------------------------------------------------+
int OnInit()
  {
   EventSetMillisecondTimer(1);
   for(int attempt = 1; attempt <= 2 && !g_bound; attempt++)
     {
      Print("ATS_Bridge: binding sockets (attempt ", attempt, "/2)...");
      if(BindSocket())
         g_bound = true;
      else
        {
         Print("ATS_Bridge: bind failed; waiting 65s before retry...");
         Sleep(65000);
        }
     }
   if(!g_bound)
     {
      Print("ATS_Bridge: binding of sockets failed permanently");
      return INIT_FAILED;
     }
   Print("ATS_Bridge: INIT OK — DATA-ONLY ZMQ bridge v1.00; actions ",
         "PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1; NO order code (V8)");
   return INIT_SUCCEEDED;
  }
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
   if(g_bound)
     {
      string uri = StringFormat("tcp://%s:%d", Host, SysPort);
      if(Host == "*")
        {
         g_sock.unbind(uri);
         Print("ATS_Bridge: unbound 'System' socket (", uri, ")");
        }
      else
        {
         g_sock.disconnect(uri);
         Print("ATS_Bridge: disconnected (", uri, ")");
        }
     }
   g_ctx.shutdown();
   g_ctx.destroy(0);
   Print("ATS_Bridge: deinit reason=", reason);
  }
//+------------------------------------------------------------------+
// median spread over recent ticks; falls back to SYMBOL_SPREAD (disclosed)
//+------------------------------------------------------------------+
double MedianSpreadPoints(const string sym, int &samples_used, bool &fallback)
  {
   fallback    = false;
   samples_used = 0;
   double point = SymbolInfoDouble(sym, SYMBOL_POINT);
   if(point <= 0.0)
     {
      fallback = true;
      return 0.0;
     }
   double sp[];
   ArrayResize(sp, 0);
   MqlTick ticks[];
   int want = (SpreadSamples < 1 ? 1 : SpreadSamples);
   int got  = CopyTicks(sym, ticks, COPY_TICKS_ALL, 0, want);
   for(int i = 0; i < got; i++)
     {
      if(ticks[i].bid > 0 && ticks[i].ask > 0 && ticks[i].ask >= ticks[i].bid)
        {
         int k = ArraySize(sp);
         ArrayResize(sp, k + 1);
         sp[k] = (ticks[i].ask - ticks[i].bid) / point;
        }
     }
   int n = ArraySize(sp);
   samples_used = n;
   if(n <= 0)
     {
      fallback = true;
      return (double)SymbolInfoInteger(sym, SYMBOL_SPREAD);
     }
   ArraySort(sp);
   if(n % 2 == 1)
      return sp[n / 2];
   return 0.5 * (sp[n / 2 - 1] + sp[n / 2]);
  }
//+------------------------------------------------------------------+
string AccountJsonFlat()
  {
   long   mode      = AccountInfoInteger(ACCOUNT_TRADE_MODE);
   string mode_name = (mode == ACCOUNT_TRADE_MODE_DEMO    ? "demo"    :
                       mode == ACCOUNT_TRADE_MODE_CONTEST ? "contest" : "real");
   return StringFormat(
      "{\"error\":false,\"broker\":\"%s\",\"currency\":\"%s\",\"server\":\"%s\","
      "\"login\":%I64d,\"trade_mode\":\"%s\",\"trading_allowed\":%s,"
      "\"bot_trading\":%s,\"balance\":%.2f,\"equity\":%.2f,\"margin\":%.2f,"
      "\"margin_free\":%.2f,\"margin_level\":%.2f,\"server_gmt_offset_s\":%d,"
      "\"utc\":\"%s\"}",
      Esc(AccountInfoString(ACCOUNT_COMPANY)),
      Esc(AccountInfoString(ACCOUNT_CURRENCY)),
      Esc(AccountInfoString(ACCOUNT_SERVER)),
      AccountInfoInteger(ACCOUNT_LOGIN),
      mode_name,
      (TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) ? "true" : "false"),
      (AccountInfoInteger(ACCOUNT_TRADE_EXPERT) ? "true" : "false"),
      AccountInfoDouble(ACCOUNT_BALANCE),
      AccountInfoDouble(ACCOUNT_EQUITY),
      AccountInfoDouble(ACCOUNT_MARGIN),
      AccountInfoDouble(ACCOUNT_MARGIN_FREE),
      AccountInfoDouble(ACCOUNT_MARGIN_LEVEL),
      (int)(TimeGMT() - TimeCurrent()),
      UtcIso(TimeGMT()));
  }
//+------------------------------------------------------------------+
string SymbolInfoReply(const string sym)
  {
   if(sym == "" || SymbolSelect(sym, true) == false)
      return StringFormat(
         "{\"error\":true,\"error_code\":\"missing_or_unknown_symbol\","
         "\"action\":\"SYMBOLINFO\",\"utc\":\"%s\"}", UtcIso(TimeGMT()));
   int    samples_used = 0;
   bool   fb           = false;
   double med_pts      = MedianSpreadPoints(sym, samples_used, fb);
   double point        = SymbolInfoDouble(sym, SYMBOL_POINT);
   int    digits       = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   MqlTick t;
   bool have_tick = SymbolInfoTick(sym, t);
   return StringFormat(
      "{\"error\":false,\"action\":\"SYMBOLINFO\",\"symbol\":\"%s\","
      "\"utc\":\"%s\",\"data\":{\"broker_symbol\":\"%s\",\"description\":\"%s\","
      "\"digits\":%d,\"point\":%.8f,\"bid\":%s,\"ask\":%s,"
      "\"last_tick_time_msc\":%I64d,"
      "\"spread_median_points\":%.2f,\"spread_median_price\":%s,"
      "\"spread_samples_used\":%d,\"median_fallback\":%s,"
      "\"spread_current_points\":%d,\"trade_mode\":%I64d,"
      "\"volume_min\":%.2f,\"volume_max\":%.2f,\"volume_step\":%.2f,"
      "\"tick_value\":%.8f,\"tick_size\":%.8f}}",
      Esc(sym), UtcIso(TimeGMT()),
      Esc(sym), Esc(SymbolInfoString(sym, SYMBOL_DESCRIPTION)),
      digits, point,
      DoubleToString(t.bid, digits), DoubleToString(t.ask, digits),
      (have_tick ? (long)t.time_msc : 0),
      med_pts, DoubleToString(med_pts * point, digits + 1),
      samples_used, (fb ? "true" : "false"),
      (int)SymbolInfoInteger(sym, SYMBOL_SPREAD),
      SymbolInfoInteger(sym, SYMBOL_TRADE_MODE),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX),
      SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP),
      SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE),
      SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE));
  }
//+------------------------------------------------------------------+
string M1Reply(const string sym, const int count_req)
  {
   if(sym == "" || SymbolSelect(sym, true) == false)
      return StringFormat(
         "{\"error\":true,\"error_code\":\"missing_or_unknown_symbol\","
         "\"action\":\"M1\",\"utc\":\"%s\"}", UtcIso(TimeGMT()));
   int want = count_req;
   if(want < 1)        want = 1;
   if(want > MaxM1Bars) want = MaxM1Bars;
   MqlRates rates[];
   int got = CopyRates(sym, PERIOD_M1, 1, want, rates); // start=1: CLOSED bars only
   if(got <= 0)
      return StringFormat(
         "{\"error\":true,\"error_code\":\"no_history\",\"action\":\"M1\","
         "\"symbol\":\"%s\",\"utc\":\"%s\"}", Esc(sym), UtcIso(TimeGMT()));
   int    digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   string bars   = "";
   for(int k = 0; k < got; k++)          // rates[0] = OLDEST of window
     {
      if(k > 0) bars += ",";
      bars += StringFormat("[%I64d,%s,%s,%s,%s,%I64d]",
         (long)rates[k].time,
         DoubleToString(rates[k].open,  digits),
         DoubleToString(rates[k].high,  digits),
         DoubleToString(rates[k].low,   digits),
         DoubleToString(rates[k].close, digits),
         (long)rates[k].tick_volume);
     }
   return StringFormat(
      "{\"error\":false,\"action\":\"M1\",\"symbol\":\"%s\",\"count\":%d,"
      "\"server_gmt_offset_s\":%d,\"utc\":\"%s\",\"bars\":[%s]}",
      Esc(sym), got, (int)(TimeGMT() - TimeCurrent()), UtcIso(TimeGMT()), bars);
  }
//+------------------------------------------------------------------+
string ListSymbolsReply()
  {
   int    total = SymbolsTotal(false);
   string list  = "";
   int    shown = 0;
   for(int i = 0; i < total && shown < 2000; i++)
     {
      string s = SymbolName(i, false);
      if(s == "") continue;
      if(shown > 0) list += ",";
      list += "\"" + Esc(s) + "\"";
      shown++;
     }
   return StringFormat(
      "{\"status\":\"CONNECTED\",\"data\":[%s],\"count\":%d,\"utc\":\"%s\"}",
      list, shown, UtcIso(TimeGMT()));
  }
//+------------------------------------------------------------------+
string PingReply()
  {
   long demo_mode = AccountInfoInteger(ACCOUNT_TRADE_MODE);
   return StringFormat(
      "{\"status\":\"PONG\",\"ea\":\"ATS_Bridge\",\"version\":\"1.00\","
      "\"repo\":\"Auto_Trade_Skill\",\"phase\":\"PHASE 3S (v45)\","
      "\"port\":%d,\"demo\":%s,\"server\":\"%s\",\"server_gmt_offset_s\":%d,"
      "\"utc\":\"%s\"}",
      SysPort,
      (demo_mode == ACCOUNT_TRADE_MODE_DEMO ? "true" : "false"),
      Esc(AccountInfoString(ACCOUNT_SERVER)),
      (int)(TimeGMT() - TimeCurrent()),
      UtcIso(TimeGMT()));
  }
//+------------------------------------------------------------------+
void HandleRequest(const string msg)
  {
   string action = JsonStr(msg, "action", "");
   string reply  = "";
   if(action == "PING")
      reply = PingReply();
   else if(action == "ACCOUNT")
      reply = AccountJsonFlat();
   else if(action == "BALANCE")
      reply = StringFormat(
         "{\"error\":false,\"balance\":%.2f,\"equity\":%.2f,\"margin\":%.2f,"
         "\"margin_free\":%.2f,\"utc\":\"%s\"}",
         AccountInfoDouble(ACCOUNT_BALANCE),
         AccountInfoDouble(ACCOUNT_EQUITY),
         AccountInfoDouble(ACCOUNT_MARGIN),
         AccountInfoDouble(ACCOUNT_MARGIN_FREE),
         UtcIso(TimeGMT()));
   else if(action == "LISTSYMBOLS")
      reply = ListSymbolsReply();
   else if(action == "SYMBOLINFO")
      reply = SymbolInfoReply(JsonStr(msg, "symbol", ""));
   else if(action == "M1")
      reply = M1Reply(JsonStr(msg, "symbol", ""), (int)JsonLong(msg, "count", 60));
   else
      reply = StringFormat(
         "{\"error\":true,\"error_code\":\"unknown_or_forbidden_action\","
         "\"action\":\"%s\",\"utc\":\"%s\"}",
         Esc(action), UtcIso(TimeGMT()));
   if(DebugLog)
      Print("ATS_Bridge: ", action, " -> ", StringSubstr(reply, 0, 120));
   g_sock.send(reply, true);
  }
//+------------------------------------------------------------------+
void OnTimer()
  {
   ZmqMsg request;
   g_sock.recv(request, true);        // non-blocking poll, one req per tick
   if(request.size() > 0)
      HandleRequest(request.getData());
  }
//+------------------------------------------------------------------+
