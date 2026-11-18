# ECOS-E:13 — Condition Evaluation Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-5 Condition Evaluation Realisation. Runtime **evaluation** of capability
conditions (configuration, deployment, reachability, durability, continuity
scopes) against caller-supplied facts. The tranche evaluates conditions; it
does not assign trust and does not adjudicate provider-declared conditions.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `ConditionFacts` — one caller-supplied mapping per condition kind
  (configuration / deployment / reachability / continuity / durability).
  The evaluator compares expressions to these facts only; it fetches
  nothing, probes nothing, trusts nothing.
- **Controlled machine-evaluable grammar** — everything else is
  `UNEVALUABLE` and surfaced loudly, never guessed:
  - `key=value` — equality under a deterministic normal form (booleans map
    to `true`/`false`; strings stripped and lower-cased); an absent key is
    UNSATISFIED.
  - `key!=value` — inequality; an absent key *satisfies* the inequality.
  - `key` — presence in the facts section and non-`None`.
  - `!key` — absence from the facts section.
  - Expressions outside the grammar (e.g. prose durability conditions) are
    `UNEVALUABLE` with an `E13-CND-002` *warning* diagnostic attached —
    loud, never silently waived, never guessed.
- `ConditionEvaluator.evaluate(conditions, facts)` — per-condition outcomes
  (`ConditionOutcome`: kind, expression, state, reason) plus diagnostics.
- `ConditionEvaluator.require(requirements, facts)` — caller-stated
  requirements; any UNSATISFIED or UNEVALUABLE outcome raises
  `ConditionEvaluationError` (`E13-CND-001`) — required conditions are
  never silently waived.
- `ConditionRequirement(kind, expression)` — construction-loud: invalid
  kinds and empty expressions rejected (`E13-CND-000`).
- States are evaluation facts (`ConditionState`: SATISFIED / UNSATISFIED /
  UNEVALUABLE), not governance verdicts.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestConditionEvaluation`:

| ID | Requirement | Evidence |
|----|-------------|----------|
| COND-1 | Condition evaluation implemented | All four grammar forms exercised: equality, inequality, presence, absence (`test_cond_1_*`). |
| COND-2 | Configuration conditions evaluated | `test_cond_2_configuration_and_deployment_kinds_evaluated` (with normalisation of case/whitespace). |
| COND-3 | Deployment conditions evaluated | Same test, deployment scope; boolean normalisation (`test_cond_3_boolean_normalisation`). |
| COND-4 | Continuity conditions evaluated | `test_cond_4_continuity_conditions_evaluated` (continuity + durability scopes); continuity facts auto-populated from provider descriptors in resolution tests. |
| COND-5 | Condition tests pass | Prose is UNEVALUABLE and surfaced loudly (`test_cond_5_prose_is_unevaluable_and_surfaced_loudly`); `require()` raises `E13-CND-001` for unsatisfied and unevaluable requirements (`test_cond_5_require_fails_loudly`). |

## Determinations

1. Condition **expression** was realised in E:12; E:13 realised condition
   **evaluation** — while condition **adjudication** remains external
   (E:12/E:13 non-scope discipline preserved).
2. The grammar is deliberately small and total: every expression produces
   exactly one of SATISFIED / UNSATISFIED / UNEVALUABLE — no partial
   evaluation, no heuristic interpretation of prose.
3. Provider-declared prose conditions (the file provider's
   `durability_conditions`) evaluate UNEVALUABLE and surface as warnings;
   they are never treated as satisfied.
