# Synthesis: Advances in Financial Machine Learning (Lopez de Prado) — ORIGINAL

Source: committed distillation (chunks 1-2, PDF p.1-393 = 100% accounting, 300 actionable). Native frame: ML research factory for finance.

## Book thesis (own words)
Generic ML fails in finance because labels overlap, samples are not IID, and backtests overfit. The remedy is an industrial pipeline: structure data into information-driven bars, label with volatility-scaled triple barriers, size bets via meta-labeling probabilities, weight samples by uniqueness, fractionally differentiate features (FFD d~0.35 keeps memory), validate with purged/embargoed K-fold and CPCV, select features by MDI/MDA/SFI (never by backtest), size positions from predicted probabilities, derive optimal trading rules from O-U fits instead of simulated backtests, allocate with HRP, and report PSR/DSR/PBO with every trial disclosed.

## Doctrine mapping (S5)
### Entry
- [chunk1] CUSUM event filter -> triple-barrier labels (vol-scaled PT/SL/horizontal) (setup)
- [chunk1] Meta-labeling: primary signal gives side; ML model gives size/filter (setup)
### Exit
- [chunk1] Barrier touch = exit; horizontal barrier timed exit (rule)
### Sizing
- [chunk2] m = 2Z[z]-1 from predicted prob; average over overlapping bets; discretize; sigmoid limit price (process)
### Risk
- [chunk2] Strategy risk P[p < p*] <= 0.05 gate distinct from portfolio risk (rule)
### Validation
- [chunk1] Purged K-fold CV + ~1% embargo on overlapping labels (process)
- [chunk1] FFD d~0.35 for ES: stationarity without memory loss (parameter)
- [chunk2] PSR/DSR with skew/kurtosis; PBO via CSCV; record ALL trials (checklist)
- [chunk2] CPCV paths (N=phi+1, k=2) for Sharpe distribution (process)
### Microstructure
- [chunk2] Tick rule, Roll, Corwin-Schultz, Kyle/Amihud/Hasbrouck lambda, PIN/VPIN features (analysis)
### Operations
- [chunk2] HRP: tree cluster -> quasi-diagonalize -> recursive bisection, no covariance inversion (process)
- [chunk2] mpPandasObj multiprocessing engine; HDF5 storage (process)

## Playbook candidates
- LDP-TRIPLE-BARRIER [chunk1]: vol-scaled triple-barrier labeling for FX/crypto events
- LDP-META-LABEL [chunk1]: meta-labeling filter/size on top of PA signals (fits our PA core)
- LDP-PURGED-CV [chunk1]: purged + embargoed walk-forward in our battery
- LDP-FFD [chunk1]: fractional differentiation for feature memory
- LDP-OTR [chunk2]: O-U derived PT/SL grid instead of overfit backtests
- LDP-HRP [chunk2]: HRP allocation across promoted strategies
- LDP-BETSIZE-PROB [chunk2]: probability-based sizing with averaging + discretization

## Open questions
- FFD + triple-barrier integration into our event-driven backtester; HRP vs current equal-weight book.