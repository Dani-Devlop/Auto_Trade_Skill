//+------------------------------------------------------------------+
//|                                     ATS_BridgeV9OrderV2.mq5      |
//|   Auto_Trade_Skill — v70.1 R259 EA ALLOWLIST EXPANSION (build-only)|
//|   (c) Dani-Devlop — https://github.com/Dani-Devlop/Auto_Trade_Skill|
//+------------------------------------------------------------------+
// R259 (v70.1 NC2): ADDITIVE from v9.00 (v1 retained as fallback, never
// deleted). Changes vs v9.00, NOTHING else:
//   1. InpAllowSyms widened: 12 FX pairs (cost-table universe) + XAUUSD/XAGUSD
//      = 14 symbols. BTCUSDT/ETHUSDT EXCLUDED (MT5 symbol naming differs;
//      no registry cells on them yet — disclosed). Widens demo fill
//      opportunity beyond the 3 v1 symbols.
//   2. PONG now carries allow_syms + max_open (EA-truth verification; callers
//      must not trust config-side mirrors).
//   3. version 9.10.
// UNCHANGED: InpMaxLots 0.01 (TINY_SIZE_ACK), InpMaxOpen 1, guards G1-G5,
// port 15558, compact-JSON protocol, OnTimer REP servicing.
// STATUS: BUILD-ONLY until compiled 0-errors on device AND attached AND
// PONG-verified with the v2 allowlist; v1 .ex5 remains attached until then.
//+------------------------------------------------------------------+
#property copyright "Dani-Devlop"
#property version   "9.10"
#property description "v70.1 R259 guarded DEMO-ONLY order bridge (ZMQ_REP 15558; TINY 0.01 cap; 14-symbol allowlist)"
// P7 PREREG AMEND-1 sec D (committed BEFORE deploy): the committed V8 system
// is OrderSend-free; TD5 "execute first demo trade" therefore ships as
// BUILD-ONLY this cycle. This file is the guarded order path — compiled on
// device (metaeditor64) but NOT attached (chart attach + EnableOrders input
// = owner VNC step, per DEMO_RUNBOOK). NO order is placed by the agent.
//
// STRUCTURAL GUARDS (all must pass; any failure = refusal, nothing trades):
//   G1 demo-only: ACCOUNT_TRADE_MODE == ACCOUNT_TRADE_MODE_DEMO (else refuse)
//   G2 EnableOrders input must be true (default false; owner sets at attach)
//   G3 lots <= MaxLots (default 0.01 = TINY_SIZE_ACK cap; hard floor)
//   G4 symbol in AllowSymbols list (default "USDJPY,XAUUSD,XAGUSD" = the
//      4 R224 BH-survivor base symbols, 1 on the owner's FX list)
//   G5 open positions with Magic < MaxOpenPositions (default 1) => refuse
//   G6 ZMQ_REP lockstep on tcp://*:15558 (SEPARATE from the DATA bridge
//      15557; the DATA bridge stays untouched DATA-ONLY)
//
// WIRE (single JSON text frames, REQ/REP lockstep):
//   {"action":"PING"} -> {"status":"PONG","demo":true,...}
//   {"action":"ACCOUNT"} -> {"status":"OK","data":{login,balance,equity,
//                          currency,trade_mode,server}}
//   {"action":"POSITIONS"} -> {"status":"OK","data":[...positions with Magic]}
//   {"action":"ORDER","side":"BUY"|"SELL","symbol":"USDJPY","lots":0.01,
//    "sl_pips":30,"tp_pips":90,"key":"TRACKAS-013"}
//     -> {"status":"ORDER_OK","ticket":N,"price":x,"lots":0.01}
//      | {"error":true,"error_code":"<guard_name>","detail":"..."}
//   anything else -> {"error":true,"error_code":"unknown_or_forbidden_action"}
//
// SL/TP: computed from pips (pip = 10*point when digits in {3,5} else point).
// Client-side latency measured end-to-end; slippage = |fill - request-time
// mid/last| disclosed by the caller (R36 execution-realism fields).
//
// STATUS: AUTHORED-UNTESTED until metaeditor64 compile (R105 pattern) and
// owner attach. If compile fails after bounded tries the system stays
// WAITING_FOR_EA — nothing faked (R51).
//+------------------------------------------------------------------+
#property copyright "Dani-Devlop"
#property version   "9.00"
#property description "P7 TD5 guarded DEMO-ONLY order bridge (ZMQ_REP 15558; TINY 0.01 cap)"

#include <Zmq/Zmq.mqh>
#include <Trade\Trade.mqh>

