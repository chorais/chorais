# M.5.4.F Response Handoff Contract Validation (F-3)

Generated: 2026-10-06T09:34:04.373149+00:00

## Proposed fields and sources

- `completion_status` — derived: 'truncated' iff done_reason == 'length' else 'complete'
- `done_reason` — provider raw_summary.done_reason (bridge metadata — already recorded per row)
- `truncated` — derived: done_reason == 'length'
- `completion_tokens` — provider raw_summary.eval_count (bridge metadata — already recorded per row)
- `completion_budget` — request execution parameters max_tokens (resolved budget — already recorded per row)
- `container_type` — observational classification of the output text (analysis-side; structural)

## Candidate additional fields

- `prompt_eval_count` — provider raw_summary.prompt_eval_count (already recorded per row; zero-cost addition)
- `budget_source` — NOT carried per-row across the delegated boundary today — the resolved source (max_tokens_source) lives in the executor-internal request payload only. Deterministically derivable from configuration (census evidence); a per-row provenance field would require threading execution_parameters.

## Coverage

| model | rows | proposed fields satisfied | coverage | budget==1024 all rows | prompt_eval_count obtainable |
|---|---|---|---|---|---|
| model-a | 336 | 336 | 1.0 | True | True |
| model-b | 336 | 336 | 1.0 | True | True |

**Verdict**: IMPLEMENTABLE: every proposed field is obtainable from metadata the delegated crossing already returns (no provider or bridge change required). The runtime today does not assemble this contract as a first-class response object — adoption is a Chorais-side packaging decision (F-3 validation, not redesign).

**Recommendation**: Adopt the six proposed fields as the minimum handoff contract; add prompt_eval_count (zero-cost, already present in bridge metadata). Defer budget_source threading: the source is deterministic from configuration (budget-resolution-matrix-m54f.json) and per-row carriage would expand the delegated contract.
