# ECOS-E:12 — Capability Projection Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-1 Capability Projection Realisation. This report records the runtime
projection of provider capability declarations into structured
machine-readable metadata, classified against the ADR-0114 four-class
taxonomy. No governance determination is performed.

## Implementation

Module: `chorais/memory/governance_surface.py`

- `CapabilityClass` — ADR-0114 taxonomy: Class A `contract-core`, Class B
  `behavioural`, Class C `declarative`, Class D `derived`, plus
  `unclassified` (E-S `chorais/memory/governance_surface.py:161`).
- `CapabilityDescriptor` — one projected declaration: name, class, class
  letter, source-version stamp, declared value verbatim, attached
  conditions, projection source (E-S `:255`).
- `CapabilityProjection` — the structured projection: descriptors (sorted
  by key), `unclassified_keys`, `diagnostics`, `projected_at`, and Class A
  `protocol_floor` facts (E-S `:322`).
- `project_capabilities()` — the projection builder (E-S `:399`).

## Determinations

1. **Single source of truth preserved.** `project_capabilities()` reads
   only `backend.capabilities()` (E-S `:409-417`). It never mutates the
   backend and never accepts capability input from any other source. This
   is compliant with ADR-0114 Determination 2 and ECOS-E:9's ratified
   declaration model.

2. **Controlled vocabulary.** Known keys are classified against the
   frozen vocabulary (E-S `:197-232`):
   - Class B (`behavioural`): `supports_write`, `supports_delete`,
     `supports_archive`, `supports_ttl`, `supports_json_crud`,
     `supports_filters`, `supports_vector_search`, `supports_embedding`.
   - Class C (`declarative`): `continuity_class`, `durability_conditions`,
     `storage`, `model_name`, `max_top_k`.
   - Class D keys (`replay_survivable`, `supports_replay_survivable`) are
     never valid provider declarations (see Determination 4).

3. **Unclassified keys surfaced loudly, never dropped.** Declared keys
   outside the vocabulary are classified `unclassified`, listed in
   `unclassified_keys`, and accompanied by diagnostic `E12-CP-002`
   (warning). This continues the INV-9-5 discipline: decorative or
   disconnected capability keys are made visible rather than silently
   accepted (E-T `tests/memory/test_governance_surface.py::
   TestCapabilityProjection::test_unclassified_keys_surfaced_loudly_never_dropped`).

4. **Derived-property declarations are violations.** A backend declaring
   `replay_survivable` or `supports_replay_survivable` is recorded as Class
   D with loud violation diagnostic `E12-CP-001` (severity `violation`).
   The declaration is never honoured as a capability claim —
   replay-survivability remains a derived property per ADR-0114
   Determination 6 (E-T `...::test_derived_declaration_recorded_as_violation_never_honoured`).

5. **Class A protocol floor.** `protocol_floor` records, structurally via
   `hasattr`, which of the five `MemoryBackend` methods (`embed`,
   `retrieve`, `score`, `write`, `capabilities`) are present (E-S `:234`,
   `:472-475`; E-T `...::test_protocol_floor_reflects_memory_backend_shape`).

6. **Serialisable and recoverable.** `CapabilityProjection.to_dict()` /
   `from_dict()` round-trip with equality preserved (E-T
   `...::test_projection_is_serialisable_and_recoverable`).

## Evidence

- E-S `chorais/memory/governance_surface.py:161-495` (taxonomy, descriptors, projection).
- E-T `tests/memory/test_governance_surface.py` — 6 capability projection tests, all passing.
- E-R `FilePersistentMemoryProvider.capabilities()` projected as the demonstration provider
  (`tests/memory/file_persistent_memory_provider.py:183-201`).

## Acceptance Mapping

- CP-1 Capability projection implemented — `project_capabilities()` (E-S `:399`).
- CP-2 Capability metadata structured — `CapabilityDescriptor` / `CapabilityProjection`.
- CP-3 Capability version metadata exposed — `version` field (source-versioned, ADR-0114 Det 7).
- CP-4 Projection tests pass — 6/6.
- CP-5 Projection documented — this report.
