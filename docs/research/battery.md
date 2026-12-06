# Battery report (R5) — 1,000,000+ simulated trades

run batch count: 1 (checkpointed, resume-safe; state `data/battery_state.json`)
**Total simulated trades: 5511822** = 27422 real event-driven replays + 5484400 Monte Carlo bootstrap trades

## Honesty note

Real replays are event-driven runs on real historical data (committed evidence in `docs/research/trades/<id>.json`, sha256-manifested). Monte Carlo paths RESAMPLE the real per-trade R-multiples of each rule cell (deterministic seeds per batch) to simulate equity-path uncertainty — they do NOT invent new market data. The real/MC split is reported everywhere.

## Per-rule cells

| rule | real n | win rate | PF (R-units) | MC paths | MC trades | MC p50 final | MC median DD%% | MC ruin paths |
|---|---|---|---|---|---|---|---|---|
| BP-MA-CROSS-10-20 | 1994 | 31.4% | 0.319 | 200 | 398800 | 0.0 | 100.0 | 0 |
| BP-MA-RIBBON-10-20-50 | 2044 | 31.1% | 0.374 | 200 | 408800 | 0.0 | 100.0 | 0 |
| BROOKS-2ND-ENTRY | 473 | 33.0% | 0.516 | 200 | 94600 | 682.98 | 93.32 | 0 |
| ELDER-TRIPLE-SCREEN | 2845 | 29.6% | 0.301 | 200 | 569000 | 0.0 | 100.0 | 0 |
| ICT-FVG-RETRACE | 158 | 33.5% | 0.441 | 200 | 31600 | 4384.38 | 57.02 | 0 |
| ICT-OB-RETEST | 585 | 34.2% | 0.794 | 200 | 117000 | 3723.09 | 65.63 | 0 |
| ICT-SWEEP-RECLAIM | 2415 | 38.3% | 0.655 | 200 | 483000 | 15.58 | 99.85 | 0 |
| MURPHY-ADX25 | 2348 | 34.3% | 0.891 | 200 | 469600 | 1086.93 | 90.95 | 0 |
| MURPHY-MA-SLOPE | 1929 | 30.5% | 0.328 | 200 | 385800 | 0.0 | 100.0 | 0 |
| ORB-S-30M | 1703 | 39.8% | 0.818 | 200 | 340600 | 2038.97 | 81.66 | 0 |
| RY-INSIDEBAR-BREAK | 1499 | 35.6% | 0.825 | 200 | 299800 | 1205.73 | 89.34 | 0 |
| RY-MA-CROSS-50-200-STAGE | 16 | 50.0% | 3.299 | 200 | 3200 | 11340.48 | 2.82 | 0 |
| RY-MA-CROSS-50-200 | 317 | 21.1% | 0.507 | 200 | 63400 | 1709.39 | 85.06 | 0 |
| RY-MAE-20MA-CANDLE | 1601 | 31.2% | 0.338 | 200 | 320200 | 0.0 | 100.0 | 0 |
| SMB-FAILED-BREAK | 1811 | 36.7% | 0.533 | 200 | 362200 | 133.27 | 98.69 | 0 |
| SMB-RANGEBREAK | 1715 | 41.6% | 0.808 | 200 | 343000 | 2102.55 | 80.65 | 0 |
| SMB-RETEST-RECLAIM | 1257 | 33.7% | 0.639 | 200 | 251400 | 349.03 | 96.64 | 0 |
| TV-SUPERTREND-10-3 | 2712 | 30.6% | 0.658 | 200 | 542400 | 4.93 | 99.96 | 0 |

## Per-symbol real-trade breakdown

| symbol | real trades |
|---|---|
| BTCUSDT | 7688 |
| ETHUSDT | 7555 |
| USDCAD | 1513 |
| NZDUSD | 1495 |
| EURUSD | 1494 |
| EURJPY | 1479 |
| USDCHF | 1463 |
| GBPUSD | 1460 |
| AUDUSD | 1440 |
| USDJPY | 1412 |
| PAXGUSDT | 423 |

## Per-regime breakdown (real trades, 50SMA ±1%% deviation at entry)

| regime | trades |
|---|---|
| uptrend | 7597 |
| downtrend | 7453 |
| range | 12303 |
| warmup | 69 |

## Cost sensitivity & overfit diagnostics (from R4 cards)

