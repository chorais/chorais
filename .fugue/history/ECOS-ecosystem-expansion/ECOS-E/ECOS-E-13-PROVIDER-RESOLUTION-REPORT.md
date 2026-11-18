# ECOS-E:13 — Provider Resolution Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-3 Provider Resolution Realisation. Runtime resolution of an explicitly
named provider against identity, kind, capability requirements and condition
requirements, reading the registry **only** through the E:12 read-only
projection surface. No registration, admission or certification authority
is exercised (ADR-0093).

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `ProviderResolver(registry).resolve(provider_id, *, kind, requirements,
  condition_requirements, condition_facts)` — resolution order:
  1. **Identity** — lookup by explicit registry name; unknown names fail
     loudly with `E13-RES-001` (provider mismatch). There is no
     capability-driven lookup.
  2. **Kind** — when `kind` is supplied the registry-recorded kind must
     match; mismatch fails loudly with `E13-RES-002`.
  3. **Capability verification** — requirements negotiated against the E:12
     descriptor projected from the provider; unmet REQUIRED requirements
     raise `CapabilityNegotiationError` (`E13-NEG-001`).
  4. **Condition evaluation** — caller `condition_requirements` must
     evaluate SATISFIED against the supplied `ConditionFacts` (loud
     otherwise, `E13-CND-001`).
- **Continuity fact auto-population** — when the descriptor carries a
  continuity descriptor (e.g. the file provider's
  `continuity_class=restart-survivable`), the resolver seeds the continuity
  section of `ConditionFacts` from it, so continuity conditions evaluate
  against provider-declared facts without the caller restating them.
- **Provider-declared conditions are surfaced, never adjudicated** —
  declared condition expressions (e.g. the file provider's prose
  `durability_conditions`) are evaluated and attached to
  `ProviderResolution.conditions`; an unsatisfied declared condition
  produces a loud `E13-RES-005` *warning* diagnostic but does not by itself
  reject resolution — rejecting on a provider's own declared conditions
  would be a compliance/admissibility act, which E:13 does not own
  (explicit non-scope). Unevaluable declared expressions surface `E13-CND-002`
  warning diagnostics (never guessed).
- `ProviderResolution.explain()` — deterministic, inspectable resolution
  explanation (provider id/kind/version, nested negotiation, nested
  condition outcomes, diagnostics) — RES-4.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestProviderResolution`
(against a live `MemoryRegistry`):

| ID | Requirement | Evidence |
|----|-------------|----------|
| RES-1 | Resolution implemented | `resolve()` returns `ProviderResolution` with adapter, descriptor, negotiation, conditions. |
| RES-2 | Provider identity honoured | `test_res_2_provider_identity_honoured`; unknown provider `E13-RES-001` (`test_res_1_unknown_provider_fails_loudly`); kind mismatch `E13-RES-002` (`test_res_2_kind_mismatch_fails_loudly`). |
| RES-3 | Condition-aware resolution implemented | Capability requirements verified (`test_res_3_capability_requirements_verified`); unmet requirements loud (`test_res_3_unmet_capability_requirements_fail_loudly`); condition requirements satisfied/unsatisfied (`test_res_3_condition_requirements_satisfied` / `..._unsatisfied_fail_loudly`). |
| RES-4 | Resolution diagnostics produced | `test_res_4_resolution_diagnostics_inspectable` — explain() carries identity, kind, version, negotiation and diagnostics. |
| RES-5 | Resolution tests pass | Continuity fact auto-population (`test_res_5_continuity_fact_auto_population`); provider-declared evaluable condition surfaced as `E13-RES-005` warning without rejection (`test_res_5_provider_declared_evaluable_condition_surfaced_not_adjudicated`); prose condition unevaluable, never guessed (`test_res_5_provider_declared_prose_condition_unevaluable_not_adjudicated`). |

## Determinations

1. Resolution preserves the EBA-P ownership model: the registry is read,
   never written; no admission authority is exercised.
2. Caller-stated condition requirements are enforced loudly; provider-stated
   conditions are facts for governance evaluation, not resolution verdicts.
3. Unknown providers, kind mismatches and unmet capability requirements are
   provider-mismatch failures and fail loudly at the earliest phase.