input string InpBindHost   = "*";      // bind host ("*" = bind)
input int    InpPort       = 15558;    // REP port (order protocol; DATA stays 15557)
input double InpMaxLots    = 0.01;     // hard TINY cap (TINY_SIZE_ACK)
input int    InpMaxOpen    = 1;        // max open positions with Magic
input long   InpMagic      = 700700;   // order magic
input string InpAllowSyms  = "USDJPY,EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,AUDJPY,EURJPY,GBPJPY,CADJPY,CHFJPY,XAUUSD,XAGUSD"; // R259 v2: 12 FX + XAU/XAG = 14 (cost-table universe + registry)
input bool   InpEnableOrders = false;  // MUST be set true at attach (owner VNC step)

Context g_ctx("ATS_V9_ORDER");
Socket  g_sock(g_ctx, ZMQ_REP);
CTrade  g_trade;

bool BindSocket() {
   return(g_sock.bind("tcp://" + InpBindHost + ":" + IntegerToString(InpPort)));
}

bool IsDemoAccount() {
   return((ENUM_ACCOUNT_TRADE_MODE)AccountInfoInteger(ACCOUNT_TRADE_MODE)
          == ACCOUNT_TRADE_MODE_DEMO);
}

string JsonStr(const string k, const string v) {
   return("\"" + k + "\":\"" + v + "\"");
}
string JsonNum(const string k, const double v, const int dig) {
   return("\"" + k + "\":" + DoubleToString(v, dig));
}

double PipSize(const string sym) {
   const double point = SymbolInfoDouble(sym, SYMBOL_POINT);
   const int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   if(digits == 3 || digits == 5) return(10.0 * point);
   return(point);
}

int OpenCountMagic(const string sym) {
   int cnt = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--) {
      const ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) == sym &&
         PositionGetInteger(POSITION_MAGIC) == InpMagic) cnt++;
   }
   return(cnt);
}

bool SymbolAllowed(const string sym) {
   string list = InpAllowSyms;
   StringReplace(list, " ", "");
   string parts[];
   const int n = StringSplit(list, ',', parts);
   for(int i = 0; i < n; i++) if(parts[i] == sym) return(true);
   return(false);
}

string HandleOrder(const string body) {
   // minimal JSON field extraction (single-frame flat JSON only)
   string side = "", sym = "", key = "";
   double lots = 0, sl_pips = 0, tp_pips = 0;
   ExtractField(body, "side", side);
   ExtractField(body, "symbol", sym);
   ExtractField(body, "key", key);
   ExtractNum(body, "lots", lots);
   ExtractNum(body, "sl_pips", sl_pips);
   ExtractNum(body, "tp_pips", tp_pips);

   if(!InpEnableOrders)
      return("{\"error\":true,\"error_code\":\"G2_enable_orders_false\"}");
   if(!IsDemoAccount())
      return("{\"error\":true,\"error_code\":\"G1_not_demo_account\"}");
   if(side != "BUY" && side != "SELL")
      return("{\"error\":true,\"error_code\":\"G_side_invalid\"}");
   if(sym == "" || !SymbolAllowed(sym))
      return("{\"error\":true,\"error_code\":\"G4_symbol_not_allowed\"}");
   if(lots <= 0 || lots > InpMaxLots + 1e-9)
      return("{\"error\":true,\"error_code\":\"G3_lots_over_tiny_cap\"}");
   if(OpenCountMagic(sym) >= InpMaxOpen)
      return("{\"error\":true,\"error_code\":\"G5_max_open_positions\"}");
   if(sl_pips <= 0 || tp_pips <= 0)
      return("{\"error\":true,\"error_code\":\"G_sl_tp_required\"}");

   const double pip = PipSize(sym);
   if(!SymbolSelect(sym, true))
      return("{\"error\":true,\"error_code\":\"G_symbol_select_failed\"}");
   const double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
   const double bid = SymbolInfoDouble(sym, SYMBOL_BID);
   if(ask <= 0 || bid <= 0)
      return("{\"error\":true,\"error_code\":\"G_no_quotes\"}");

   const int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   double price, sl, tp;
   if(side == "BUY") {
      price = ask;
      sl = NormalizeDouble(price - sl_pips * pip, digits);
      tp = NormalizeDouble(price + tp_pips * pip, digits);
      g_trade.SetExpertMagicNumber(InpMagic);
      if(!g_trade.Buy(lots, sym, 0.0, sl, tp, "P7TD5 " + key))
         return("{\"error\":true,\"error_code\":\"trade_buy_failed\",\"detail\":\"" +
                g_trade.ResultRetcodeDescription() + "\"}");
   } else {
      price = bid;
      sl = NormalizeDouble(price + sl_pips * pip, digits);
      tp = NormalizeDouble(price - tp_pips * pip, digits);
      g_trade.SetExpertMagicNumber(InpMagic);
      if(!g_trade.Sell(lots, sym, 0.0, sl, tp, "P7TD5 " + key))
         return("{\"error\":true,\"error_code\":\"trade_sell_failed\",\"detail\":\"" +
                g_trade.ResultRetcodeDescription() + "\"}");
   }
   const ulong deal = g_trade.ResultDeal();
   const double fill = g_trade.ResultPrice();
   return("{\"status\":\"ORDER_OK\"," + JsonNum("ticket", (double)deal, 0) + "," +
          JsonNum("price", fill, digits) + "," + JsonNum("lots", lots, 2) + "," +
          JsonStr("symbol", sym) + "," + JsonStr("side", side) + "," +
          JsonStr("key", key) + "," + JsonStr("magic", IntegerToString(InpMagic)) + "}");
}