- **ICT-SWEEP-RECLAIM**: PF(base) 0.655 -> PF(2x exec costs) 0.467 · cost-sensitivity 0.29 · perturbation mean PF 0.65 (std 0.03, stable False)
- **MURPHY-ADX25**: PF(base) 0.891 -> PF(2x exec costs) 0.775 · cost-sensitivity 0.13 · perturbation mean PF 0.88 (std 0.03, stable False)
- **RY-MA-CROSS-50-200-STAGE**: PF(base) 3.299 -> PF(2x exec costs) 3.193 · cost-sensitivity 0.03 · perturbation mean PF 3.17 (std 2.68, stable False)
- **ORB-S-30M**: PF(base) 0.818 -> PF(2x exec costs) 0.658 · cost-sensitivity 0.20 · perturbation mean PF 0.82 (std 0.01, stable False)
- **ELDER-TRIPLE-SCREEN**: PF(base) 0.301 -> PF(2x exec costs) 0.182 · cost-sensitivity 0.39 · perturbation mean PF 0.30 (std 0.02, stable False)
- **BP-MA-RIBBON-10-20-50**: PF(base) 0.374 -> PF(2x exec costs) 0.227 · cost-sensitivity 0.39 · perturbation mean PF 0.37 (std 0.03, stable False)
- **BROOKS-2ND-ENTRY**: PF(base) 0.516 -> PF(2x exec costs) 0.374 · cost-sensitivity 0.27 · perturbation mean PF 0.52 (std 0.04, stable False)
- **SMB-FAILED-BREAK**: PF(base) 0.533 -> PF(2x exec costs) 0.357 · cost-sensitivity 0.33 · perturbation mean PF 0.53 (std 0.04, stable False)
- **RY-MA-CROSS-50-200**: PF(base) 0.507 -> PF(2x exec costs) 0.368 · cost-sensitivity 0.27 · perturbation mean PF 0.67 (std 0.16, stable False)
- **ICT-OB-RETEST**: PF(base) 0.794 -> PF(2x exec costs) 0.625 · cost-sensitivity 0.21 · perturbation mean PF 0.80 (std 0.04, stable False)
- **TV-SUPERTREND-10-3**: PF(base) 0.658 -> PF(2x exec costs) 0.512 · cost-sensitivity 0.22 · perturbation mean PF 0.69 (std 0.08, stable False)
- **MURPHY-MA-SLOPE**: PF(base) 0.328 -> PF(2x exec costs) 0.197 · cost-sensitivity 0.40 · perturbation mean PF 0.33 (std 0.03, stable False)
- **ICT-FVG-RETRACE**: PF(base) 0.441 -> PF(2x exec costs) 0.271 · cost-sensitivity 0.39 · perturbation mean PF 0.42 (std 0.04, stable False)
- **RY-MAE-20MA-CANDLE**: PF(base) 0.338 -> PF(2x exec costs) 0.200 · cost-sensitivity 0.41 · perturbation mean PF 0.34 (std 0.02, stable False)
- **RY-INSIDEBAR-BREAK**: PF(base) 0.825 -> PF(2x exec costs) 0.640 · cost-sensitivity 0.23 · perturbation mean PF 0.81 (std 0.03, stable False)
- **SMB-RETEST-RECLAIM**: PF(base) 0.639 -> PF(2x exec costs) 0.444 · cost-sensitivity 0.31 · perturbation mean PF 0.62 (std 0.03, stable False)
- **SMB-RANGEBREAK**: PF(base) 0.808 -> PF(2x exec costs) 0.642 · cost-sensitivity 0.21 · perturbation mean PF 0.80 (std 0.02, stable False)
- **BP-MA-CROSS-10-20**: PF(base) 0.319 -> PF(2x exec costs) 0.189 · cost-sensitivity 0.41 · perturbation mean PF 0.33 (std 0.03, stable False)

## Artifact sha256 manifest

