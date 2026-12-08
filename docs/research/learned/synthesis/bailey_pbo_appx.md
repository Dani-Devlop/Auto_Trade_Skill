# Synthesis: Mathematical Appendices to PBO

Source: committed distillation (chunk 1, p.1-8 = 100% accounting). Native frame: validation of the PBO estimator itself.

## Book thesis (own words)
CSCV's PBO is benchmarked against planted-trial Monte Carlo (PBO 1.0 / 0.7-0.8 / 0.1-0.2 for planted SR 0/1/2, rising with N, falling with T) and an EVT/Gumbel max-IS-SR benchmark; mean abs error 2.1%, max 9.9%, always conservative-side. PBO rises with trial count N and falls with sample length T - both must be disclosed.

## Doctrine mapping (S5)
### Validation
- [1-3] Planted-trial benchmark design (process)
- [4-6] EVT Gumbel split at 2*SR-tilde into phi1/phi2 (parameter)
- [7-8] CSCV vs EVT: mean abs err 2.1%, max 9.9%, conservative bias (analysis)

## Playbook candidates
- BPA-PBO-SENSITIVITY [1-8]: report PBO sensitivity to N and T in our battery

## Open questions
- none beyond main-paper integration.