void ExtractField(const string body, const string k, string &out) {
   const string pat = "\"" + k + "\":\"";
   const int i = StringFind(body, pat);
   if(i < 0) return;
   const int s = i + StringLen(pat);
   const int e = StringFind(body, "\"", s);
   if(e > s) out = StringSubstr(body, s, e - s);
}
void ExtractNum(const string body, const string k, double &out) {
   const string pat = "\"" + k + "\":";
   const int i = StringFind(body, pat);
   if(i < 0) return;
   const int s = i + StringLen(pat);
   int e = s;
   while(e < StringLen(body)) {
      const ushort c = StringGetCharacter(body, e);
      if((c >= '0' && c <= '9') || c == '.' || c == '-' || c == '+') e++;
      else break;
   }
   if(e > s) out = StringToDouble(StringSubstr(body, s, e - s));
}

string Handle(const string body) {
   string action = "";
   ExtractField(body, "action", action);
   if(action == "PING") {
      string list = InpAllowSyms;
      StringReplace(list, " ", "");
      return("{\"status\":\"PONG\",\"demo\":" + (IsDemoAccount() ? "true" : "false") +
             ",\"orders_enabled\":" + (InpEnableOrders ? "true" : "false") +
             ",\"max_lots\":" + DoubleToString(InpMaxLots, 2) + ",\"port\":" +
             IntegerToString(InpPort) + ",\"version\":\"9.10\"" +
             ",\"max_open\":" + IntegerToString(InpMaxOpen) +
             ",\"allow_syms\":\"" + list + "\"}");
   }
   if(action == "ACCOUNT") {
      return("{\"status\":\"OK\",\"data\":{" +
             JsonStr("login", IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))) + "," +
             JsonStr("server", AccountInfoString(ACCOUNT_SERVER)) + "," +
             JsonStr("currency", AccountInfoString(ACCOUNT_CURRENCY)) + "," +
             JsonNum("balance", AccountInfoDouble(ACCOUNT_BALANCE), 2) + "," +
             JsonNum("equity", AccountInfoDouble(ACCOUNT_EQUITY), 2) + "," +
             JsonStr("trade_mode", IntegerToString(AccountInfoInteger(ACCOUNT_TRADE_MODE))) + "}}");
   }
   if(action == "POSITIONS") {
      string items = "";
      for(int i = PositionsTotal() - 1; i >= 0; i--) {
         const ulong ticket = PositionGetTicket(i);
         if(ticket == 0) continue;
         if(PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
         if(items != "") items += ",";
         items += "{\"ticket\":" + IntegerToString((long)ticket) + "," +
                  JsonStr("symbol", PositionGetString(POSITION_SYMBOL)) + "," +
                  JsonStr("side", PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? "BUY" : "SELL") + "," +
                  JsonNum("lots", PositionGetDouble(POSITION_VOLUME), 2) + "," +
                  JsonNum("price_open", PositionGetDouble(POSITION_PRICE_OPEN), 5) + "}";
      }
      return("{\"status\":\"OK\",\"data\":[" + items + "]}");
   }
   if(action == "ORDER") return(HandleOrder(body));
   return("{\"error\":true,\"error_code\":\"unknown_or_forbidden_action\"}");
}

int OnInit() {
   if(!BindSocket()) {
      Print("V9ORDER bind FAILED on ", InpPort);
      return(INIT_FAILED);
   }
   EventSetMillisecondTimer(100);   // v45 pattern: REP serviced from OnTimer
   Print("V9ORDER bound tcp://*", InpPort,
         " demo=", IsDemoAccount() ? "true" : "false",
         " orders_enabled=", InpEnableOrders ? "true" : "false",
         " max_lots=", DoubleToString(InpMaxLots, 2),
         " (guards G1-G5 armed; DATA bridge 15557 untouched)");
   return(INIT_SUCCEEDED);
}

void OnDeinit(const int reason) {
   EventKillTimer();
   const string uri = "tcp://" + InpBindHost + ":" + IntegerToString(InpPort);
   g_sock.unbind(uri);   // v45 pattern: unbind requires the bound uri
}

void OnTimer() {
   ZmqMsg request;
   g_sock.recv(request, true);              // non-blocking poll (v45 pattern)
   if(request.size() > 0)
      g_sock.send(Handle(request.getData()), true);
}
