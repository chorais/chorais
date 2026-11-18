# ECOS-E:12 — Capability Conditions Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-2 Capability Condition Realisation. This report records the
implementation of the condition model: condition **expression** is
realised; condition **adjudication** is deliberately not implemented, per
the commission's explicit non-scope.

## Implementation

Module: `chorais/memory/governance_surface.py`

- `CapabilityConditionKind` — the five recognised condition kinds:
  `configuration`, `deployment`, `reachability`, `durability`,
  `continuity` (E-S `chorais/memory/governance_surface.py:89`).
- `CapabilityCondition` — a frozen, expression-only condition record:
  `kind`, `expression` (opaque string, non-empty), `description`
  (E-S `:107`).
- Durability conditions declared by a provider are surfaced both as
  `DurabilityDescriptor.conditions` and as `CapabilityCondition` instances
  with kind `DURABILITY` on `ProviderDescriptor.conditions`
  (E-S `describe_provider`, `:851-858`).
- Caller-declared conditions (e.g. configuration requirements) may be
  attached via `describe_provider(conditions=...)` and surfaced as
  `configuration_requirements` keys-only (E-S `:873-875`).

## Determinations

1. **Expression-only by design.** `CapabilityCondition` carries no
   evaluation, satisfaction, enforcement or adjudication logic — verified
   structurally by test (`tests/memory/test_governance_surface.py::
   TestCapabilityConditions::test_condition_is_expression_only_no_adjudication`
   asserts absence of `evaluate` / `is_satisfied` / `satisfies` /
   `adjudicate` / `check` / `enforce`). Condition adjudication remains a
   future Host-owned governance concern (ADR-0093).

2. **Conditions are metadata, never semantics.** A condition does not
   redefine lifecycle meaning (C-1 of ECOS-E:9) and does not make any
   provider execution-aware (C-2). Conditions are carried, serialised and
   surfaced verbatim.

3. **Durability conditions supported.** The `durability_conditions` Class C
   declaration is realised as a structured descriptor plus condition
   expressions (E-T `...::test_durability_conditions_surfaced_from_provider_declarations`;
   E-R `FilePersistentMemoryProvider` declares a durability condition at
   `tests/memory/file_persistent_memory_provider.py:194-197`).

4. **Empty expressions rejected loudly.** Blank condition expressions raise
   `CapabilityProjectionError` (E-T `...::test_condition_rejects_empty_expression`;
   E-S `:139-144`).

5. **Serializable.** Conditions round-trip through `to_dict()` /
   `from_dict()` with equality preserved (E-T `...::test_condition_round_trip`).

## Evidence

- E-S `chorais/memory/governance_surface.py:89-156` (condition model).
- E-T `tests/memory/test_governance_surface.py` — 4 condition tests, all passing.

## Acceptance Mapping

- CC-1 Condition model implemented — `CapabilityCondition` / `CapabilityConditionKind`.
- CC-2 Condition metadata exposed — on `ProviderDescriptor.conditions` and capability descriptors.
- CC-3 Durability conditions supported — from `durability_conditions` declarations.
- CC-4 Condition tests pass — 4/4.
- CC-5 Condition documentation produced — this report.
