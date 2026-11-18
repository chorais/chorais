# ECOS-E:12 — Continuity Descriptor Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-3 Continuity Descriptor Realisation. Structured support for
`continuity_class` and `durability_conditions`, aligned with ADR-0114
Determination 6: replay-survivability is a derived property, never a
declared continuity class.

## Implementation

Module: `chorais/memory/governance_surface.py`

- `ContinuityDescriptor` — structured continuity facts: parsed
  `continuity_class` (`MemoryContinuityClass | None`), raw
  `declared_value`, `replay_related` flag, provider-declared `notes`
  (from `continuity_evidence`), and `diagnostics` (E-S
  `chorais/memory/governance_surface.py:508`).
- `DurabilityDescriptor` — structured durability facts: condition
  expressions verbatim, declaration `scope` = `provider-declared`
  (E-S `:568`).
- Builders: `_build_continuity_descriptor()` (E-S `:606`) and
  `_build_durability_descriptor()` (E-S `:654`), invoked from
  `describe_provider()`.

## Determinations

1. **Continuity classes are parsed against ADR-0113 vocabulary.**
   `execution-only`, `restart-survivable`, `deployment-survivable`,
   `permanent` parse to `MemoryContinuityClass` values. The demonstration
   provider `FilePersistentMemoryProvider` declares
   `continuity_class: "restart-survivable"` and is projected accordingly
   (E-T `tests/memory/test_governance_surface.py::
   TestContinuityDescriptors::test_continuity_descriptor_from_file_provider_declaration`).

2. **Replay-related continuity is represented as an input, not a verdict.**
   `replay_related` marks that continuity facts bear on replay-survivability
   derivations (identity carriage + boundary selection + provider
   durability). No continuity descriptor ever asserts replay-survivability.

3. **`replay-survivable` as a declared continuity class is a violation.**
   A provider declaring `continuity_class: "replay-survivable"` yields a
   descriptor with `continuity_class=None` and loud violation diagnostic
   `E12-CT-002` (E-T `...::test_declared_replay_survivable_continuity_class_is_a_violation`;
   E-S `:620-634`). This is the descriptor-level counterpart to the
   projection-level `E12-CP-001` diagnostic.

4. **Unknown continuity values surface loudly.** Values outside the
   ADR-0113 vocabulary yield warning diagnostic `E12-CT-001` — surfaced,
   never silently dropped (E-S `:635-645`).

5. **Providers without continuity declarations project cleanly.** A
   provider declaring no `continuity_class` yields `continuity=None` and
   `durability=None` (E-T `...::test_provider_without_continuity_declaration_yields_none`).

6. **Serializable and recoverable.** Provider descriptors containing
   continuity and durability descriptors round-trip with equality
   (E-T `...::test_continuity_descriptor_round_trip`).

## Evidence

- E-S `chorais/memory/governance_surface.py:508-660` (continuity/durability descriptors).
- E-T `tests/memory/test_governance_surface.py` — 4 continuity tests, all passing.
- E-R `FilePersistentMemoryProvider.capabilities()` continuity/durability declarations
  (`tests/memory/file_persistent_memory_provider.py:193-200`).

## Acceptance Mapping

- CT-1 Continuity descriptors implemented — `ContinuityDescriptor`.
- CT-2 Durability descriptors implemented — `DurabilityDescriptor`.
- CT-3 Replay-related continuity represented — `replay_related` input flag; derived property never declared.
- CT-4 Continuity tests pass — 4/4.
- CT-5 Continuity documentation produced — this report.
