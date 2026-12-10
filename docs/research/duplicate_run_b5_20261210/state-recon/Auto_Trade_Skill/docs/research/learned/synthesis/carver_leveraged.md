# Synthesis: Leveraged Trading (Carver)

Source: committed distillation (chunks 1-3, EPUB lines 1-6273 = 100% accounting, 46 actionable blocks). Cites = section names + epub lines. Native frame: beginner-safe leveraged trading, small accounts.

## Book thesis (own words)
Leverage is borrowing, doubling costs as well as wins, so the leverage decision dominates; retail losses (81-89%) trace to overconfidence, over-betting, overtrading. Product choice follows capital: FX/spread bets/CFDs for small accounts (dated variants for infrequent traders), futures only with larger capital; brokers chosen on execution policy, regulation, and true all-in cost. The Starter System fixes everything beginners ruin: MAC 16/64, 12% risk target (lowest of four ceilings = half-Kelly), stop = 0.5 annual-vol fraction trailing from high-watermark (6% capital at risk per trade), cost speed-limit 0.08 (SR/3). Expected return 3.9-4.9%/yr is honest, not exciting - that is the point.

## Doctrine mapping (S5)
### Entry
- [Ch5] MAC 16/64 entry; later top-down weights 50/25/25 (MAC/breakout/carry) (setup)
- [Ch7] Add cheapest uncorrelated instrument per class, speed-limit-clean (process)
### Exit
- [Ch5-6] Trailing stop 0.5 x annual vol (price units), ratchet-only, daily-close trigger (rule)
### Sizing
- [Ch4-5] Sizing chain Formulas 4->14->15-18->21-24: leverage -> exposure -> target -> capital/stops (process)
- [Ch5] Risk target = half-Kelly, capped 12% starter / 25-30% advanced (parameter)
- [Ch9-10] Continuous trading: scale by forecast strength (+/-20 cap, 10% no-trade buffer) (parameter)
### Risk
- [Ch4] Cost speed-limit 0.08 = SR/3 else reject instrument/product/rule (rule)
- [Ch10] No-stop continuous trading gains SR but NOT significantly - never raise risk target for it (exception)
- [Ch2] Sizing rules are never overridden; split capital across brokers (checklist)
### Validation
- [Ch5] Dispersion of pre-cost SRs means instruments are chosen by cost affordability, not returns (analysis)
- [Ch11] Recalibrate only from conservative live-performance ratios (process)
### Psychology
- [Epilogue] The semi-sucker stage (luck mistaken for skill) is the real killer (principle)

## Playbook candidates
- CL-MAC-16-64 [Ch5]: 16/64 moving-average crossover trend system, daily, with cost gate
- CL-STOP-TRAIL-0.5 [Ch5-6]: 0.5-annual-vol trailing stop from high-watermark, ratchet-only
- CL-IDM-DIVERSIFY [Ch7-8]: instrument diversification multiplier; add cheapest uncorrelated assets first
- CL-FORECAST-SCALE [Ch9-10]: continuous forecast-scaled positions, 10% buffer
- CL-BROKER-CHECK [Ch2]: execution-policy/regulation/cost broker checklist

## Open questions
- Map Carver speed-limit to our cost-adjusted EV ranking; IDM derivation reuse for our multi-strategy book.