| artifact | sha256 |
|---|---|
| `data/battery_state.json` | `7b9d4cc16a68e16559bdcbb6c855d8d81820ef3d93625b0b3a7898d4257c1425` |
| `docs/research/trades/BP-MA-CROSS-10-20.json` | `479d80545697f4d01ffe0a82b667b1e8561249709b6fc589921d6d91c21c7c2b` |
| `docs/research/trades/BP-MA-RIBBON-10-20-50.json` | `5c5bf189c107a9f09dc6bd3963925140036b84df99ad30da4c9c745b905bb5b1` |
| `docs/research/trades/BROOKS-2ND-ENTRY.json` | `a90f91cd5e8bba8bbc20834b0859085e26dab8ba8fb134657d943e9177f651b1` |
| `docs/research/trades/ELDER-TRIPLE-SCREEN.json` | `06dee73dada7769d38cf223cc51f981e62efb6a37d2ebcb7c106468f896da735` |
| `docs/research/trades/ICT-FVG-RETRACE.json` | `a9ad85a341930a605e20b97c553579fc4d8a9d7b1dec2307d67c2348775eb09a` |
| `docs/research/trades/ICT-OB-RETEST.json` | `f3e719626b34ecdeaeceba72f67e68d831219027ad7d53d7a968765f565b2714` |
| `docs/research/trades/ICT-SWEEP-RECLAIM.json` | `bfb56d55b30ea1ce7d412b20452133880818661ecdb845c6f9437f37fb4ecb7d` |
| `docs/research/trades/MURPHY-ADX25.json` | `91408201739eb2d496622d1a68e99508055df6b0114eee5d7b283fb479db0678` |
| `docs/research/trades/MURPHY-MA-SLOPE.json` | `ebb37544213738ea276d5fe34b51f7e32d4739cdc2599c808b4d87adc4e14373` |
| `docs/research/trades/ORB-S-30M.json` | `639f62612f4dda28ec73f06e243621a7375201818f0dbe678ee042795ba965df` |
| `docs/research/trades/RY-INSIDEBAR-BREAK.json` | `21527985ce973b04fd4e9104d308ef95651498fe144b3a698d64b7931b7c3cb6` |
| `docs/research/trades/RY-MA-CROSS-50-200-STAGE.json` | `288d44e7f2fa6f13e904a78d2d4c2508ad3ddacc6e03a207e1002402d13b9d2b` |
| `docs/research/trades/RY-MA-CROSS-50-200.json` | `b3ae920a1b611c7eb28ae8062ab27aa6224eac8b80b2567fa2579d6d95f50143` |
| `docs/research/trades/RY-MAE-20MA-CANDLE.json` | `341aa0569c873ccbde5ab6552f0746ad0f1129c933b1b8b22bc77d118241c50b` |
| `docs/research/trades/SMB-FAILED-BREAK.json` | `5289b047eec6c36901210232e928aab1aba87e9e7400bf11770fb3c5135d1519` |
| `docs/research/trades/SMB-RANGEBREAK.json` | `5d842f328665f692e7c9b6f9a5d50626bc595ac47b9a549cec88aff653828a70` |
| `docs/research/trades/SMB-RETEST-RECLAIM.json` | `7b6297e3bb39ea794dc61aa76f7e084148f62768491b74cc82af76804df6c00a` |
| `docs/research/trades/TV-SUPERTREND-10-3.json` | `3df4d5519c10884cb519438202625b13ff2746f6b16ec201249a4e77f91d19bf` |
| `docs/research/cards/BP-MA-CROSS-10-20.json` | `ec23bd1a67d50df09ef306588016322d086c6ebf5d4980453b2c1287e84fa967` |
| `docs/research/cards/BP-MA-RIBBON-10-20-50.json` | `b401edcc1fbf6f17043d2c8ce129d557c0ec886707a7ab2f81c90671c6dbbf71` |
| `docs/research/cards/BROOKS-2ND-ENTRY.json` | `0568dc8f6c22d45c6745559115fe2450e838404062cd2111dc3e215968f4ca75` |
| `docs/research/cards/ELDER-TRIPLE-SCREEN.json` | `fcae7d5058c6214f380dc8f7d0420904b2679f77616e75929a5fd7bb8a40af68` |
| `docs/research/cards/ICT-FVG-RETRACE.json` | `8135d0969aba7096e6829c5fe445a70a3d998bb449256bda757ad047cae502f9` |
| `docs/research/cards/ICT-OB-RETEST.json` | `9967c1d4ff3daf16ba634cd03f6e3273a8b763c59b227c702844446cf15fdf66` |
| `docs/research/cards/ICT-SWEEP-RECLAIM.json` | `57b95af9ca9f95f4fa8d30b2fcad964bec12863520928fb6f26c3470ce500fe1` |
| `docs/research/cards/MURPHY-ADX25.json` | `d65223a05aa678f697ca02af57f9d731c1ad5b4bd071d57c90531bdad14fde2c` |
| `docs/research/cards/MURPHY-MA-SLOPE.json` | `081cbe6279c0943c17e7d9f290d2197a9dd2f9d7e3356a6c23f6e1039f3fed87` |
| `docs/research/cards/ORB-S-30M.json` | `48cddbd54d5a22f5501e606d9a5f5b6508be08ca322159679ded5932028a34dd` |
| `docs/research/cards/QP-FX-MOM-12M.json` | `985cf94d34d0cf5afe87dd92723ca2d40e723d29f96d5c20580070f58d8420a2` |
| `docs/research/cards/RY-INSIDEBAR-BREAK.json` | `a1768581ba877af280ef44cee352556332effa72a4322516e3641d56223153cc` |
| `docs/research/cards/RY-MA-CROSS-50-200-STAGE.json` | `7fb421c6f6f17e014c1e94add93236d35ef9074c77505902e3b05700f76698ea` |
| `docs/research/cards/RY-MA-CROSS-50-200.json` | `06118c647747012ad846ba57bc9ede3a24477f71086ce2c0e62b475bec22ff29` |
| `docs/research/cards/RY-MAE-20MA-CANDLE.json` | `7d3612cdf7f3e8d9566273aac515bf61b27699969cd0cc4af27e770c5b7fe15f` |
| `docs/research/cards/SMB-FAILED-BREAK.json` | `7ec22aa57f2cf65cb7f4b4f671eb7e37c9b50f853729d1ed164e2c65b4264e54` |
| `docs/research/cards/SMB-RANGEBREAK.json` | `4b4d547fb93ad85e09855390a89006130ff5c094b4b42c97c2eeef916e77c354` |
| `docs/research/cards/SMB-RETEST-RECLAIM.json` | `8e1ba2d0f2d029239aad178bf90e5dd4d89d98777896331ccaead728972d9682` |
| `docs/research/cards/TV-SUPERTREND-10-3.json` | `e7e7a3d39342d51830650da1ec0fb8a17191ee10bd59a3253b7538b1f42c6e75` |
