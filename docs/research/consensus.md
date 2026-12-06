# Strategy consensus wiring (R6.2) — PROMOTED set only

Date: 2026-12-06. Source of truth: `learning/rules_registry.json` (status field).
Every promoted rule is wrapped by `strategy-library/validated.py::ValidatedRuleStrategy`
and votes in `strategies.evaluate_all()` alongside the four PA strategies.
G9 (strategy consensus) counts independent agreeing voters — promoted
strategies count exactly like PA voters. Candidate and retired rules never vote.

## Promoted set (post R4/R5 evidence)

**None.** All 20 registry entries are retired or untested (see
`docs/research/cards/<id>.md` for verbatim per-rule evidence and reasons).
The >=6 promotion target (R6) was NOT met; AD-015 records the finding.

## Consensus behaviour with an empty promoted set

- `validated.default_validated_strategies()` returns an empty list —
  `evaluate_all()` degrades gracefully to the four PA strategies alone
  (wired in `strategies.py`; a stderr note is printed, never a crash).
- G9 still applies to the PA strategies (min 2 independent agreeing voters).
- Nothing executes from candidate/retired rules — enforced by tests
  (`tests/test_validated.py`) and by the registry being the single source.
- The R7 dry-run (`docs/research/paper_campaign.md`) exercised the full stack
  on the strongest RETIRED rule for evidence only; it never enables trading.

## Consensus pairs observed in the R7 dry-run

The dry-run journal (`docs/research/paper_journal/decisions.jsonl`) shows the
realized vote pairs on PASS candidates: `validated:RY-MA-CROSS-50-200` plus one
or more PA strategies (TrendPullback / ZoneRetest being the most frequent
co-signers). These are evidence rows only — no live consensus is enabled
without a promoted set.

## Wiring tests

`tests/test_validated.py` asserts: the promoted set (possibly empty) loads;
every promoted rule cites run ids and a committed PROMOTED card with
n>=200, PF>=1.3, WR>=0.50; voters implement the Strategy interface.
