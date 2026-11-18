# ECOS-E:13 — Explicit Failure Model Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-7 Explicit Failure Model. Loud operational handling for unsupported
capability, unsatisfied condition, negotiation failure, provider mismatch
and capability conflict. Silent degradation is prohibited; ambient fallback
is prohibited.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `CapabilityRuntimeError(MemoryRegistryError)` — base error carrying a
  structured `failure_facts` diagnostic dict (`code`, `severity`,
  `message`, `details`) on every failure.
- Error family:
  - `CapabilityNegotiationError` — `E13-NEG-000` (requirement construction
    violations), `E13-NEG-001` (required capabilities unmet, negotiation
    phase: reject), `E13-NEG-002` (derived-property capability conflict),
    `E13-NEG-003` (warning: undeclared requirement key, vocabulary review).
  - `CapabilitySelectionError` — `E13-SEL-001` (no satisfying candidate;
    full explanation set attached).
  - `ProviderResolutionError` — `E13-RES-001` (unknown provider, resolution
    phase: identity), `E13-RES-002` (kind mismatch, phase: kind
    refinement), `E13-RES-005` (warning: provider-declared condition
    unsatisfied — surfaced, never adjudicated).
  - `ConditionEvaluationError` — `E13-CND-000` (requirement construction
    violations), `E13-CND-001` (required conditions unsatisfied or
    unevaluable), `E13-CND-002` (warning: unevaluable condition expression,
    surfaced loudly, never guessed).
  - `CapabilityConsumptionError` — `E13-CON-000` (provider exposes no
    declaration surface), `E13-CON-001` (capability absent or declared
    falsy — absence explicit and observable), `E13-CON-002`
    (declaration/mechanics conflict), `E13-CON-003` (retrieval filters
    cannot be silently discarded), `E13-CON-004` (replay support is
    boundary-owned; provider-consumption prohibited).
- Prohibitions enforced structurally:
  - **No silent degradation** — falsy declarations fail consumption; absent
    declarations fail consumption; nothing downgrades quietly.
  - **No ambient fallback** — fallbacks are evaluated only when declared on
    the requirement; an undeclared fallback key produces rejection.
  - **No silent delete success** — delete without a truthy declaration and
    mechanics cannot execute; its outcome is always explicit.
  - **No silent filter discard** — filters either execute or fail loudly.
  - **No silent replay consumption** — structurally impossible.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestExplicitFailureModel` plus
code-level assertions throughout the suite:

| ID | Requirement | Evidence |
|----|-------------|----------|
| FAIL-1 | Negotiation failures loud | `E13-NEG-001` raised with structured failure facts (`test_fail_1_negotiation_failures_are_loud_and_diagnostic`; all negotiation loud tests). |
| FAIL-2 | Condition failures loud | `E13-CND-001` raised with structured failure facts (`test_fail_2_condition_failures_are_loud_and_diagnostic`). |
| FAIL-3 | Capability failures loud | `E13-CON-001` raised with structured failure facts (`test_fail_3_capability_failures_are_loud_and_diagnostic`). |
| FAIL-4 | Diagnostic paths tested | Selection failure carries per-candidate negotiation explanations (`test_fail_4_selection_and_resolution_diagnostics_carry_explanations`); resolution failure carries phase-scoped details. |
| FAIL-5 | Silent degradation prevented | `test_fail_5_silent_degradation_prehibited_everywhere` — filters, undeclared delete and replay consumption all raise; ambient fallback rejection asserted in negotiation tests. |

Every `_assert_failure_facts` assertion in the suite verifies that a raised
error carries `failure_facts` with the expected `code`, `severity` and a
non-empty `message`.

## Determinations

1. Every failure mode named by the commission maps to a distinct,
   documented diagnostic code with structured details.
2. Warnings are reserved for facts that must be surfaced but must not be
   adjudicated by E:13 (undeclared vocabulary keys, unevaluable declared
   expressions, unsatisfied provider-declared conditions).
3. The failure model is total: no E:13 pathway can degrade capability
   behaviour silently.
