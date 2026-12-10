# Synthesis: Day Trading and Swing Trading the Currency Market (Kathy Lien)

Source: committed distillation (chunks 1-3, pdf p.1-292 = 100% accounting, 217 actionable, 466 entries). Native frame: FX strategy playbook — macro regime overlay + parameterized technical setups; cites are pdf pages (book = pdf − 14). This is the doctrine's FX-SETUP source: trade templates with entry/stop/target arithmetic, gated by regime and event filters.

## Book thesis (own words)
FX profitability starts from structure and regime, not signals: the OTC market concentrates liquidity in the London session and the 8am-12pm EST overlap (p.68-73), so timing and pair selection are first-order decisions. Macro models (BOP, PPP, IRP, monetary, real-rate differential) set directional bias; data releases move EURUSD in measured windows — NFP 124 pips in 20 minutes, 193 on the day (2004), with adjustment complete inside 15-30 minutes (p.76-79) — so event exposure must be sized by release type and traded inside the window. The technical core is regime-gated: ADX/Bollinger/risk-reversal state decides trend-join vs range-fade, and every setup carries fixed pip arithmetic — DBB closes with 65-pip stops and +50/+195 targets, double-zero fades 10-15 pips before the figure with 20-pip stops, the fader needs ADX < 20 and a 15-pip false sweep (p.113-162). Risk doctrine is uniform: 2:1 reward-to-risk, ≤2% equity per trade, breakeven stops once 1R is reached, stops at confluence never overridden (p.101-103). The derivative layer adds positioning (25-delta risk reversals) and volatility term structure as real-time regime switches, plus per-currency central-bank and commodity templates (gold-AUD ~0.80, oil-CAD, dairy-NZD) that filter direction (p.191-281).

## Doctrine mapping (S5)
### Entry
- [92] Journal breakout: buy-stop prior-day high, 50-day SMA stop, Fib/Bollinger/trailing-low ladder (rule)
- [121-124] DBB new trend: close beyond 1-SD band after two candles; 65-pip stop; +50/+195 (rule)
- [126-127] Double-zero fade 10-15 pips before figure, 20-pip stop beyond (rule)
- [131-133] Real deal: GBPUSD 6-7 GMT stop-run ≥25 pips, entry 10 beyond opposite extreme, 35-pip stop (rule)
- [137-139] Inside-day ×2 stop-entry bracket (rule)
- [149-151] 20-day high → 2-day low → buy the break within 3 days (rule)
- [157-162] Perfect-order entry 5 candles after stack + ADX > 20 rising (rule)

### Exit
- [101] Breakeven stop once profit = initial risk; SAR swap (rule)
- [117, 124] Half at 1R → BE, rest 2R or trail; +50/+195 fixed targets (rule)
- [208] Range exits forced when ST vol collapses adversely (rule)

### Risk
- [103] RR ≥ 2:1; risk ≤ 2% equity per trade (rule)
- [93] Stops at confluence (50-day MA + 61.8% Fib), never overridden — journal failures −150/−135 pips (warning)
- [82-84] Correlation guard: block same-direction entries at |corr| > 0.9 (rule)

### Regime / analysis
- [90, 95] ADX(14) < 20 falling = range; > 25 rising = trend; DBB band position as regime switch (rule)
- [206] ST vs LT implied vol: ST << LT breakout watch; ST >> LT range (rule)
- [201-204] Risk reversal extremes = contrarian zones (rule)
- [79] News window 15-30 min; [76-78] NFP full size / GDP half size (parameter)

### Macro / intermarket
- [47, 55-62] BOP, PPP, IRP, monetary, real-rate models (analysis)
- [167-174] Carry regime: risk aversion proxy via bond spreads; ≥6-month horizon; unwind triggers (rule)
- [191-196] Commodity leads (gold-AUD 0.83, oil-CAD 0.67) + 10-yr differential trend rule (analysis)
- [219-281] Per-currency central-bank template + event calendar (NFP first Friday, ISM leads, FOMC pressers) (analysis)
- [209-215] Intervention triple rule: with warnings, never against, mandatory stops (rule)

### Psychology / system design
- [87-88] Three-part trading journal as the discipline backbone (principle)
- [50-52] Surprise-vs-price divergence plot (15 indicators, 20-day regression) for perception trades (analysis)
