# ECOS-E:13 — Capability Negotiation Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-1 Capability Negotiation Realisation. Runtime implementation of the
ADR-0114 Determination 3 negotiation lifecycle
(Discover → Match → Resolve → Fallback → Reject) over the E:12 capability
projection. Negotiation is loud, deterministic and inspectable. No
governance adjudication is performed.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `CapabilityStrength` — the three recognised requirement strengths:
  `required` (loud reject on unmet), `preferred` (unmet recorded as fact,
  never fails), `optional` (recorded fact).
- `CapabilityRequirement` — one runtime requirement (name, strength,
  optional declared fallback). Construction is loud:
  - empty names rejected (`E13-NEG-000`);
  - a fallback equal to the primary name rejected (`E13-NEG-000`);
  - **any requirement or fallback naming a derived property**
    (`replay_survivable`, `supports_replay_survivable`) is rejected at
    construction with `E13-NEG-002` — derived properties are never
    provider-advertised or negotiable (ADR-0114 Determination 6).
- `CapabilityNegotiator.negotiate(provider, requirements, loud=True)` —
  implements the five phases over a `CapabilityProjection` (the E:12
  derivative view of `capabilities()`, single source of truth):
  - **Discover** — the provider's declared capability keys and classes.
  - **Match** — each requirement matched against declarations.
  - **Resolve** — Class B behavioural capabilities are satisfied by a
    *truthy* declared value; a falsy declaration
    (e.g. `supports_vector_search: False`) is an explicit, observable
    declaration of absence and does not satisfy. Class C declarative facts
    and unclassified keys are satisfied by declaration presence — facts,
    never re-interpreted.
  - **Fallback** — only **declared** fallbacks are evaluated; an undeclared
    (ambient) fallback never exists.
  - **Reject** — an unmet REQUIRED requirement rejects; with `loud=True`
    this raises `CapabilityNegotiationError` (`E13-NEG-001`).
- Unclassified requirement keys are surfaced as `E13-NEG-003` warning
  diagnostics for controlled-vocabulary review — never silently accepted or
  dropped.
- `NegotiationResult` / `NegotiationOutcome` — per-requirement outcomes
  with `satisfied_by`, `via_fallback`, reason; `required_unmet()`,
  `fallbacks_used()`, `explain()` provide deterministic, inspectable
  explanations.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestNegotiation`:

| ID | Requirement | Evidence |
|----|-------------|----------|
| NEG-1 | Negotiation implemented | Lifecycle phases asserted verbatim (`("discover","match","resolve","fallback","reject")`); required satisfied and required-unmet-loud tests. |
| NEG-2 | Required capabilities supported | `test_neg_1_required_satisfied`; unmet required raises `E13-NEG-001`; `loud=False` records `required_unmet()`. |
| NEG-3 | Preferred capabilities supported | `test_neg_2_preferred_unmet_recorded_not_failed` — unmet preferred recorded as fact, negotiation still satisfied. |
| NEG-4 | Optional capabilities supported | `test_neg_3_optional_unmet_recorded_not_failed`; declared fallback satisfies (`test_neg_4_declared_fallback_satisfies`); ambient fallback does not exist (`test_neg_4_ambient_fallback_does_not_exist`). |
| NEG-5 | Negotiation tests pass | 61/61 tests in the E:13 suite pass; derived-key rejection (`E13-NEG-002`), construction loudness (`E13-NEG-000`), falsy declaration = explicit absence, NEG-003 vocabulary warning, inspectable `explain()`. |

## Determinations

1. The ratified ADR-0114 negotiation lifecycle is realised exactly as
   specified — no additional phases, no ambient behaviour.
2. Fallbacks are **declared or they do not exist**. An undeclared fallback
   key produces rejection, never substitution.
3. Derived properties are rejected at requirement construction, before any
   provider is consulted — replay-survivability can never enter negotiation.
4. Falsy declarations are absence, not silence: `supports_vector_search:
   False` fails a required negotiation loudly with the declaration recorded.
